# 04. QUẢN TRỊ NGỮ CẢNH (`CONTEXT ENGINEERING`) & VẬN HÀNH ĐA AGENT (v7.5)

> **Mục tiêu:** Khi sản xuất một bộ phim dài (50–200 cảnh), lỗi hỏng ở nửa sau hiếm khi do mô hình yếu — mà thường đến từ **suy thoái ngữ cảnh (`Context Rot`)** trong phiên làm việc kéo dài. Quản trị ngữ cảnh tốt giúp chất lượng Hồi IV sắc bén ngang hoặc hơn Hồi I.

---

## 1. Vùng Thông Minh (`Smart Zone ~40%`) vs Vùng Suy Thoái (`Dumb Zone`)

- **Hiện tượng thực tế:** Dù mô hình ngôn ngữ có cửa sổ ngữ cảnh lớn, chất lượng suy luận và độ tuân thủ luật bắt đầu suy giảm rõ rệt khi cuộc hội thoại kéo dài và bị nhồi quá nhiều lịch sử thử–sai cũ.
  - **`The Smart Zone` (~40% dung lượng cửa sổ ngữ cảnh trở xuống):** AI bám sát luật gốc, ít lặp khuôn, giữ chính xác chi tiết liên tục.
  - **`The Dumb Zone` (ngữ cảnh quá tải/nhiễu):** Phát sinh ảo giác (`Hallucination`), nịnh bợ đồng tình mù quáng (`"You're absolutely right"`), kết quả kém tái lập (`less Reproducible`), và tích tụ nợ kỹ thuật (`Brownfield / Technical Debt` — AI phải xử lý đống lộn xộn từ các lượt sửa trước).

### Thứ Tự Mức Độ Nguy Hại Của Lỗi Ngữ Cảnh (Sửa Từ Cao Xuống Thấp)
1. **Thông tin sai (`Incorrect Information`)** — nguy hiểm nhất (VD: tài liệu cũ lệch với quyết định mới của đạo diễn).
2. **Thiếu thông tin (`Missing Information`)** — AI phải tự bịa để lấp chỗ trống.
3. **Quá nhiều nhiễu (`Too Much Noise`)** — lịch sử chat dài dòng, câu hỏi ngoài phạm vi (`OOS`), bản nháp lỗi cũ không được dọn.

**4 trục kiểm soát ngữ cảnh tối ưu:** `Correctness` (Chính xác) — `Completeness` (Đầy đủ) — `Size` (Gọn) — `Trajectory` (Đúng quỹ đạo nhiệm vụ).

---

## 2. `Frequent Intentional Compaction` & Kiến Trúc 3 Pha Tách Phiên

### 2.1. Nén Ngữ Cảnh Có Chủ Ý + Phân Vai `Parent Agent / Sub-Agent`
- **Không bắt 1 phiên chat duy nhất vừa đọc hàng chục file lớn vừa viết kịch bản vừa soi lỗi 200 cảnh.**
- **Phân vai chuẩn:**
  - **`Sub-Agents` (Khâu đọc/nghiên cứu/rà soát nặng):** Đọc file dài, phân tích video/ảnh, soi lỗi liên tục → **nén lại thành báo cáo ngắn, sạch, có cấu trúc** (JSON/Markdown/bảng).
  - **`Parent Agent` (Phiên điều phối/viết chính):** Chỉ tiếp nhận token sạch đã nén + lát cắt tài liệu đúng phạm vi batch hiện tại (cảnh `N-1..N+K`), giữ phiên luôn nằm gọn trong **`Smart Zone (~40%)`**.
- **Khi thấy dấu hiệu rơi vào `Dumb Zone`** (AI bắt đầu lặp câu, quên luật, phải nhắc đi nhắc lại một lỗi): **DỪNG cãi qua lại** → chép quyết định đã chốt vào file nguồn (`decisions.md` / `plan.md`) → **mở phiên mới (`Refresh Context`)** chỉ nạp file nguồn sạch.

### 2.2. Tách Luồng Công Việc Thành 3 Pha Độc Lập
Tránh rơi vào cảnh AI *"tự phát minh lại bánh xe"* (`Reinventing the wheel`) hoặc phá hỏng phần đã làm tốt:
1. **Pha 1 — `Research / Audit`:** Khảo sát tài liệu, soi bảng khung/kịch bản, xuất biên bản chẩn đoán (`research.md` hoặc `qc_notes.md`).
2. **Pha 2 — `Planning`:** Chốt giải pháp, danh mục chỉnh sửa, `edit_plan.json` và kế hoạch từng batch (`plan.md`).
3. **Pha 3 — `Batch Implementation`:** Thực thi từng cụm nhỏ theo đúng `plan.md`, chạy bộ kiểm tự động (`evals / gates`) sau mỗi cụm rồi mới chuyển cụm tiếp theo.

### 2.3. Định Dạng Prompt Tối Ưu Cho Hệ Thống Agent
- Dùng cấu trúc phân ranh rõ ràng (**XML hoặc Markdown phân cấp**) thay vì đoạn văn dài không ngắt nhịp; dùng **JSON** cho dữ liệu truyền giữa các công cụ tự động.
- Cung cấp **Brief 3 phần** cho mọi lượt giao việc: `(1) Nhiệm vụ cụ thể` + `(2) Ngữ cảnh/phạm vi file` + `(3) Mục tiêu cuối cùng & Tiêu chí nghiệm thu`.
- Với prompt rất dài, **nhắc lại 1–2 ràng buộc sống còn** ở cuối để chống trôi chú ý, và dùng **1–2 ví dụ chuẩn (`few-shot`)** thay vì mô tả lý thuyết dài dòng.

---

## 3. Chín Kỹ Năng Cốt Lõi Khi Làm Việc Với AI Hiện Đại (Khung Chuẩn Đánh Giá Đội Ngũ)

Dùng 9 trục sau để rèn kỹ năng cá nhân và thiết kế quy trình làm phim AI bền vững:

| # | Kỹ năng | Ứng dụng trực tiếp vào sản xuất phim AI |
|---|---|---|
| **1** | **Lập trình bằng ngôn ngữ tự nhiên** (`Programming in natural language`) | Thiết kế hệ thống câu lệnh có cấu trúc, biến số và điều kiện rẽ nhánh thay vì chat ngẫu hứng. |
| **2** | **Viết rõ ràng, không mơ hồ** (`Clear, unambiguous, precise writing`) | Mọi hành động phải có chủ thể, động từ nhìn thấy được, tay cầm, hướng màn hình và kết quả vật lý. |
| **3** | **Kỹ thuật chuẩn hóa khái niệm** (`Conceptual engineering`) | Phân rã các từ cảm tính (*"điện ảnh hơn"*, *"căng thẳng hơn"*, *"sang trọng"*) thành thông số kiểm chứng được (khoảng cách, cỡ cảnh, ánh sáng, chất liệu, nhịp cắt). |
| **4** | **Xây dựng bộ chấm điểm khoa học** (`Creating evals with a scientific mindset`) | Không chấm cảm tính; dùng bảng duyệt `0,5s`, sổ đếm liên tục và script kiểm lỗi tự động. |
| **5** | **Tư duy sản phẩm** (`Product thinking`) | Thiết kế hành vi lý tưởng của AI theo đúng trải nghiệm khán giả mục tiêu (phim dài vs phim ngắn, Tây vs Á). |
| **6** | **Kiểm thử biên** (`Stress & edge-case testing`) | Thử nghiệm từ tình huống khó nhất (nhân vật bất đối xứng, đông người, tương tác vật lý) trước khi nhân bản hàng loạt. |
| **7** | **Hiểu bản chất mô hình** (`Understanding LLMs & Diffusion`) | Hiểu `token`, `chunking`, `context window`, `latent space`, `CFG` để chẩn đoán đúng gốc bệnh thay vì đoán mò. |
| **8** | **Tổng hợp & xử lý dạng lỗi** (`Aggregating failure modes`) | Ghi nhật ký lỗi (`lessons.md`), phân loại nguyên nhân gốc và chuyển hóa thành quy tắc ngăn tái diễn. |
| **9** | **Khả năng mở rộng** (`Scalability across inputs`) | Dùng Từ khóa Cha (`figure`, `outfit`), biến `[PLACEHOLDER]` và template chuẩn hóa để tái dùng cho cả series. |

---

## 4. Vệ Sinh Đường Dẫn Workspace (`Workspace Path Hygiene`)

Một lỗi hạ tầng cực kỳ phổ biến làm gãy hàng loạt công cụ Python, FFmpeg, ComfyUI, Git và khiến **AI Coding Agent không đọc/ghi trực tiếp được file**:

- **Cấm tiếng Việt có dấu** trong tên thư mục và tên tệp dự án/tài sản.
- **Cấm khoảng trắng (`space`)** trong đường dẫn làm việc (tránh lỗi tách tham số dòng lệnh).
- **Chuẩn hóa bằng chữ thường ASCII + dấu gạch dưới `_`** (ví dụ: `ep_07`, `storyboard_4a`, `tai_lieu_hoc_tap`, `char_hero_turnaround.png`).
- **Giữ cấu trúc thư mục nông gần ổ gốc** cho các bộ cài AI cục bộ (ví dụ `G:\ai_tools\comfyui`) để tránh giới hạn độ dài đường dẫn trên Windows.
