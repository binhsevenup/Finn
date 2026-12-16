---
name: fww-idea-agent
description: Step 1 Idea, Pedagogical Selection & 54/60-Scene Causal Outline Skill for FIN'S WONDER WORLD (v7.8-FWW). Designs funny kid-safe household slapstick stories with 2 A1-A2 grammar structures, 5 vocabulary words, interactive A/B Quiz, and Gate 1 checklist.
---
# IDEA & CAUSAL OUTLINE SKILL (`STEP 1 — FIN'S WONDER WORLD v7.8-FWW`)

Đầu vào: Ý tưởng thô của tập mới (hoặc chủ đề từ vựng/tình huống gia đình).
Đầu ra: `EP_XX/idea_XX.md` vượt qua Gate 1 (`0 errors`).

## Cấu Trúc 6 Mục Bắt Buộc Của `idea_XX.md`
1. **Hồ Sơ Định Vị Tập (`Episode Brief`):** Mã tập `EP_XX`, chế độ xuất (`HYBRID_54` mặc định hoặc `FULL_AI_60`), `Cast Mode` (`FIN_RUBY` / `FIN_BEN` / `FIN_EMMA` / `FIN_ALEX` / `FULL_FAMILY`), bối cảnh chính & khóa ánh sáng `~5500K`.
2. **Thiết Kế Sư Phạm Tiếng Anh `A1–A2 Slow English` (`GR-*` & `VC-*` — dùng tiền tố chữ cái ở cột 1):**
   - `GR-01`, `GR-02`: 2 cấu trúc câu thực dụng bật ra tự nhiên từ tình huống hài (ví dụ `It looks like + [noun]`, `My + [noun] + are so + [adjective]`).
   - `VC-01..VC-05`: 5 từ vựng đơn giản gắn trực tiếp với đạo cụ/hành động trong tập (kèm IPA, từ loại, nghĩa tiếng Anh 3–5 từ, câu ví dụ).
3. **Chuỗi Nhân–Quả Vật Lý Hoạt Hình & Ranh Giới An Toàn (`Causal Escalation Chain`):**
   - Tối đa **3–4 đợt biến đổi vật chất rõ nét** (*Khô/Đổ → Lan rộng/Bay bụi → Gặp nước/Hoá keo dính → Đỉnh điểm hài hước dùng làm Thumbnail*), thay thế lối lặp 6 vòng đứng yên một chỗ của bản bàn giao cũ.
   - **Bài học nhịp phim từ `EP_26` (Bắt buộc áp dụng từ `EP_27+`):**
     1. **Hook nhanh 15–20s:** Đẩy cú sự cố hài đầu tiên vào ngay cảnh `004–005` (tránh mở đầu chậm quá `25–30s`).
     2. **Chèn 1 nhịp Suýt Bị Phát Hiện (`Mid-Story Near-Miss Cameo`, ~cảnh `015–018`):** Tránh để Fin độc diễn quá `15` cảnh liên tục; cho 1 thành viên gia đình (Ruby/Alex/Ben/Emma) thoáng ghé ngang hoặc hỏi vọng vào để tăng kịch tính hài.
     3. **Hồi IV cô đọng (`6–7 cảnh`) + Cú Gag Kết Nhẹ (`Button Gag`):** Kết tập bằng 1 chi tiết callback hài hước nhỏ dễ thương ở cảnh `052–053` trước khi cả nhà vẫy tay chào (`054`).
   - Kiểm chứng 100% đạo cụ an toàn cho trẻ nhỏ.
4. **Bảng Bàn Giao Tài Sản (`Asset Handoff: [REUSED] vs [NEW]`):** Kế thừa nhân vật/phòng đã có trong `EP_00_MASTER_REFS`, chỉ đánh dấu `[NEW: EP_XX]` cho lưới đạo cụ `props_epXX_grid`, trang phục mới hoặc phòng mới.
5. **Bảng Dàn Ý Phân Cảnh (`001..054` hoặc `001..060`):** Cột 1 = mã 3 chữ số `001..NNN`, cột 2 ghi Hồi + Nhãn `[REAL]` / `[TEACH]` / `[QUIZ_BOARD]` / `[SCEN_A]` / `[VOCAB_CARD]` / `[CTA]`, cột 4 ghi `@env_xx (cell N / sub_N / single)`.
6. **Checklist Kiểm Định Gate 1 (`G1-01..G1-12`):** Cột 1 luôn bắt đầu bằng `G1-`.
