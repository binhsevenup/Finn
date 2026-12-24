# CHECKPOINT 1 — GÓI DUYỆT REF MỘT LẦN CHO `EP_41 – EP_45`

> **Mục đích:** Giúp người dùng duyệt toàn bộ Ref Phase 1 của 5 tập (`EP_41..EP_45`) trong một lượt trước khi khóa `00_visual_truth_XX.md` và sang viết KB (`Phase 2`).
> **Quy tắc cứng:** Tất cả ô duyệt đều để trống cho người dùng chọn. Agent không tự duyệt, không tạo `00_visual_truth_XX.md` chính thức trước khi Checkpoint 1 được chốt.
> **Hàng đợi sản xuất (`studio_queue.json`):** `EP_41` (`active_next`) → `EP_42..EP_45` (`queued`). Giới hạn WIP: tối đa `1` tập KB/prompt + `1` tập render tại một thời điểm.

---

## 0. Quyết Định Chung Cấp Series (áp dụng cho cả 5 tập)

- **Câu hỏi cần người dùng chốt về chân Fin (`@char_fin`):** Trong các ảnh khóa tỷ lệ (`props_scale_ep41..45`), Fin đang đi chân trần ngay cả ở bối cảnh công cộng/ngoài trời (sân pizza, đồi diều, siêu thị, nông trại bùn, boardwalk biển).
  - [ ] **Phương án A:** Giữ canon Fin đi chân trần mọi bối cảnh (để đồng nhất `@char_fin` gốc, không phải tạo thêm outfit variant).
  - [ ] **Phương án B:** Thêm giày/dép theo bối cảnh ngoài trời/công cộng (nêu rõ tập nào cần bổ sung ref).
  - Ghi chú của người dùng: `................................................................`

---

## 1. `EP_41` — *Fin Made a GIANT Pizza Dough! It Stretched Across the Whole Restaurant!* (`active_next`)
- **Chế độ giao hàng:** `muse2_macro` (`58` cảnh `100% [REAL]`, `14–16` macro clips dự kiến)
- **Contact Sheet:** [refs_contact_sheet_41.jpg](file:///e:/Finn/EP_41/refs_contact_sheet_41.jpg) (`ok`, không stale)
- **Độ đầy đủ tài sản:** `refs/` **`11/11` đủ** (`props_ep41_grid` & `props_scale_ep41` là review-only) · `00_visual_truth_41.md`: `unapproved_file` (tồn tại bản nháp từ phiên trước, **bị gate chặn** cho tới khi người dùng duyệt Checkpoint 1)
- **Điểm mạnh:** Khóa sẵn 2 ref trạng thái quan trọng (`char_ben_dough_hat_ep41`, `env_27_courtyard_giant_dough_ep41`), không có lò lửa/nhiệt (100% kids-safe), sẵn sàng đi đầu hàng đợi ngay sau khi duyệt.
- **Rủi ro cần người dùng lưu ý:** Độ đàn hồi khối bột `120 cm` kéo qua 2 bàn gỗ dễ bị model làm đứt/biến mất nếu không neo chặt `env_27_courtyard_giant_dough_ep41` ở các cảnh `016–038`; quyết định chân Fin ở sân pizza (mục 0).
- **Quyết định Checkpoint 1 (`EP_41`):**
  - [ ] Approve
  - [ ] Approve with notes: `................................................................`
  - [ ] Reject (nêu ảnh cần làm lại): `......................................................`
  - Người duyệt: `____________` · Ngày duyệt: `____-__-__`

---

## 2. `EP_42` — *Fin Tied 5 GIANT Kites to the Picnic Basket... And It FLEW AWAY!* (`queued`, chờ `EP_41`)
- **Chế độ giao hàng:** `muse2_macro` (`58` cảnh `100% [REAL]`, `14–16` macro clips dự kiến)
- **Contact Sheet:** [refs_contact_sheet_42.jpg](file:///e:/Finn/EP_42/refs_contact_sheet_42.jpg) (`ok`, không stale)
- **Độ đầy đủ tài sản:** `refs/` **`11/11` đủ** · `00_visual_truth_42.md`: `unapproved_file` (bị gate chặn tới khi duyệt Checkpoint 1)
- **Điểm mạnh:** Đã tách rõ 2 trạng thái giỏ bay (`pre-snag` và `post-snag` có mũ rơm + khăn hồng), giúp chống trôi đạo cụ trên không.
- **Rủi ro cần người dùng quyết:** Bối cảnh đồi trống rộng kết hợp **5 dây diều** rất dễ rối/nhân bản dây hoặc mất bớt diều khi render video; cần xác nhận có giữ nguyên 5 diều hay cho phép gom cụm dây rõ nét ở các góc trung/cận.
- **Quyết định Checkpoint 1 (`EP_42`):**
  - [ ] Approve
  - [ ] Approve with notes: `................................................................`
  - [ ] Reject (nêu ảnh cần làm lại): `......................................................`
  - Người duyệt: `____________` · Ngày duyệt: `____-__-__`

---

## 3. `EP_43` — *Fin Pulled the BOTTOM Watermelon! It Rolled Through the ENTIRE Supermarket!* (`queued`, chờ `EP_41`)
- **Chế độ giao hàng:** `muse2_macro` (`58` cảnh `100% [REAL]`, `14–16` macro clips dự kiến)
- **Contact Sheet:** [refs_contact_sheet_43.jpg](file:///e:/Finn/EP_43/refs_contact_sheet_43.jpg) (`ok`, không stale)
- **Độ đầy đủ tài sản:** `refs/` **`11/11` đủ** · `00_visual_truth_43.md`: `unapproved_file` (bị gate chặn tới khi duyệt Checkpoint 1)
- **Điểm mạnh:** Có đủ 2 environment-state anchor (`produce_tumbled`, `aisle_tissue_mess`) chống lỗi background reset trong cảnh lộn xộn.
- **Rủi ro cần người dùng quyết:** Bối cảnh siêu thị dễ phát sinh **chữ giả (gibberish text)** trên bao bì ngũ cốc/biển kệ nếu góc máy tiến quá sát; cần chốt nguyên tắc tránh cận cảnh bao bì có chữ và kiểm OCR chặt khi render. Ngoài ra chốt quy tắc chân Fin trong siêu thị (mục 0).
- **Quyết định Checkpoint 1 (`EP_43`):**
  - [ ] Approve
  - [ ] Approve with notes: `................................................................`
  - [ ] Reject (nêu ảnh cần làm lại): `......................................................`
  - Người duyệt: `____________` · Ngày duyệt: `____-__-__`

---

## 4. `EP_44` — *Fin Had 5 Minutes to Keep the Baby Piggy Clean... It Jumped Straight Into the MUD!* (`queued`, chờ `EP_41`)
- **Chế độ giao hàng:** `muse2_macro` (`58` cảnh `100% [REAL]`, `14–16` macro clips dự kiến)
- **Contact Sheet:** [refs_contact_sheet_44.jpg](file:///e:/Finn/EP_44/refs_contact_sheet_44.jpg) (`ok`, không stale)
- **Độ đầy đủ tài sản:** `refs/` **`11/11` đủ** · `00_visual_truth_44.md`: `unapproved_file` (bị gate chặn tới khi duyệt Checkpoint 1) · **Trạng thái:** `READY` (chờ duyệt Checkpoint 1)
- **Điểm mạnh:** Thiết kế heo con `40 cm` tách riêng sheet 4 góc và sheet 2×2 chuyển trạng thái (`Clean / Muddy / Straw / Feather`).
- **Rủi ro cần người dùng quyết:**
  1. Trạng thái **nhân vật dính lông gà** nhắc trong `idea_44.md` hiện chưa có ref nhân vật riêng — chốt xem chỉ cần mô tả nhẹ trong prompt hay cần tạo thêm ref trạng thái.
  2. Chốt quy tắc chân Fin ở nông trại bùn (mục 0).
- **Quyết định Checkpoint 1 (`EP_44`):**
  - [ ] Approve
  - [ ] Approve with notes: `................................................................`
  - [ ] Reject (nêu ảnh cần làm lại): `......................................................`
  - Người duyệt: `____________` · Ngày duyệt: `____-__-__`

---

## 5. `EP_45` — *Fin Jammed the Ice Cream Lever! A GIANT 150cm Ice Cream Tower Almost Fell!* (`queued`, chờ `EP_41`)
- **Chế độ giao hàng:** `muse2_macro` (`58` cảnh `100% [REAL]`, `14–16` macro clips dự kiến)
- **Contact Sheet:** [refs_contact_sheet_45.jpg](file:///e:/Finn/EP_45/refs_contact_sheet_45.jpg) (`ok`, không stale)
- **Độ đầy đủ tài sản:** `refs/` **`11/11` đủ** · `00_visual_truth_45.md`: `unapproved_file` (bị gate chặn tới khi duyệt Checkpoint 1) · **Trạng thái:** `READY` (chờ duyệt Checkpoint 1)
- **Điểm mạnh:** Đã có hero prop `props_ep45_giant_tower_hero` khóa thứ tự 5 vòng màu kem `150 cm`.
- **Rủi ro cần người dùng quyết:**
  1. Cần khóa rõ **tiến trình kem chảy theo thời gian** (tươi nguyên → nhỏ giọt nhẹ → dính mũi kem dâu ở nhánh `031–034` → chia 4 bát sundae) trong `continuity_ledger_45.md` để tránh tháp kem tự đông cứng lại giữa chừng.
  2. Chốt quy tắc chân Fin trên boardwalk gỗ (mục 0).
- **Quyết định Checkpoint 1 (`EP_45`):**
  - [ ] Approve
  - [ ] Approve with notes: `................................................................`
  - [ ] Reject (nêu ảnh cần làm lại): `......................................................`
  - Người duyệt: `____________` · Ngày duyệt: `____-__-__`

---

## Quy trình sau khi người dùng ký duyệt Checkpoint 1
1. Ghi nhận `human_checkpoints.idea_and_refs_approved = true`, `idea_and_refs_approved_by`, `idea_and_refs_approved_at`, và cập nhật ghi chú vào `decisions_XX.md` + `tag_registry_XX.md`.
2. Chạy `python .agents/skills/fins-wonder-world-studio/scripts/fww_autopilot.py init-visual-truth --ep-dir EP_XX` để khởi tạo `00_visual_truth_XX.md` chính thức (lệnh tự chặn nếu `idea_and_refs_approved != true`; bản `--draft` sẽ bị `audit_gate.py` chặn ở Phase 2).
3. Chỉ tập đang ở vị trí `active_next` trong `studio_queue.json` (mặc định `EP_41`) được phép bước sang viết KB (`Phase 2`) theo giới hạn WIP (`max 1 KB/prompt`).
