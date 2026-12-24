#!/usr/bin/env python3
"""
FWW v7.8 — Shared library (fww_common.py)
Fin's Wonder World (FWW) skill package.

Single place for everything both `audit_gate.py` and `ada_autopilot.py` need:
  - canon loading (`fww_canon.json` — the machine-readable half of `references/project_lock.md`)
  - 1:1 `@code_name` lock (CODE_LINE_RE, Registry with legacy-alias resolution for `heal`)
  - episode scoping (detect_ep_id, _ep_matches, env/character state lookups)
  - vehicle staging (is_banned_vehicle_env, KbCard with env/sub + veh/veh_sub dual staging)
  - prompt-unit splitting (incl. Mode 4B merged scene ranges, e.g. "scene_054-056_video")
  - v7.0: `ID |` prompt headers (001 | / 001a | / char_x |), scene/keyframe refs (@006, @001a), 3x3 grid cells

No project data (names, episodes, states) is hard-coded here: everything comes from the canon file.
"""

from __future__ import annotations

import json
import re
import shutil
import subprocess
import unicodedata
from dataclasses import dataclass, field
from pathlib import Path

SKILL_VERSION = "7.8"
SCRIPT_DIR = Path(__file__).resolve().parent
SKILL_DIR = SCRIPT_DIR.parent
DEFAULT_CANON_PATH = SKILL_DIR / "fww_canon.json"

# ---------------------------------------------------------------------------
# Tag grammar
# ---------------------------------------------------------------------------
TAG_RE = re.compile(r"@([A-Za-z][A-Za-z0-9_]*)")
CODE_LINE_RE = re.compile(r"^(char|env|veh|props|unit|creature|group)_[a-z0-9_]+$")
USING_RE = re.compile(r"^using_\d{3}$")
BARE_CODE_RE = re.compile(r"(?<![A-Za-z0-9_@])((?:char|env|veh|props|unit|creature|group)_[a-z0-9_]*[a-z0-9])(?![A-Za-z0-9_])")
PLACEHOLDER_RE = re.compile(r"(^|_)(xx|yy|nn|epxx|name|tier|location_name|variant_state)(_|$)|\[|\]")
SUB_RE = re.compile(r"sub_(\d)")
# v7.0: scene / storyboard-keyframe references replace @using_NNN (@006, @046, @001a, @104A)
# v7.2: @001sb = the clip's storyboard sheet, @012end = true last frame of clip 012
SCENE_REF_RE = re.compile(r"(?<![A-Za-z0-9_])@(\d{3}[A-Z]?(?:sb|end|[a-g])?)(?![A-Za-z0-9_])")
SHEET_REF_RE = re.compile(r"^\d{3}[A-Z]?sb$")
END_REF_RE = re.compile(r"^\d{3}[A-Z]?end$")
KEYFRAME_REF_RE = re.compile(r"^\d{3}[A-Z]?[a-g]$")
# v7.0: bare-ID header on its own line, body on the next line(s): "001 |", "001a |", "054-056 |", "104A |"
ID_HEADER_RE = re.compile(r"^(\d{3}[A-Z]?(?:-\d{3}[A-Z]?)?(?:sb|[a-g])?)[ \t]*\|[ \t]*$", re.MULTILINE)
CELL_RE = re.compile(r"\bcell[\s_]*(\d+)\b", re.IGNORECASE)


def is_canonical_tag(tag: str) -> bool:
    """True when `tag` (without '@') is a valid v6.1 @code_name."""
    t = tag.lstrip("@")
    return bool(CODE_LINE_RE.match(t) or USING_RE.match(t))


def is_placeholder_code(code: str) -> bool:
    return bool(PLACEHOLDER_RE.search(code)) or code.endswith("_")


# ---------------------------------------------------------------------------
# Canon
# ---------------------------------------------------------------------------
def load_canon(path: str | Path | None = None) -> dict:
    p = Path(path) if path else DEFAULT_CANON_PATH
    if not p.exists():
        raise FileNotFoundError(f"Canon file not found: {p}")
    return json.loads(p.read_text(encoding="utf-8"))


def detect_ep_id(*paths_or_names, default: str = "01") -> str:
    """Extract a 2-digit episode id from file/dir names (EP_02/, idea_02.md, tag_registry_03.md ...)."""
    for item in paths_or_names:
        if not item:
            continue
        p = Path(str(item))
        for part in [p.name] + [q.name for q in p.parents]:
            m = re.match(r"EP[_\-]?(\d{1,2})(?:_|\b)", part, flags=re.IGNORECASE)
            if m:
                return f"{int(m.group(1)):02d}"
            m = re.search(r"_(\d{2})(?:_|\.|$)", part)
            if m and "." in part:
                return m.group(1)
    return default


def ep_num(ep_id: str | int) -> int:
    m = re.search(r"(\d+)", str(ep_id))
    return int(m.group(1)) if m else 1


def ep_label(ep_id: str | int) -> str:
    return f"EP_{ep_num(ep_id):02d}"


def is_frozen_episode(canon: dict, ep_id: str) -> bool:
    return f"{ep_num(ep_id):02d}" in {f"{ep_num(e):02d}" for e in canon.get("frozen_episodes", [])}


def is_closed_legacy_episode(canon: dict, ep_id: str) -> bool:
    return f"{ep_num(ep_id):02d}" in {f"{ep_num(e):02d}" for e in canon.get("closed_legacy_episodes", [])}


def _ep_matches(item: dict, ep_id: str | None) -> bool:
    """A canon rule applies to `ep_id` when it has no 'episodes' list or lists that episode."""
    eps = item.get("episodes")
    if not eps or ep_id is None:
        return True
    return f"{ep_num(ep_id):02d}" in {f"{ep_num(e):02d}" for e in eps}


def _scene_in_window(item: dict, scene: int | None) -> bool:
    win = item.get("scenes")
    if not win or scene is None:
        return True
    return int(win[0]) <= scene <= int(win[1])


def env_states_for_family(canon: dict, family: str, ep_id: str | None = None) -> list[dict]:
    return [s for s in canon.get("env_states", []) if s.get("family") == family and _ep_matches(s, ep_id)]


def env_state_at(canon: dict, family: str, scene: int, ep_id: str | None = None) -> dict | None:
    """Episode-scoped env state active for `family` at `scene` (None = base env)."""
    for s in env_states_for_family(canon, family, ep_id):
        if s.get("scenes") and _scene_in_window(s, scene):
            return s
    return None


def env_state_by_code(canon: dict, code: str, ep_id: str | None = None) -> dict | None:
    """Return the env state declaration for `code`. With ep_id, only if it is in scope for that episode."""
    for s in canon.get("env_states", []):
        if s.get("code") == code:
            return s if _ep_matches(s, ep_id) else None
    return None


def character_states_for_ep(canon: dict, ep_id: str | None) -> list[dict]:
    return [s for s in canon.get("character_states", []) if _ep_matches(s, ep_id)]


def all_state_declarations(canon: dict) -> dict[str, tuple[str, dict]]:
    """code -> (kind, declaration) for every env/character state, regardless of episode."""
    out: dict[str, tuple[str, dict]] = {}
    for s in canon.get("env_states", []):
        out[s["code"]] = ("ENV STATE", s)
    for s in canon.get("character_states", []):
        out[s["code"]] = ("CHAR VARIANT", s)
    return out


# ---------------------------------------------------------------------------
# Vehicles (3-tier staging)
# ---------------------------------------------------------------------------
def is_banned_vehicle_env(canon: dict, code: str) -> str | None:
    """Return the offending keyword if `code` is an env_ code naming a vehicle / closed mobile compartment."""
    c = code.lstrip("@").lower()
    if not c.startswith("env_"):
        return None
    tokens = c.split("_")[1:]
    for kw in canon.get("banned_env_keywords", []):
        kt = kw.lower().split("_")
        n = len(kt)
        for i in range(len(tokens) - n + 1):
            if tokens[i:i + n] == kt:
                return kw
    return None


def fallback_plain_name(code: str, canon: dict | None = None) -> str:
    """Derive a natural English plain name from a code (Rule A later mentions)."""
    c = code.lstrip("@").lower()
    acr = set((canon or {}).get("plain_name_acronyms", []))
    if c.startswith("using_"):
        return f"scene {c[len('using_'):]}"
    if c.startswith("env_"):
        # keep env_xx identifier (without '@') so KB Location Fidelity still sees it
        return c
    m = re.match(r"(char|veh|props|unit|creature|group)_(.*)$", c)
    if not m:
        return c.replace("_", " ")
    prefix, rest = m.groups()
    if prefix == "props":
        return "the prop grid"
    words = [w for w in rest.split("_") if w and not re.fullmatch(r"\d{2}|ep\d{2}", w)]
    words = [w.upper() if w in acr else w for w in words]
    if prefix == "char":
        return " ".join(w if w.isupper() else w.capitalize() for w in words)
    if prefix == "group":
        return "the " + " ".join(words) + " group"
    return "the " + " ".join(words)


# ---------------------------------------------------------------------------
# Registry (1:1 Tool tag == "@" + Code)
# ---------------------------------------------------------------------------
@dataclass
class RegistryRow:
    desc: str
    code: str
    tool_tag: str
    plain: str = "(TODO)"
    source: str = ""
    line_no: int = 0
    grid: str = ""  # v7.0 optional 6th column: "2x2" (sub_1..sub_4) or "3x3" (cell 1..9)

    @property
    def pending(self) -> bool:
        return self.tool_tag.strip().upper().startswith("PENDING")


def _clean_cell(c: str) -> str:
    return c.strip().strip("`").strip()


def parse_registry_rows(text: str) -> tuple[list[RegistryRow], dict[str, str]]:
    """Parse tag_registry_XX.md. Supports v6.1 5-column and legacy v5.3 3-column tables.
    Returns (rows, legacy_aliases) — aliases map legacy tool tags (e.g. 'aegis_mech') to codes."""
    rows: list[RegistryRow] = []
    aliases: dict[str, str] = {}
    for ln_no, line in enumerate(text.splitlines(), 1):
        s = line.strip()
        if not s.startswith("|"):
            continue
        cells = [_clean_cell(c) for c in s.strip("|").split("|")]
        if len(cells) < 3 or set(cells[1]) <= set(":- ") or cells[1].lower().startswith(("mã", "code")):
            continue
        code = cells[1].lstrip("@").strip()
        if not re.fullmatch(r"[A-Za-z][A-Za-z0-9_]*", code):
            continue
        tool = re.split(r"[\s(*]", cells[2])[0] if cells[2] else ""
        plain = cells[3] if len(cells) >= 5 else "(TODO)"
        source = cells[4] if len(cells) >= 5 else ""
        grid = cells[5].lower().replace("×", "x").replace(" ", "") if len(cells) >= 6 else ""
        rows.append(RegistryRow(cells[0], code, tool, plain or "(TODO)", source, ln_no, grid))
        t = tool.lstrip("@")
        if t and t.lower() != code.lower() and re.fullmatch(r"[A-Za-z][A-Za-z0-9_]*", t):
            aliases[t.lower()] = code
    return rows, aliases


class Registry:
    """Code registry with strict 1:1 resolution and opt-in legacy alias resolution (used only by `heal`)."""

    def __init__(self, rows: list[RegistryRow] | None = None, legacy_aliases: dict[str, str] | None = None,
                 canon: dict | None = None, ep_id: str = "01"):
        self.canon = canon or {}
        self.ep_id = f"{ep_num(ep_id):02d}"
        self.rows: list[RegistryRow] = list(rows or [])
        self.by_code: dict[str, RegistryRow] = {r.code.lower(): r for r in self.rows}
        aliases: dict[str, str] = {}
        for k, v in (self.canon.get("legacy_tag_aliases") or {}).items():
            aliases[k.lower()] = v.replace("{ep}", self.ep_id)
        for k, v in (legacy_aliases or {}).items():
            aliases[k.lower()] = v.replace("{ep}", self.ep_id)
        # registry-file aliases may point to legacy codes themselves (env_01_mustang) -> chase once
        for k, v in list(aliases.items()):
            if v.lower() in aliases and aliases[v.lower()].lower() != v.lower():
                aliases[k] = aliases[v.lower()]
        self.legacy_aliases = aliases
        self.canon_plain = {k.lower(): v for k, v in (self.canon.get("plain_names") or {}).items()}
        for r in self.canon.get("default_registry", []):
            if r.get("plain"):
                self.canon_plain.setdefault(r["code"].lower(), r["plain"])

    # -- construction -----------------------------------------------------
    @classmethod
    def from_file(cls, path: str | Path | None, canon: dict | None = None, ep_id: str = "01") -> "Registry":
        rows: list[RegistryRow] = []
        aliases: dict[str, str] = {}
        if path and Path(path).exists():
            rows, aliases = parse_registry_rows(Path(path).read_text(encoding="utf-8"))
        return cls(rows, aliases, canon, ep_id)

    @property
    def codes(self) -> set[str]:
        return set(self.by_code)

    # -- resolution -------------------------------------------------------
    def resolve(self, tag: str, allow_legacy: bool = False) -> str | None:
        """Return the canonical code for `tag`.
        Strict (default): only an exact canonical @code_name (`@char_lucy` -> `char_lucy`).
        allow_legacy=True: also legacy alias table, bare `props` -> episode grid, and prefix guessing."""
        t = tag.lstrip("@").strip()
        low = t.lower()
        if t == low and is_canonical_tag(t):
            if allow_legacy and low in self.legacy_aliases:
                return self.legacy_aliases[low]
            return low
        if not allow_legacy:
            return None
        if low in self.legacy_aliases:
            return self.legacy_aliases[low]
        if low == "props":
            return f"props_ep{self.ep_id}_grid"
        if is_canonical_tag(low):
            return low
        known = self.codes | {r["code"] for r in self.canon.get("default_registry", [])}
        for prefix in self.canon.get("tag_prefixes", ["char", "env", "veh", "props", "unit", "creature", "group"]):
            if f"{prefix}_{low}" in known:
                return f"{prefix}_{low}"
        return None

    def canonical(self, tag: str, allow_legacy: bool = True) -> str | None:
        code = self.resolve(tag, allow_legacy=allow_legacy)
        return "@" + code if code else None

    def code_of(self, tag: str, allow_legacy: bool = True) -> str:
        return self.resolve(tag, allow_legacy=allow_legacy) or tag.lstrip("@").lower()

    def plain(self, tag: str) -> str:
        code = self.code_of(tag)
        row = self.by_code.get(code)
        if row and row.plain and "(TODO)" not in row.plain:
            return row.plain
        if code in self.canon_plain:
            return self.canon_plain[code]
        return fallback_plain_name(code, self.canon)

    def suggest(self, tag: str) -> str:
        code = self.resolve(tag, allow_legacy=True)
        if code:
            return "@" + code
        low = tag.lstrip("@").lower()
        return "@char_" + low if not low.split("_")[0] in ("char", "env", "veh", "props", "unit", "creature", "group") else "@" + low


def suggested_tool_tag(code: str) -> str:
    return "@" + code.lstrip("@").lower()


# ---------------------------------------------------------------------------
# Prompt units (Image / Direct prose / Video JSON / KB cards / Ref prompts / Idea rows)
# ---------------------------------------------------------------------------
RANGE = r"(\d{3}[A-Z]?(?:-\d{3}[A-Z]?)?)"
JSON_KEY_RE = re.compile(r'"scene_' + RANGE + r'_video"\s*:')
SPLIT_PATTERNS = [
    ("IdPrompt", ID_HEADER_RE, "next"),  # v7.0 -> Keyframe / Image / VideoJSON (see split_units)
    ("Image", re.compile(r"(?:\*\*)?\[Scene\s+(\d{3})\s*-\s*Image Prompt\]"), "next"),
    ("DirectProse", re.compile(r"\[Scene\s+" + RANGE + r"\s*-\s*Direct Cinematic Video Prompt"), "next"),
    ("VideoJSON", JSON_KEY_RE, "next"),
    ("KBCard", re.compile(r"^#{3,6}\s*C\u1ea3nh\s+(\d{3})\b", re.MULTILINE), "heading"),
    ("RefPrompt", re.compile(r"^((?:char|unit|creature|env|veh|props|group)[A-Za-z0-9_]*)[ \t]*(?:\|[ \t]*)?$", re.MULTILINE), "blank"),
    ("IdeaRow", re.compile(r"^\|\s*[*`]*(\d{3})[*`]*\s*\|", re.MULTILINE), "line"),
]
HEADING_RE = re.compile(r"^#{1,6}\s", re.MULTILINE)


@dataclass
class Unit:
    kind: str
    uid: str
    start: int
    end: int
    text: str

    @property
    def scenes_covered(self) -> list[int]:
        """kb scenes covered by this unit. Supplementary ids (104A) cover no kb scene; ranges honour
        a JSON "scenes_excluded": ["120"] list (scenes reserved for post-production)."""
        m = re.fullmatch(r"(\d{3})([A-Z]?)(?:-(\d{3})([A-Z]?))?(?:sb|[a-g])?", self.uid)
        if not m or (m.group(2) and not m.group(3)):
            return []
        a = int(m.group(1))
        b = int(m.group(3)) if m.group(3) else a
        scenes = list(range(a, b + 1)) if b >= a else [a]
        ex = re.search(r'"scenes_excluded"\s*:\s*\[([^\]]*)\]', self.text)
        if ex:
            drop = {int(x) for x in re.findall(r"\d{3}", ex.group(1))}
            scenes = [s for s in scenes if s not in drop]
        return scenes

    @property
    def merged(self) -> bool:
        return len(self.scenes_covered) > 1

    @property
    def first_scene(self) -> int | None:
        sc = self.scenes_covered
        return sc[0] if sc else None


def split_units(content: str) -> list[Unit]:
    """First matching pattern decides the unit type; each unit stops at the next header or its own boundary."""
    for kind, pat, rule in SPLIT_PATTERNS:
        matches = list(pat.finditer(content))
        if not matches:
            continue
        units = []
        for i, m in enumerate(matches):
            nxt = matches[i + 1].start() if i + 1 < len(matches) else len(content)
            line_end = content.find("\n", m.start())
            line_end = len(content) if line_end == -1 else line_end
            if rule == "line":
                end = line_end
            elif rule == "heading":
                h = HEADING_RE.search(content, line_end + 1)
                end = min(nxt, h.start()) if h else nxt
            elif rule == "blank":
                b = re.compile(r"\n[ \t]*\n").search(content, line_end)
                end = min(nxt, b.start()) if b else nxt
            else:
                end = nxt
            k = kind
            if kind == "IdPrompt":
                body = content[line_end:end].lstrip()
                uid = m.group(1)
                k = ("Sheet" if uid.endswith("sb") else "Keyframe" if KEYFRAME_REF_RE.match(uid)
                     else ("VideoJSON" if body.startswith("{") else "Image"))
            units.append(Unit(k, m.group(1), m.start(), end, content[m.start():end]))
        return units
    return [Unit("File", "-", 0, len(content), content)]


# ---------------------------------------------------------------------------
# KB cards & dual staging location parsing
# ---------------------------------------------------------------------------
_LOC_TOKEN = r"@?\b({p}_[a-z0-9_]*[a-z0-9])\b[^\S\n]*(?:[\(\[]\s*)?(?:panel\s*)?(sub_\d|cell[\s_]*\d|single)?"


def norm_panel(token: str) -> str:
    """'sub_3' -> 'sub_3'; 'cell_4' / 'cell4' / 'Cell 4' -> 'cell 4' (v7.0 3x3 grid)."""
    t = (token or "").lower()
    m = CELL_RE.fullmatch(t)
    return f"cell {m.group(1)}" if m else t


def panel_in(panel: str, low_text: str) -> bool:
    """True when the normalised panel (sub_N / cell N) is mentioned in lower-cased text."""
    if panel.startswith("cell "):
        return re.search(r"\bcell[\s_]*" + panel[5:] + r"\b", low_text) is not None
    return panel in low_text


def _parse_location(line: str) -> tuple[str, str, str, str]:
    """Parse 'env_xx sub_N + veh_xx sub_M' (with or without @, parentheses). Returns (env, sub, veh, veh_sub)."""
    low = line.lower()
    env = sub = veh = vsub = ""
    m = re.search(_LOC_TOKEN.format(p="env"), low)
    if m:
        env, sub = m.group(1), norm_panel(m.group(2) or "")
    m = re.search(_LOC_TOKEN.format(p="veh"), low)
    if m:
        veh, vsub = m.group(1), norm_panel(m.group(2) or "")
    return env, sub, veh, vsub


@dataclass
class KbCard:
    scene: str
    env: str = ""
    sub: str = ""
    veh: str = ""
    veh_sub: str = ""
    location_line: str = ""
    line_start: int = 0
    line_end: int = 0
    text: str = ""
    tags: list[str] = field(default_factory=list)


def parse_kb_cards(kb_text: str) -> dict[str, KbCard]:
    cards: dict[str, KbCard] = {}
    for u in split_units(kb_text):
        if u.kind != "KBCard":
            continue
        card = KbCard(scene=u.uid, text=u.text)
        card.line_start = kb_text.count("\n", 0, u.start) + 1
        card.line_end = kb_text.count("\n", 0, max(u.start, u.end - 1)) + 1
        card.tags = [t.lower() for t in TAG_RE.findall(u.text)]
        for line in u.text.splitlines():
            if "B\u1ed1i c\u1ea3nh" in line:
                card.location_line = line
                card.env, card.sub, card.veh, card.veh_sub = _parse_location(line)
                break
        cards[u.uid] = card
    return cards


def idea_row_location(row_text: str) -> str:
    """4th cell of an idea outline row: '| 001 | I | 6s | @env_xx (sub_1) + @veh_xx (sub_2) — shot | ...'."""
    cells = row_text.strip().strip("|").split("|")
    return cells[3] if len(cells) > 3 else ""


# ---------------------------------------------------------------------------
# Policy scanning
# ---------------------------------------------------------------------------
def scan_banned_words(text: str, context_label: str, canon: dict, legacy: bool = False) -> list[str]:
    """Policy-Safe & Brand-IP scan. v6.2: stem patterns (\\bword\\w*) + policy_allowlist (e.g. 'gunmetal').
    legacy=True uses the frozen v5.3 pattern list so frozen-episode baselines never move."""
    pol = canon.get("policy", {})
    issues = []
    patterns = pol.get("legacy_v53_policy_patterns", pol.get("banned_policy_patterns", [])) if legacy \
        else pol.get("banned_policy_patterns", [])
    scan_text = text
    if not legacy:
        for w in pol.get("policy_allowlist", []):
            scan_text = re.sub(r"\b" + re.escape(w) + r"\b", " ", scan_text, flags=re.IGNORECASE)
    for pat in patterns:
        found = re.search(pat, scan_text, flags=re.IGNORECASE)
        if found:
            issues.append(f"[{context_label}] Policy-unsafe word detected: {found.group(0)!r} (pattern {pat})")
    for pat in pol.get("banned_ip_patterns", []):
        found = re.search(pat, text, flags=re.IGNORECASE)
        if found:
            issues.append(f"[{context_label}] Brand IP violation detected: {found.group(0)!r} ({pol.get('ip_hint', '')})")
    return issues


# ---------------------------------------------------------------------------
# v6.2 — JSON helpers for craft checks (Lessons from EP_01)
# ---------------------------------------------------------------------------
JSON_FENCE_RE = re.compile(r"```json[ \t]*\n(.*?)```", re.DOTALL)


def json_blocks(content: str) -> list[tuple[int, str, str | None]]:
    """Return (line_no, raw_text, id_label) for every JSON prompt body.
    v7.0: when the file uses `ID |` headers, each header followed by '{' yields one object (id_label = the ID),
    wherever it sits (bare, ```text or ```json fence). Otherwise: every ```json fenced block, or the whole file if
    it is bare JSON (id_label = None)."""
    id_blocks: list[tuple[int, str, str | None]] = []
    for m in ID_HEADER_RE.finditer(content):
        pos = m.end()
        while pos < len(content) and content[pos].isspace():
            pos += 1
        if pos < len(content) and content[pos] == "{":
            try:
                _, end = json.JSONDecoder().raw_decode(content, pos)
            except json.JSONDecodeError:
                nxt = ID_HEADER_RE.search(content, pos)
                fence = content.find("```", pos)
                cands = [x for x in (nxt.start() if nxt else -1, fence) if x != -1]
                end = min(cands) if cands else len(content)
            id_blocks.append((content.count("\n", 0, pos) + 1, content[pos:end], m.group(1)))
    if id_blocks:
        return id_blocks
    blocks = [(content.count("\n", 0, m.start()) + 2, m.group(1), None) for m in JSON_FENCE_RE.finditer(content)]
    if not blocks and content.lstrip().startswith("{"):
        blocks = [(1, content, None)]
    return blocks


def iter_json_strings(obj, path: str = ""):
    """Yield (field_path, text) for every string value inside a parsed JSON object."""
    if isinstance(obj, dict):
        for k, v in obj.items():
            yield from iter_json_strings(v, f"{path}.{k}" if path else str(k))
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from iter_json_strings(v, f"{path}[{i}]")
    elif isinstance(obj, str):
        yield path, obj


def parse_seconds(text: str) -> float | None:
    m = re.search(r"(\d+(?:\.\d+)?)", text or "")
    return float(m.group(1)) if m else None


def parse_time_span(text: str) -> tuple[float, float] | None:
    """'0.0s–4.0s', '4.0-7.5s', '0s to 6s' -> (start, end)."""
    m = re.search(r"(\d+(?:\.\d+)?)\s*s?\s*(?:[-–—]|to)\s*(\d+(?:\.\d+)?)\s*s?", text or "")
    return (float(m.group(1)), float(m.group(2))) if m else None


# ---------------------------------------------------------------------------
# v7.8-P0 — Flow child filter scan, song_sheet parser, ffprobe & dHash utils
# ---------------------------------------------------------------------------
def scan_flow_avoid_words(text: str, context_label: str, canon: dict) -> list[str]:
    """Scan prompt text against `google_flow_and_studio_director_v515.flow_child_filter_avoid_words`."""
    words = (canon.get("google_flow_and_studio_director_v515") or {}).get("flow_child_filter_avoid_words", [])
    if not words or not text:
        return []
    issues: list[str] = []
    seen: set[str] = set()
    for w in words:
        w_str = str(w).strip()
        if not w_str:
            continue
        m = re.search(r"\b" + re.escape(w_str) + r"\b", text, flags=re.IGNORECASE)
        if m:
            low = m.group(0).lower()
            if low not in seen:
                seen.add(low)
                issues.append(
                    f"[{context_label}] FLOW CHILD FILTER: avoid word {m.group(0)!r} detected "
                    f"(canon flow_child_filter_avoid_words — replace with Flow-safe phrasing)."
                )
    return issues


def parse_song_sheet(text: str) -> dict:
    """Parse Kid-song `song_sheet_XX.md` total duration and section shot ranges."""
    declared_total: float | None = None
    m_tot = re.search(r"Total Duration:\s*[^\n]*?\b(\d+(?:\.\d+)?)\s*s\b", text, flags=re.IGNORECASE)
    if m_tot:
        declared_total = float(m_tot.group(1))
    else:
        m_mmss = re.search(r"Total Duration:\s*[^0-9\n]*(\d+):(\d{2})\b", text, flags=re.IGNORECASE)
        if m_mmss:
            declared_total = int(m_mmss.group(1)) * 60 + int(m_mmss.group(2))

    sections: list[dict] = []
    scene_to_section: dict[str, str] = {}
    section_dur_sum = 0.0

    for line in text.splitlines():
        s = line.strip()
        if not s.startswith("|"):
            continue
        cells = [_clean_cell(c) for c in s.strip("|").split("|")]
        if len(cells) < 4 or set("".join(cells)) <= set(":- "):
            continue
        m_rng = re.fullmatch(r"(\d{3})(?:\s*[–\-..]+\s*(\d{3}))?", cells[0])
        if not m_rng:
            continue
        a = int(m_rng.group(1))
        b = int(m_rng.group(2) or m_rng.group(1))
        sids = [f"{x:03d}" for x in range(a, b + 1)]
        sec_tag = cells[1].strip()
        time_win = cells[2].strip()
        dur_val = parse_seconds(cells[3])
        if dur_val is not None:
            section_dur_sum += dur_val
        sec_label = f"{sec_tag} ({time_win})" if time_win else sec_tag
        sections.append({
            "shots_raw": cells[0],
            "scene_ids": sids,
            "section_tag": sec_tag,
            "time_window": time_win,
            "duration_seconds": dur_val,
            "label": sec_label,
        })
        for sid in sids:
            scene_to_section[sid] = sec_label

    return {
        "declared_total_seconds": declared_total,
        "section_duration_sum": section_dur_sum,
        "sections": sections,
        "scene_to_section": scene_to_section,
    }


def sanitize_ascii_name(name: str, preserve_ext: bool = False) -> str:
    """Normalize non-ASCII/spaced path segments (e.g. 'Tháng 12 15 - 11 53' -> 'Thang_12_15_11_53')."""
    if preserve_ext and "." in name:
        p = Path(name)
        stem, suffix = p.stem, p.suffix
    else:
        stem, suffix = name, ""
    s = stem.replace("đ", "d").replace("Đ", "D")
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode("ascii")
    s = re.sub(r"[^A-Za-z0-9_-]+", "_", s)
    s = re.sub(r"(?:_+-+_*|_*-+_+)", "_", s)
    s = re.sub(r"_+", "_", s).strip("_-")
    return f"{s or 'unnamed'}{suffix.lower()}"


def _parse_fps(rate_str: str | None) -> float | None:
    if not rate_str or "/" not in str(rate_str):
        try:
            return float(rate_str) if rate_str else None
        except ValueError:
            return None
    num_s, den_s = str(rate_str).split("/", 1)
    try:
        num, den = float(num_s), float(den_s)
        return round(num / den, 3) if den > 0 else None
    except ValueError:
        return None


def ffprobe_media_info(path: Path) -> dict:
    """Probe width, height, duration, fps, and audio stream of an image or video via ffprobe."""
    info: dict = {
        "path": str(path),
        "name": path.name,
        "kind": "unknown",
        "width": None,
        "height": None,
        "aspect_ratio": None,
        "duration": None,
        "fps": None,
        "video_codec": None,
        "has_audio": False,
        "audio_codec": None,
        "sample_rate": None,
        "error": None,
    }
    try:
        out = subprocess.check_output(
            [
                "ffprobe", "-v", "error",
                "-show_entries",
                "format=duration,size:stream=index,codec_type,codec_name,width,height,r_frame_rate,pix_fmt,sample_rate,channels",
                "-of", "json", str(path),
            ],
            stderr=subprocess.STDOUT,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
        data = json.loads(out)
    except Exception as exc:
        info["error"] = str(exc)
        return info

    streams = data.get("streams") or []
    fmt = data.get("format") or {}
    v_stream = next((s for s in streams if s.get("codec_type") == "video"), None)
    a_stream = next((s for s in streams if s.get("codec_type") == "audio"), None)

    is_img_ext = path.suffix.lower() in (".jpg", ".jpeg", ".png", ".webp", ".bmp", ".tiff")
    info["kind"] = "image" if is_img_ext else ("video" if v_stream else "audio")
    if v_stream:
        w, h = v_stream.get("width"), v_stream.get("height")
        info["width"] = int(w) if w is not None else None
        info["height"] = int(h) if h is not None else None
        if info["width"] and info["height"]:
            info["aspect_ratio"] = round(info["width"] / info["height"], 4)
        info["video_codec"] = v_stream.get("codec_name")
        if not is_img_ext:
            info["fps"] = _parse_fps(v_stream.get("r_frame_rate"))
    if not is_img_ext and fmt.get("duration") not in (None, "N/A", ""):
        try:
            info["duration"] = round(float(fmt["duration"]), 3)
        except ValueError:
            pass
    if a_stream:
        info["has_audio"] = True
        info["audio_codec"] = a_stream.get("codec_name")
        if a_stream.get("sample_rate"):
            try:
                info["sample_rate"] = int(a_stream["sample_rate"])
            except ValueError:
                pass
    return info


def dhash_image(img_path: Path, hash_size: int = 8) -> int:
    """Compute a 64-bit difference hash (dHash) using Pillow."""
    from PIL import Image  # type: ignore

    resample = getattr(getattr(Image, "Resampling", Image), "BILINEAR")
    with Image.open(img_path) as im:
        gray = im.convert("L").resize((hash_size + 1, hash_size), resample)
        pixels = list(gray.getdata())
    bits = 0
    row_w = hash_size + 1
    for y in range(hash_size):
        row_off = y * row_w
        for x in range(hash_size):
            bits = (bits << 1) | (1 if pixels[row_off + x] > pixels[row_off + x + 1] else 0)
    return bits


def dhash_hamming(h1: int, h2: int) -> int:
    """Hamming distance between two integer perceptual hashes."""
    return (h1 ^ h2).bit_count()


def extract_video_first_frame(video_path: Path, out_png: Path) -> bool:
    """Extract frame 0 of a video to `out_png` for perceptual matching."""
    exe = shutil.which("ffmpeg")
    if not exe:
        try:
            import imageio_ffmpeg  # type: ignore
            exe = imageio_ffmpeg.get_ffmpeg_exe()
        except Exception:
            return False
    out_png.parent.mkdir(parents=True, exist_ok=True)
    proc = subprocess.run(
        [exe, "-hide_banner", "-loglevel", "error", "-y", "-i", str(video_path), "-frames:v", "1", str(out_png)],
        capture_output=True, text=True, encoding="utf-8", errors="replace",
    )
    return proc.returncode == 0 and out_png.exists() and out_png.stat().st_size > 0


def _redact_secret(raw: str) -> str:
    """Redact matched secret value so raw credentials never appear in gate stdout or JSON logs."""
    s = raw.strip()
    prefix = s[:6] if len(s) > 6 else s[:3]
    return f"{prefix}...[REDACTED len={len(s)}]"


def scan_secret_leaks(text: str, context_label: str, canon: dict, legacy: bool = False) -> list[str]:
    """Zero-Trust L0 check: detect signature-prefixed API keys, bot tokens, cookies, and private keys."""
    if legacy or not text:
        return []
    patterns = (canon.get("policy") or {}).get("secret_leak_patterns") or []
    hits: list[str] = []
    seen: set[tuple[str, int]] = set()
    for entry in patterns:
        if not isinstance(entry, dict) or not entry.get("regex"):
            continue
        name = str(entry.get("name", "SECRET"))
        rx = re.compile(str(entry["regex"]))  # case-sensitive by design (avoids 'ASIA' prose false positives)
        for m in rx.finditer(text):
            key = (name, m.start())
            if key in seen:
                continue
            seen.add(key)
            redacted = _redact_secret(m.group(0))
            hits.append(
                f"[{context_label}] SECRET LEAK ({name}): {redacted} detected — "
                f"remove raw secret immediately, rotate credential, and use .env / local Admin Console / credential_id."
            )
    return hits

