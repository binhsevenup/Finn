#!/usr/bin/env python3
"""Unified real-time sync from local Muse pool (127.0.0.1:8090) -> 'Quản lý Muse' Google Sheet.

Design:
- Replaces the legacy manual-checkbox layout on 'Quản lý Muse' (gid=0) with a unified
  real-time dashboard combining the 'Quản lý Muse' UX (KPI header, status badges,
  countdown, progress bar, password/OTP/notes) and live telemetry from 127.0.0.1:8090.
- Preserves user-maintained columns ('Mật khẩu', 'Hộp thư / Lấy OTP' HYPERLINK formulas,
  and 'Ghi chú') matched by email on every sync.
- Never writes sensitive session cookies or API keys to Google Sheets.
- Supports --watch <seconds> with smart diffing (polls local API, pushes to Sheets only on change).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

DEFAULT_SPREADSHEET_ID = "1W8otwVavNqWwC9nvPt1teMMRfaheOCpjcvHdTcv4uw4"
DEFAULT_API_URL = "http://127.0.0.1:8090/v1/muse/accounts"
DEFAULT_MCP_CONFIG = Path.home() / ".gemini" / "config" / "mcp_config.json"
DEFAULT_META_CACHE = Path.home() / ".gemini" / "antigravity" / "muse_sheet_meta.json"
MAIN_TAB = "Quản lý Muse"
LEGACY_LIVE_TAB = "Live Pool (8090)"
VN_TZ = timezone(timedelta(hours=7))


def load_api_key(config_path: Path) -> str:
    env_key = os.environ.get("MUSE_API_KEY", "").strip()
    if env_key:
        return env_key
    data = json.loads(config_path.read_text(encoding="utf-8"))
    key = (
        data.get("mcpServers", {})
        .get("muse-proxy", {})
        .get("env", {})
        .get("MUSE_API_KEY", "")
        .strip()
    )
    if not key:
        raise RuntimeError(f"MUSE_API_KEY not found in {config_path}")
    return key


def iso_to_vn(iso_str: str | None, with_seconds: bool = False) -> str:
    if not iso_str:
        return ""
    try:
        dt = datetime.fromisoformat(iso_str.replace("Z", "+00:00"))
        fmt = "%d/%m/%Y %H:%M:%S" if with_seconds else "%d/%m/%Y %H:%M"
        return dt.astimezone(VN_TZ).strftime(fmt)
    except Exception:
        return str(iso_str)


def account_priority_rank(acc: dict) -> int:
    """0=Ready, 1=Running, 2=Near limit (>=75%), 3=Exhausted, 4=Error/Cooldown/Disabled."""
    is_ok = acc["enabled"] and acc["status"].lower() == "ok" and acc["health"].upper() == "OK"
    if not is_ok:
        return 4
    q_status = acc["quotaStatus"].upper()
    pct = acc["percentUsed"]
    pct_num = float(pct) if pct != "" and pct is not None else 0.0
    if q_status in ("EXHAUSTED", "DEPLETED") or pct_num >= 100:
        return 3
    if acc["busyCount"] > 0:
        return 1
    if pct_num >= 75:
        return 2
    return 0


def sort_accounts(accounts: list[dict], sort_by: str = "priority", reverse: bool = False) -> list[dict]:
    def pct_val(a: dict) -> float:
        p = a["percentUsed"]
        return float(p) if p != "" and p is not None else 999.0

    if sort_by == "reset":
        key_fn = lambda a: (a["resetsAtIso"] == "", a["resetsAtIso"], a["email"].lower())
    elif sort_by == "usage":
        key_fn = lambda a: (pct_val(a), a["resetsAtIso"] == "", a["resetsAtIso"], a["email"].lower())
    elif sort_by == "usage_desc":
        key_fn = lambda a: (-pct_val(a), a["resetsAtIso"] == "", a["resetsAtIso"], a["email"].lower())
    elif sort_by == "email":
        key_fn = lambda a: a["email"].lower()
    else:  # "priority"
        key_fn = lambda a: (
            account_priority_rank(a),
            pct_val(a),
            a["resetsAtIso"] == "",
            a["resetsAtIso"],
            a["email"].lower(),
        )
    return sorted(accounts, key=key_fn, reverse=reverse)


def fetch_accounts(
    api_url: str, api_key: str, sort_by: str = "priority", reverse: bool = False
) -> list[dict]:
    req = urllib.request.Request(
        api_url,
        headers={"Authorization": f"Bearer {api_key}"},
        method="GET",
    )
    with urllib.request.urlopen(req, timeout=15) as resp:
        raw = json.loads(resp.read().decode("utf-8"))

    accounts: list[dict] = []
    seen_emails: set[str] = set()
    if isinstance(raw, dict):
        for email_key, item in raw.items():
            if not isinstance(item, dict):
                continue
            email_val = str(item.get("email") or email_key).strip()
            email_l = email_val.lower()
            if not email_l or email_l in seen_emails:
                continue
            seen_emails.add(email_l)
            q = item.get("quota") or {}
            accounts.append(
                {
                    "email": email_val,
                    "status": str(item.get("status") or ""),
                    "enabled": bool(item.get("enabled", True)),
                    "health": str(item.get("health") or ""),
                    "percentUsed": q.get("percentUsed", ""),
                    "quotaStatus": str(q.get("quotaStatus") or ""),
                    "extraLeft": str(q.get("extraLeft") or ""),
                    "resetsAtIso": str(q.get("resetsAt") or ""),
                    "resetsAtVn": iso_to_vn(q.get("resetsAt"), with_seconds=True),
                    "tier": str(q.get("tier") or ""),
                    "busyCount": int(item.get("busyCount") or 0),
                    "maxJobs": int(item.get("maxJobs") or 0),
                    "readAtVn": iso_to_vn(q.get("readAt"), with_seconds=False),
                }
            )
    return sort_accounts(accounts, sort_by=sort_by, reverse=reverse)


def run_gsheets(args: list[str]) -> str:
    exe = shutil.which("gsheets") or shutil.which("gsheets.cmd")
    if not exe:
        raise RuntimeError("gsheets CLI not found on PATH.")
    proc = subprocess.run(
        [exe, *args],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    if proc.returncode != 0:
        raise RuntimeError(
            f"gsheets {' '.join(args)} failed (code {proc.returncode}):\n{proc.stderr or proc.stdout}"
        )
    return proc.stdout


def parse_json_rows(out: str) -> list[list]:
    if not out.strip():
        return []
    data = json.loads(out)
    if isinstance(data, list):
        return data
    return data.get("values", [])


def read_preserved_metadata(
    spreadsheet_id: str, note_col: str = "P"
) -> dict[str, dict[str, str]]:
    """Read Email (B), Password (C), OTP formula (D), and Note (note_col) from Quản lý Muse."""
    out_bcd = run_gsheets(
        [
            "readonly",
            "read",
            spreadsheet_id,
            f"'{MAIN_TAB}'!B5:D100",
            "--value-render-option",
            "FORMULA",
            "--json",
        ]
    )
    out_note = run_gsheets(
        [
            "readonly",
            "read",
            spreadsheet_id,
            f"'{MAIN_TAB}'!{note_col}5:{note_col}100",
            "--value-render-option",
            "FORMULA",
            "--json",
        ]
    )
    rows_bcd = parse_json_rows(out_bcd)
    rows_note = parse_json_rows(out_note)
    meta: dict[str, dict[str, str]] = {}
    max_len = max(len(rows_bcd), len(rows_note))
    for i in range(max_len):
        bcd = rows_bcd[i] if i < len(rows_bcd) else []
        note_row = rows_note[i] if i < len(rows_note) else []
        email = str(bcd[0]).strip() if len(bcd) > 0 else ""
        if not email or "@" not in email:
            continue
        meta[email.lower()] = {
            "password": str(bcd[1]) if len(bcd) > 1 else "",
            "otp": str(bcd[2]) if len(bcd) > 2 else "",
            "note": str(note_row[0]) if len(note_row) > 0 else "",
        }
    return meta


def load_meta_cache(cache_path: Path) -> dict[str, dict[str, str]]:
    if not cache_path.exists():
        return {}
    try:
        data = json.loads(cache_path.read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else {}
    except Exception:
        return {}


def save_meta_cache(cache_path: Path, meta: dict[str, dict[str, str]]) -> None:
    cache_path.parent.mkdir(parents=True, exist_ok=True)
    cache_path.write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")


def otp_matches_email(email_l: str, otp_val: str) -> bool:
    if not otp_val:
        return True
    decoded = urllib.parse.unquote(otp_val).lower()
    if "mail.monteam.net:8025" in decoded:
        return email_l.endswith("@monteam.net")
    if "tempmail.plus" in decoded:
        return True
    local_part = email_l.split("@")[0]
    return local_part in decoded


def merge_metadata(
    cache_meta: dict[str, dict[str, str]], sheet_meta: dict[str, dict[str, str]]
) -> dict[str, dict[str, str]]:
    merged: dict[str, dict[str, str]] = {
        k.lower(): dict(v) for k, v in cache_meta.items() if isinstance(v, dict)
    }
    for email_l, sm in sheet_meta.items():
        cur = merged.setdefault(email_l, {"password": "", "otp": "", "note": ""})
        for field in ("password", "otp", "note"):
            val = sm.get(field, "")
            if not val:
                continue
            if field == "otp" and not otp_matches_email(email_l, val):
                continue
            cur[field] = val
    return merged


def default_note_for_email(email: str) -> str:
    lower = email.lower()
    if lower.endswith("@outlook.com"):
        return "Outlook • remail OTP"
    if lower.endswith("@monteam.net"):
        return "monteam"
    return ""


def build_dashboard_and_header() -> list[list]:
    """Rows 1..4 for 'Quản lý Muse' (vi_VN locale formula syntax with ';' separators)."""
    row1 = [
        "🎬 QUẢN LÝ TÀI KHOẢN MUSE AI — LIVE POOL REAL-TIME (127.0.0.1:8090)",
        "",
        "",
        "",
        '="Tổng TK: " & COUNTIF(B5:B100; "?*")',
        "",
        '="🟢 Sẵn sàng: " & COUNTIF(F5:F100; "🟢*")',
        "",
        '="🟠 Gần cạn / Chạy: " & (COUNTIF(F5:F100; "🟡*") + COUNTIF(F5:F100; "🟠*"))',
        "",
        '="🔴 Hết hạn / Lỗi: " & (COUNTIF(F5:F100; "🔴*") + COUNTIF(F5:F100; "⚠️*"))',
        "",
        '="⚡ Đang chạy: " & COUNTIF(F5:F100; "🟡*") & " TK"',
        "",
        "",
        "",
    ]
    row2 = [
        "💡 Đồng bộ Real-time tự động từ http://127.0.0.1:8090/#accounts (chỉ cập nhật khi có biến động). Các cột Mật khẩu (C), Hộp thư/OTP (D) & Ghi chú (P) luôn được giữ nguyên theo Email.",
        "", "", "", "", "", "", "", "", "", "", "", "", "", "", "",
    ]
    row3 = [
        '="🕒 Giờ hiện tại (VN): " & TEXT(NOW(); "dd/mm/yyyy HH:mm")',
        "",
        "",
        "",
        '=IF(COUNT(L5:L100)=0; "—"; "⏭️ Reset gần nhất lúc: " & TEXT(MIN(L5:L100); "dd/mm/yyyy HH:mm"))',
        "",
        "",
        "",
        '="📊 Trung bình đã dùng: " & IF(COUNT(G5:G100)=0; "0%"; TEXT(AVERAGE(G5:G100); "0%"))',
        "",
        "",
        "",
        '="🔄 Đồng bộ mới nhất: " & IF(COUNT(O5:O100)=0; "—"; TEXT(MAX(O5:O100); "dd/mm/yyyy HH:mm"))',
        "",
        "",
        "",
    ]
    row4 = [
        "STT",
        "Email tài khoản Muse",
        "Mật khẩu",
        "Hộp thư / Lấy OTP",
        "Pool / Health",
        "Trạng thái",
        "Đã dùng (%)",
        "Thanh hạn mức",
        "Quota Status",
        "Extra Left",
        "Jobs",
        "Giờ Reset (VN)",
        "Countdown còn lại",
        "Gói",
        "Đồng bộ lúc (VN)",
        "Ghi chú",
    ]
    return [row1, row2, row3, row4]


def build_account_rows(
    accounts: list[dict], preserved: dict[str, dict[str, str]]
) -> list[list]:
    now_vn = datetime.now(VN_TZ).strftime("%d/%m/%Y %H:%M")
    rows: list[list] = []
    for idx, acc in enumerate(accounts):
        r = 5 + idx
        email = acc["email"]
        meta = preserved.get(email.lower(), {})
        password = meta.get("password", "")
        otp = meta.get("otp", "")
        note = meta.get("note") or default_note_for_email(email)

        if not acc["enabled"]:
            pool_health = "⏸️ Tắt"
        elif acc["status"].lower() == "ok" and acc["health"].upper() == "OK":
            pool_health = "🟢 OK"
        else:
            pool_health = f"⚠️ {acc['status']}/{acc['health']}"

        pct = acc["percentUsed"]
        pct_val = f"{pct}%" if pct != "" and pct is not None else ""
        jobs_str = f"{acc['busyCount']}/{acc['maxJobs']}"

        # vi_VN locale formulas (semicolon separators, comma decimal)
        stt_formula = f'=IF(B{r}=""; ""; ROW()-4)'
        status_formula = (
            f'=IF(B{r}=""; ""; '
            f'IF(E{r}="⏳ Chưa vào Pool"; "⏳ Chưa vào Pool"; '
            f'IF(E{r}<>"🟢 OK"; "⚠️ Lỗi / Tắt"; '
            f'IF(OR(UPPER(I{r})="EXHAUSTED"; UPPER(I{r})="DEPLETED"; G{r}>=1); "🔴 Hết hạn mức"; '
            f'IF(VALUE(LEFT(K{r}; FIND("/"; K{r})-1))>0; "🟡 Đang chạy (" & LEFT(K{r}; FIND("/"; K{r})-1) & ")"; '
            f'IF(G{r}>=0,75; "🟠 Gần cạn"; "🟢 Sẵn sàng"))))))'
        )
        sparkline_formula = (
            f'=IF(NOT(ISNUMBER(G{r})); ""; '
            f'SPARKLINE(MIN(1; MAX(0,02; G{r})); '
            f'{{"charttype"\\"bar"; "max"\\1; "color1"\\IF(G{r}>=0,9; "#EF4444"; IF(G{r}>=0,75; "#F59E0B"; "#10B981"))}}))'
        )
        countdown_formula = (
            f'=IF(B{r}=""; ""; '
            f'IF(NOT(ISNUMBER(L{r})); "—"; '
            f'IF(NOW()>=L{r}; "🎉 Đã đến giờ reset!"; '
            f'"⏳ " & INT(INT(MAX(0; (L{r}-NOW())*1440))/1440) & " ngày " & '
            f'TEXT(INT(MOD(INT(MAX(0; (L{r}-NOW())*1440)); 1440)/60); "00") & "h " & '
            f'TEXT(MOD(INT(MAX(0; (L{r}-NOW())*1440)); 60); "00") & "p")))'
        )

        rows.append(
            [
                stt_formula,
                email,
                password,
                otp,
                pool_health,
                status_formula,
                pct_val,
                sparkline_formula,
                acc["quotaStatus"],
                acc["extraLeft"],
                jobs_str,
                acc["resetsAtVn"],
                countdown_formula,
                acc["tier"],
                acc["readAtVn"] or now_vn,
                note,
            ]
        )
    return rows


def compute_fingerprint(accounts: list[dict]) -> str:
    stable = [{k: v for k, v in acc.items() if k != "readAtVn"} for acc in accounts]
    payload = json.dumps(stable, sort_keys=True, ensure_ascii=False).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def run_batch(spreadsheet_id: str, ops: list[dict]) -> None:
    with tempfile.NamedTemporaryFile(
        mode="w", suffix=".json", encoding="utf-8", delete=False
    ) as tmp:
        json.dump(ops, tmp, ensure_ascii=False, indent=2)
        tmp_path = tmp.name
    try:
        run_gsheets(["mutate", "batch", spreadsheet_id, "-f", tmp_path])
    finally:
        try:
            os.remove(tmp_path)
        except OSError:
            pass


def run_raw_batch(spreadsheet_id: str, requests_body: list[dict]) -> None:
    with tempfile.NamedTemporaryFile(
        mode="w", suffix=".json", encoding="utf-8", delete=False
    ) as tmp:
        json.dump({"requests": requests_body}, tmp, ensure_ascii=False, indent=2)
        tmp_path = tmp.name
    try:
        run_gsheets(["mutate", "raw-batch", spreadsheet_id, "-f", tmp_path])
    finally:
        try:
            os.remove(tmp_path)
        except OSError:
            pass


def migrate_replace_main_sheet(
    spreadsheet_id: str, api_url: str, api_key: str, backup_path: Path | None
) -> None:
    # 1. Preserve existing passwords, OTP links, and notes from legacy column L
    preserved = read_preserved_metadata(spreadsheet_id, note_col="L")
    if backup_path:
        backup_path.parent.mkdir(parents=True, exist_ok=True)
        backup_path.write_text(
            json.dumps(preserved, ensure_ascii=False, indent=2), encoding="utf-8"
        )

    # 2. Ensure Quản lý Muse (sheetId 0) has at least 16 columns (A..P)
    info = run_gsheets(["readonly", "info", spreadsheet_id])
    if f"{MAIN_TAB} (12x" in info:
        run_gsheets(
            [
                "mutate",
                "insert-cols",
                spreadsheet_id,
                "--sheet-id",
                "0",
                "--start",
                "12",
                "--count",
                "4",
                "--inherit-from-before",
            ]
        )

    # 3. Unmerge rows 1..4 and clear legacy checkboxes (data validation) on E5:F59
    run_raw_batch(
        spreadsheet_id,
        [
            {
                "unmergeCells": {
                    "range": {
                        "sheetId": 0,
                        "startRowIndex": 0,
                        "endRowIndex": 4,
                        "startColumnIndex": 0,
                        "endColumnIndex": 16,
                    }
                }
            },
            {
                "setDataValidation": {
                    "range": {
                        "sheetId": 0,
                        "startRowIndex": 4,
                        "endRowIndex": 59,
                        "startColumnIndex": 0,
                        "endColumnIndex": 16,
                    }
                }
            },
        ],
    )

    # 4. Fetch live accounts and write full unified sheet (rows 1..4 + 5..N)
    accounts = fetch_accounts(api_url, api_key)
    top_rows = build_dashboard_and_header()
    data_rows = build_account_rows(accounts, preserved)
    ops: list[dict] = [
        {"op": "clear", "range": f"'{MAIN_TAB}'!A1:P59"},
        {"op": "write", "range": f"'{MAIN_TAB}'!A1:P4", "data": top_rows},
        {
            "op": "write",
            "range": f"'{MAIN_TAB}'!A5:P{4 + len(data_rows)}",
            "data": data_rows,
        },
    ]
    run_batch(spreadsheet_id, ops)

    # 5. Merge dashboard banner cells and apply clean styling
    run_raw_batch(
        spreadsheet_id,
        [
            {"mergeCells": {"range": {"sheetId": 0, "startRowIndex": 0, "endRowIndex": 1, "startColumnIndex": 0, "endColumnIndex": 4}, "mergeType": "MERGE_ALL"}},
            {"mergeCells": {"range": {"sheetId": 0, "startRowIndex": 0, "endRowIndex": 1, "startColumnIndex": 4, "endColumnIndex": 6}, "mergeType": "MERGE_ALL"}},
            {"mergeCells": {"range": {"sheetId": 0, "startRowIndex": 0, "endRowIndex": 1, "startColumnIndex": 6, "endColumnIndex": 8}, "mergeType": "MERGE_ALL"}},
            {"mergeCells": {"range": {"sheetId": 0, "startRowIndex": 0, "endRowIndex": 1, "startColumnIndex": 8, "endColumnIndex": 10}, "mergeType": "MERGE_ALL"}},
            {"mergeCells": {"range": {"sheetId": 0, "startRowIndex": 0, "endRowIndex": 1, "startColumnIndex": 10, "endColumnIndex": 12}, "mergeType": "MERGE_ALL"}},
            {"mergeCells": {"range": {"sheetId": 0, "startRowIndex": 0, "endRowIndex": 1, "startColumnIndex": 12, "endColumnIndex": 16}, "mergeType": "MERGE_ALL"}},
            {"mergeCells": {"range": {"sheetId": 0, "startRowIndex": 1, "endRowIndex": 2, "startColumnIndex": 0, "endColumnIndex": 16}, "mergeType": "MERGE_ALL"}},
            {"mergeCells": {"range": {"sheetId": 0, "startRowIndex": 2, "endRowIndex": 3, "startColumnIndex": 0, "endColumnIndex": 4}, "mergeType": "MERGE_ALL"}},
            {"mergeCells": {"range": {"sheetId": 0, "startRowIndex": 2, "endRowIndex": 3, "startColumnIndex": 4, "endColumnIndex": 8}, "mergeType": "MERGE_ALL"}},
            {"mergeCells": {"range": {"sheetId": 0, "startRowIndex": 2, "endRowIndex": 3, "startColumnIndex": 8, "endColumnIndex": 12}, "mergeType": "MERGE_ALL"}},
            {"mergeCells": {"range": {"sheetId": 0, "startRowIndex": 2, "endRowIndex": 3, "startColumnIndex": 12, "endColumnIndex": 16}, "mergeType": "MERGE_ALL"}},
        ],
    )

    # Row 1: dark navy banner; Row 2: soft slate tip; Row 3: light blue live bar; Row 4: header
    run_gsheets(["mutate", "format", spreadsheet_id, "--sheet-id", "0", "--start-row", "0", "--end-row", "1", "--start-col", "0", "--end-col", "16", "--bold", "--bg-color", "#0F172A", "--fg-color", "#FFFFFF"])
    run_gsheets(["mutate", "format", spreadsheet_id, "--sheet-id", "0", "--start-row", "1", "--end-row", "2", "--start-col", "0", "--end-col", "16", "--bg-color", "#FEF9C3", "--fg-color", "#713F12"])
    run_gsheets(["mutate", "format", spreadsheet_id, "--sheet-id", "0", "--start-row", "2", "--end-row", "3", "--start-col", "0", "--end-col", "16", "--bold", "--bg-color", "#EFF6FF", "--fg-color", "#1E3A8A"])
    run_gsheets(["mutate", "format", spreadsheet_id, "--sheet-id", "0", "--start-row", "3", "--end-row", "4", "--start-col", "0", "--end-col", "16", "--bold", "--align", "CENTER", "--bg-color", "#1E3A8A", "--fg-color", "#FFFFFF"])
    run_gsheets(["mutate", "freeze", spreadsheet_id, "--sheet-id", "0", "--rows", "4"])
    run_gsheets(["mutate", "autosize", spreadsheet_id, "--sheet-id", "0", "--start-col", "0", "--end-col", "16"])
    # Give progress bar column (H, col 7) a clean fixed width
    run_gsheets(["mutate", "set-col-width", spreadsheet_id, "--sheet-id", "0", "--start-col", "7", "--end-col", "8", "--pixels", "130"])

    # 6. Remove temporary 'Live Pool (8090)' tab if it exists
    sheets_out = run_gsheets(["readonly", "list-sheets", spreadsheet_id, "--json"])
    sheets = json.loads(sheets_out) if sheets_out.strip() else []
    if isinstance(sheets, dict):
        sheets = sheets.get("sheets", [])
    for sh in sheets:
        title = sh.get("title") or sh.get("properties", {}).get("title")
        sid = sh.get("id") if "id" in sh else sh.get("sheetId", sh.get("properties", {}).get("sheetId"))
        if title == LEGACY_LIVE_TAB and sid is not None:
            run_gsheets(["mutate", "delete-sheet", spreadsheet_id, "--sheet-id", str(sid)])

    print(
        f"[migrate] Replaced '{MAIN_TAB}' with unified real-time layout ({len(accounts)} accounts, preserved {len(preserved)} metadata records).",
        flush=True,
    )


def ensure_basic_filter(spreadsheet_id: str, end_row: int) -> None:
    """Attach a native Google Sheets BasicFilter (sort/filter dropdowns) on A4:P<end_row>."""
    run_raw_batch(
        spreadsheet_id,
        [
            {
                "setBasicFilter": {
                    "filter": {
                        "range": {
                            "sheetId": 0,
                            "startRowIndex": 3,
                            "endRowIndex": max(end_row, 59),
                            "startColumnIndex": 0,
                            "endColumnIndex": 16,
                        }
                    }
                }
            }
        ],
    )


def sync_once(
    spreadsheet_id: str,
    api_url: str,
    api_key: str,
    sort_by: str = "priority",
    reverse: bool = False,
    prune_stale: bool = True,
    last_fingerprint: str | None = None,
    last_row_count: int = 0,
) -> tuple[str | None, int, bool]:
    accounts = fetch_accounts(api_url, api_key, sort_by=sort_by, reverse=reverse)
    if not accounts:
        print("[sync] No accounts returned from local Muse API.", flush=True)
        return last_fingerprint, last_row_count, False

    fp = compute_fingerprint(accounts) + f"|{sort_by}|{reverse}"
    if last_fingerprint is not None and fp == last_fingerprint:
        return fp, last_row_count, False

    cache_meta = load_meta_cache(DEFAULT_META_CACHE)
    sheet_meta: dict[str, dict[str, str]] = {}
    if not cache_meta or last_fingerprint is None:
        try:
            sheet_meta = read_preserved_metadata(spreadsheet_id, note_col="P")
        except Exception as exc:
            print(f"[sync] Warning: skipped sheet meta read ({exc}); using local cache.", flush=True)
    preserved = merge_metadata(cache_meta, sheet_meta)

    pruned_count = 0
    if prune_stale:
        live_set = {a["email"].lower() for a in accounts}
        stale_keys = [k for k in list(preserved.keys()) if k not in live_set]
        for k in stale_keys:
            preserved.pop(k, None)
        pruned_count = len(stale_keys)

    save_meta_cache(DEFAULT_META_CACHE, preserved)
    data_rows = build_account_rows(accounts, preserved)
    end_row = 4 + len(data_rows)
    ops: list[dict] = [
        {
            "op": "write",
            "range": f"'{MAIN_TAB}'!A5:P{end_row}",
            "data": data_rows,
        }
    ]
    clear_to = max(4 + last_row_count, 59)
    if clear_to > end_row:
        ops.append(
            {
                "op": "clear",
                "range": f"'{MAIN_TAB}'!A{end_row + 1}:P{clear_to}",
            }
        )
    run_batch(spreadsheet_id, ops)

    now_vn = datetime.now(VN_TZ).strftime("%H:%M:%S")
    prune_msg = f" (pruned {pruned_count} stale)" if pruned_count else ""
    print(f"[{now_vn}] Synced {len(accounts)} accounts to '{MAIN_TAB}' [sort={sort_by}]{prune_msg}.", flush=True)
    return fp, len(data_rows), True


def main() -> int:
    parser = argparse.ArgumentParser(description="Unified real-time Muse -> Quản lý Muse sync.")
    parser.add_argument("--spreadsheet-id", default=DEFAULT_SPREADSHEET_ID)
    parser.add_argument("--api-url", default=DEFAULT_API_URL)
    parser.add_argument("--mcp-config", type=Path, default=DEFAULT_MCP_CONFIG)
    parser.add_argument(
        "--sort",
        choices=["priority", "reset", "usage", "usage_desc", "email"],
        default="priority",
        help="Sort order for synced rows (default: priority = Ready -> Running -> Near limit -> Exhausted -> Error).",
    )
    parser.add_argument(
        "--reverse",
        action="store_true",
        help="Reverse the selected sort order.",
    )
    parser.add_argument(
        "--keep-stale-meta",
        action="store_true",
        help="Do not prune accounts removed from 8090 out of local metadata cache.",
    )
    parser.add_argument(
        "--enable-filter",
        action="store_true",
        help="Enable Google Sheets interactive filter/sort dropdowns on header row A4:P4.",
    )
    parser.add_argument(
        "--migrate-replace",
        action="store_true",
        help="One-time migration replacing legacy 'Quản lý Muse' with unified live layout.",
    )
    parser.add_argument(
        "--backup-meta",
        type=Path,
        default=None,
        help="Optional path to back up preserved Password/OTP/Note metadata during migration.",
    )
    parser.add_argument(
        "--watch",
        type=int,
        default=0,
        metavar="SECONDS",
        help="Run continuously, polling local API every N seconds and pushing to Sheets only on change.",
    )
    args = parser.parse_args()

    api_key = load_api_key(args.mcp_config)
    prune_stale = not args.keep_stale_meta

    if args.migrate_replace:
        migrate_replace_main_sheet(args.spreadsheet_id, args.api_url, api_key, args.backup_meta)
        if args.watch <= 0:
            return 0

    if args.enable_filter:
        ensure_basic_filter(args.spreadsheet_id, 59)
        print(f"[filter] Enabled interactive sort/filter dropdowns on '{MAIN_TAB}'!A4:P59.", flush=True)

    if args.watch <= 0:
        sync_once(
            args.spreadsheet_id,
            args.api_url,
            api_key,
            sort_by=args.sort,
            reverse=args.reverse,
            prune_stale=prune_stale,
        )
        return 0

    interval = max(5, args.watch)
    print(
        f"[watch] Real-time Muse -> '{MAIN_TAB}' sync started (poll every {interval}s, sort={args.sort}, prune_stale={prune_stale}).",
        flush=True,
    )
    last_fp: str | None = None
    last_rows = 0
    while True:
        try:
            last_fp, last_rows, _ = sync_once(
                args.spreadsheet_id,
                args.api_url,
                api_key,
                sort_by=args.sort,
                reverse=args.reverse,
                prune_stale=prune_stale,
                last_fingerprint=last_fp,
                last_row_count=last_rows,
            )
        except KeyboardInterrupt:
            print("[watch] Stopped by user.", flush=True)
            return 0
        except Exception as exc:
            now_vn = datetime.now(VN_TZ).strftime("%H:%M:%S")
            print(f"[{now_vn}] [watch] Transient error: {exc}", flush=True)
        time.sleep(interval)


if __name__ == "__main__":
    sys.exit(main())
