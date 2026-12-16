# TỔNG HỢP CẢI TIẾN QUY TRÌNH LÀM PHIM AI (SAU MỐC PLAYBOOK STORYBOARD 10s/15s)

> **Tính chất tài liệu:** Bản tổng hợp **trung lập 100%** (không gắn tên dự án, tên nhân vật, tên tập phim hay thông số chưa kiểm chứng về giá/hạn mức công cụ). Được đúc kết từ chuỗi cải tiến thực chiến trong sản xuất, kiểm định và sửa phim AI sau khi áp dụng bộ quy chuẩn Storyboard 10s/15s (`ID |`), để làm tài liệu học tập và nâng cấp quy trình cho các dự án phim AI khác.

---

## PHẦN I. KỶ LUẬT NGUỒN SỰ THẬT & VÒNG LẶP SỬA PHIM

### 1. Thứ tự Nguồn sự thật 7 tầng (`Source-of-Truth Hierarchy`)
Khi nhiều tài liệu trong dự án mâu thuẫn nhau (ví dụ thông số ở kịch bản cũ lệch với quyết định mới của đạo diễn), mọi Agent và người thực hiện bắt buộc tuân theo thứ tự ưu tiên từ cao xuống thấp:
1. **Quyết định mới nhất của người dùng / Showrunner** (ghi rõ ngày, phạm vi áp dụng trong file `decisions.md`).
2. **Luật gốc / Canon hệ thống** (luật cứng văn bản + dữ liệu cấu hình).
3. **Danh mục mã tài sản (`Tag Registry`) + Ảnh tham chiếu (`Refs`) đã được duyệt hình.**
4. **Đề cương / Nhân–quả cốt truyện (`Idea`).**
5. **Kịch bản phân cảnh chi tiết (`KB`) + Sổ liên tục (`Continuity Ledger`).**
6. **Kế hoạch dựng và chia shot (`edit_plan.json`).**
7. **Prompt đầu ra** (Prompt ảnh Storyboard Sheet & Prompt Video).

* **Quy tắc xử lý xung đột:**
  * Khi phát hiện tài liệu dưới lệch với tài liệu trên $\rightarrow$ **phải sửa từ nguồn cao nhất truyền xuống**, không vá ngọn ở prompt hoặc chỉnh từng ảnh rời rạc.
  * Khi chưa có quyết định chốt $\rightarrow$ **tuyệt đối không tự chọn một phía để làm**; báo lên người dùng chốt vào `decisions.md` rồi mới triển khai.
  * Không áp ngược quyết định của giai đoạn sau về ghi đè trạng thái của các cảnh trước đã chốt, trừ khi có yêu cầu rõ ràng.

### 2. Vòng lặp sửa lỗi 7 bước & Phân chia 3 tầng bài học
* **Vòng lặp sửa phim chuẩn:**
  `Làm → Kiểm tra → Xác định nguyên nhân gốc → Sửa từ tài liệu nguồn → Rút thành quy tắc → Lưu vào quy trình → Kiểm tra lại ở lần sản xuất sau.`
  Mỗi lỗi lớn sau khi sửa xong cần ghi lại vào nhật ký bài học (`lessons.md`): *vị trí lỗi, nguyên nhân gốc, file nguồn đã sửa, và cách phát hiện ở lần sau*.
* **Phân tách 3 tầng bài học (tránh trộn luật riêng thành luật chung):**
  1. **Tầng riêng phân đoạn/tập (`Project/Episode Overrides`):** Đặc thù nhân vật, đạo cụ, quy tắc thế giới của riêng tác phẩm đó.
  2. **Tầng chung một series (`Series Canon`):** Quy tắc tái dùng xuyên suốt nhiều tập (chỉ đưa vào khi bài học lặp lại hoặc được duyệt nâng cấp).
  3. **Tầng trung lập/toàn cục (`Universal Production Rules`):** Quy chuẩn kỹ thuật áp dụng được cho mọi dự án phim AI.
* **Tách thông tin kiểm chứng được:** Tài liệu quy trình chỉ lưu kỹ thuật, cấu trúc và bằng chứng quan sát được; không đưa giá cả, hạn mức thay đổi theo thời điểm, suy đoán nội bộ của mô hình AI hay mẹo lách kiểm duyệt vào luật gốc.

### 3. Brief giao việc 3 phần & Bản đồ tổng quan HTML (`Overview Map`)
* **Brief giao việc cho AI luôn đủ 3 phần:**
  1. **Nhiệm vụ:** Làm cụ thể thao tác gì ngay lúc này.
  2. **Ngữ cảnh:** Đang xử lý file nào, thuộc giai đoạn nào, dữ liệu nền ra sao.
  3. **Mục tiêu cuối cùng:** Kết quả đó dùng để kiểm tra hay phục vụ bước nào tiếp theo *(ví dụ: "Đọc kịch bản 041–060 để phát hiện điểm đứt gãy liên tục trước khi tạo ảnh" thay vì chỉ nói "Đọc kịch bản")*.
* **Bản đồ tổng quan trước khi sửa (`overview.html`):** Trước khi bắt đầu đợt rà soát hoặc bàn giao sửa phim, tạo một trang HTML hiển thị danh sách storyboard hiện hành, liên kết tới prompt/video, sơ đồ quan hệ, trạng thái nhân vật và danh mục lỗi để con người nắm toàn cảnh trong vài phút.
* Tách biệt **biên bản đánh giá của người/hệ thống QC (`qc_notes.md`)** với **bài học rút ra cho quy trình (`lessons.md`)**.

---

## PHẦN II. TIẾN HÓA STORYBOARD-TO-VIDEO: MỘT TẤM NHIỀU KHUNG

### 4. Chuyển từ ảnh keyframe rời sang MỘT tấm Storyboard Sheet duy nhất (3–6 ô/clip)
* **Vấn đề của ảnh keyframe đơn lẻ:** Tạo 3–7 ảnh keyframe riêng biệt cho 1 clip dễ làm khuôn mặt, trang phục, bối cảnh và hướng ánh sáng trôi giữa các ảnh, đồng thời tiêu tốn nhiều lượt tạo ảnh.
* **Giải pháp chuẩn mới:**
  * **Mỗi clip tạo đúng MỘT tấm ảnh Storyboard Sheet chứa từ 3 đến 6 khung hình liên tiếp trong một lần gọi.** Bỏ hẳn việc tạo và nối chuỗi ảnh keyframe độc lập (`001a`, `001b`...).
  * **Bố cục chuẩn theo số khung:**
    * 3 khung: 1 hàng ngang 3 ô.
    * 4 khung: lưới 2 + 2.
    * 5 khung: 2 ô lớn ở hàng trên + 3 ô ở hàng dưới.
    * 6 khung: lưới 3 + 3.
    * *(Gợi ý chọn khung: clip 10s thường dùng 3–4 khung, clip 15s thường dùng 4–6 khung tùy mật độ biến cố — không ép cố định một con số).*
  * **Các khóa bắt buộc trong Prompt tạo tấm Sheet (Pha I):**
    1. Khẳng định tạo mới hoàn toàn từ ảnh thiết kế gốc (*không chỉnh sửa, sao chép hay đồ lại tấm sheet lỗi cũ*).
    2. Khóa số lượng khung chính xác (`EXACTLY N panels`).
    3. Nhãn số thứ tự và thời gian (`01 · 00–03s`, `02 · 03–06s`...) chỉ đặt ở **phần viền giấy ngoài khung hình (gutter)**; **cấm chữ, hộp thoại hay watermark bên trong vùng ảnh**.
    4. Khai báo rõ vai trò từng ảnh tham chiếu đầu vào (`image1 = ...`).
    5. Khai báo quan hệ khung–shot: `N key moments within K shots` ($K \le 3$ shot, dùng cắt thẳng).
    6. **Mỗi khung phải là một hành động đọc được khác nhau**; khung cuối luôn mang trạng thái tiếp diễn hành động, không để nhân vật đứng tạo dáng nghỉ.
  * **Phân vai giữa Pha I (Ảnh Sheet) và Pha II (Video JSON):**
    * **Pha I (Storyboard Sheet)** gánh toàn bộ phần tĩnh: bố cục, tách lớp tiền–trung–hậu cảnh, chống dàn hàng ngang, vật che chắn có chủ đích, tọa độ trái/phải màn hình, tư thế và ánh sáng.
    * **Pha II (Video JSON)** chỉ gắn **đúng 1 tag tấm storyboard của clip đó (`@NNNsb`)** + các tag gốc tối cần thiết (trong giới hạn slot tham chiếu của công cụ, ví dụ $\le 7$), và tập trung mô tả **chuyển động máy, chuyển đổi nét, nhịp hành động `timed_beats` trỏ vào từng `storyboard_panel`, âm thanh và `lip_sync`**; kèm lệnh cấm tuyệt đối render viền khung hay nhãn chữ của tấm sheet vào video.

### 5. Nối tiếp bằng Khung cuối thật (`True Last Frame`) & Bảng duyệt video 0,5s
* **Nối tiếp giữa 2 clip liền kề:** Khi clip sau nối trực tiếp cùng cú máy/bối cảnh với clip trước đã duyệt, dùng công cụ tách **chính xác frame cuối cùng đã giải mã của file video trước** (`NNNend.png`) để làm ảnh neo đầu vào cho khung 01 của clip sau. Tuyệt đối không dùng frame ước lượng bằng mắt hay frame của video lỗi chưa duyệt.
* **Bảng duyệt video mỗi 0,5 giây (`0.5s Contact Sheet`):**
  * Mọi video sau khi render bắt buộc chạy qua script tạo lưới ảnh chụp mẫu **cách nhau 0,5 giây** (dùng công cụ xử lý video tại máy như `ffmpeg`) trước khi đánh giá đạt hay không.
  * Mục đích: Phát hiện chính xác các lỗi chỉ lộ ra trong chuyển động (nhân vật tự co/giãn kích thước giữa chừng, tay cầm đổi bên, cửa phương tiện tự mở khi đang di chuyển, thừa đoạn đứng chờ trơ mặt cuối clip, hoặc nhép miệng sai thời điểm).
* **Nguyên tắc sửa bản lỗi:**
  * Gate kiểm văn bản đạt `0 errors` **không đồng nghĩa** ảnh/video đã đạt. Mọi sản phẩm tạo ra đều giữ trạng thái `render review pending` cho tới khi kiểm trực quan xong.
  * Khi sửa tấm sheet hoặc video bị lỗi: tạo mới lại từ ảnh gốc + prompt đã chỉnh, lưu sang phiên bản mới (`_v2`, `_v3`), giữ bản lỗi để đối chiếu; **bản mới không thừa hưởng trạng thái "đã duyệt" của bản cũ**.

---

## PHẦN III. KIỂM SOÁT LIÊN TỤC VẬT LÝ, TRẠNG THÁI & SỔ ĐẾM

### 6. Sổ liên tục chi tiết (`Continuity Ledger`)
Lập sổ theo dõi từng cảnh/clip với 7 trường thông tin bắt buộc (ô không áp dụng ghi `—`):
| Cột | Nội dung phải khóa |
| :--- | :--- |
| **ID** | Mã cảnh/clip khớp `edit_plan.json` |
| **Cast, position & direction** | Vị trí nhân vật, tư thế, hướng nhìn / hướng di chuyển |
| **Props + hand** | Mọi đạo cụ đang giữ phải ghi rõ **tay trái / tay phải / hai tay / đang cất** |
| **Wardrobe state** | Trạng thái trang phục, phụ kiện (mở/đóng, đội/treo, sạch/bẩn) |
| **Body marks + side** | Vết thương, băng gạc, dấu xước ghi rõ **bên trái hay bên phải cơ thể/phương tiện** |
| **Count `real/visible`** | Cặp số lượng **Thực tế tồn tại / Nhìn thấy trong khung** (ví dụ: `items 3/1`) |
| **Change + cause** | Trạng thái nào thay đổi trong cảnh và **nguyên nhân vật lý tạo ra nó** |

* **Luật bảo toàn số lượng:** `visible` không bao giờ lớn hơn `real`. Nếu `visible < real`, cột ghi chú phải nêu rõ lý do (*bị che khuất, nằm trong khoang kín, ngoài khung hình*).
* **Bảng đếm vật tiêu hao & mục tiêu:** Đạn, vật phẩm thả, nhiên liệu hay số lượng đối tượng truy đuổi phải có bảng đếm xuyên chuỗi cảnh. **Một lần tấn công/thả hụt không được tự động trừ đi số mục tiêu đang hoạt động.**

### 7. Khóa tọa độ Ghế / Phương tiện & Đổi vai trò có diễn tiến (`A → B → C`)
* **Khóa tọa độ phương tiện vs tọa độ màn hình (`Screen-Left / Screen-Right`):**
  * Luôn xác định ghế theo phương tiện trước (`vehicle-left` = ghế trái của xe/tàu; `vehicle-right` = ghế phải của xe/tàu).
  * **Nhìn từ sau ra trước:** `vehicle-left` nằm bên `Screen-Left`, `vehicle-right` nằm bên `Screen-Right`.
  * **Nhìn từ trước qua kính lái vào trong:** Bắt buộc đảo chiều màn hình (`vehicle-left` nằm bên `Screen-Right`, `vehicle-right` nằm bên `Screen-Left`).
  * Cảnh báo: Khi viết prompt cho các cảnh dễ đảo ghế, ưu tiên giữ một phía góc quay nhất quán (hoặc chỉ nhìn từ phía sau qua vai) nếu không có nhu cầu đổi góc bắt buộc.
* **Diễn tiến chuyển trạng thái ($A \rightarrow B \rightarrow C$):**
  * Khi đổi người điều khiển, đổi trang phục/khóa mũ bảo hộ, hoặc thay đổi kích thước sinh vật: **cấm đổi tức thì qua một lần cắt cảnh hay để AI tự biến hình (morph)**.
  * Phải tách thành chuỗi nhìn thấy được: **Trạng thái A (đầu) $\rightarrow$ Thao tác trung gian B (có điểm bám/nút bấm/tay vịn) $\rightarrow$ Trạng thái C (đã khóa xong)**.

### 8. Khóa trạng thái Cửa/Khoang phương tiện & Đè trạng thái ảnh tham chiếu (`Ref State Override`)
* **Khóa cửa/khoang theo pha hoạt động:** Nếu bảng tham chiếu `2x2` của phương tiện có cả hình **cửa mở** (lúc đỗ/lên xuống) và **cửa đóng** (lúc bay/di chuyển nhanh), phải chỉ rõ dùng góc cửa đóng và khóa câu khẳng định cửa/cửa sườn/cầu lên xuống luôn đóng kín trong toàn bộ cảnh di chuyển; nếu cần thả vật phẩm, thiết lập một cửa xả nhỏ chuyên dụng riêng thay vì mở cửa hành khách hay cầu sau.
* **Quy tắc ghi đè trạng thái của ảnh tham chiếu (`Ref State Override`):**
  * Khi bắt buộc dùng một ảnh ref biến thể để giữ dấu vết hư hại (ví dụ phương tiện đã có vết xước từ cảnh trước), nhưng trên ảnh ref đó lại có số lượng vật phẩm hoặc chi tiết khác với thời điểm hiện tại của kịch bản, prompt **bắt buộc ghi tường minh**:
    * *Phần được giữ từ ref:* chỉ lấy hình dáng vỏ và vết xước bên phải.
    * *Phần bị ghi đè theo kịch bản:* số lượng vật phẩm trong khay/khoang ở cảnh này là $N$ (không lấy số lượng mặc định in trên ảnh ref).

### 9. Khóa giải phẫu đặc thù, Nhận biết trước phản ứng & Va chạm vật lý
* **Sinh vật không có miệng / phát âm qua thiết bị:** Khi thiết kế nhân vật không có miệng (giao tiếp qua loa ngoài hoặc tín hiệu), phải khẳng định đồng thời trong mô tả dương tính (*bề mặt mặt trơn liên tục, không có miệng, âm thanh phát từ loa trên đai/thiết bị*) lẫn `negative_prompt` (*mouth, lips, speaking face*) để AI không tự mọc miệng khi nhân vật nói.
* **Tránh nhầm lẫn giữa sinh vật và vật thể cùng màu ở ngoại cảnh:** Không đặt mô tả một nhân vật và một vật thả/đạo cụ có màu sắc, hình khối tương đồng trong cùng shot ngoại cảnh thiếu định vị không gian, tránh AI đưa nhầm nhân vật trôi ra ngoài phương tiện.
* **Chuỗi hành động có nhận biết (`Perception → Reaction → Consequence`):** Mọi cú né đòn hay xử lý tình huống phải cho thấy: *mối nguy xuất hiện từ đâu $\rightarrow$ tín hiệu nhìn/nghe được khiến nhân vật nhận biết $\rightarrow$ hành động phản ứng phù hợp năng lực đã thiết lập $\rightarrow$ hậu quả hoặc dấu vết vật lý để lại*.
* **Va chạm vật lý trước hiệu ứng sáng:** Khi hai vật thể va chạm nhau, phải thấy rõ **hai quỹ đạo tiến sát và thân vỏ tiếp xúc cơ khí trước**, sau đó mới phát sinh tia lửa/lệch hướng; cấm dùng một vùng chớp sáng trắng che kín điểm va chạm hoặc cho camera đi xuyên qua vỏ tàu/kính để nối từ ngoài vào trong.

---

## PHẦN IV. QUY HOẠCH DỰNG, ĐÓNG GÓI ĐA NỀN TẢNG & KIỂM CHÉO ĐA AGENT

### 10. Phân loại Cứu dựng vs Làm lại & Mapping `edit_plan.json` theo shot thực tế
* **Không làm lại mù quáng cả cụm video lỗi:** Sau khi rà bảng 0,5s, tách rõ hai nhóm:
  * **Nhóm hỏng cấu trúc/trục kể chuyện:** Làm lại hoàn toàn từ storyboard sheet.
  * **Nhóm còn chất liệu tốt nhưng chậm nhịp hoặc hỏng một đoạn ngắn:** Cứu bằng cách **cắt bớt đoạn lỗi, giữ đại cảnh/insert đạt chuẩn, hoặc đảo vị trí trong dựng** — không ép giữ đủ 15 giây nếu ý nghĩa đã trọn vẹn trong 3–10 giây.
* **Tùy biến `shot_groups` trong `edit_plan.json`:**
  * Clip 10s hay 15s không có mặc định cứng; chọn theo dung lượng hành động thật.
  * Nếu một tấm storyboard 5 khung có các khung chuyển đổi không gian hoặc góc máy không thể gom vào cùng 1 cú quay liên tục, **phải cập nhật lại nhóm khung của từng shot trong `edit_plan.json`** (ví dụ `[1,2] / [3,4] / [5]` hoặc `[1] / [2,3,4] / [5]`), không rập khuôn một công thức chia shot cho mọi cảnh.

### 11. Tách riêng 2 định dạng Prompt khi xuất bản (`Dual-Export Protocol`)
Khi quy trình sản xuất dùng song song:
* **(A) Nền tảng gọi tài sản bằng `@code_name`** (hỗ trợ gắn trực tiếp theo tên mã quy chuẩn từ Registry), và
* **(B) Công cụ sinh ảnh giới hạn số lượng ảnh đính kèm mỗi lượt** (ví dụ tối đa 5 ảnh/lượt):

Tuyệt đối **không dùng chung một file prompt cho cả hai mục đích**. Cần xuất 2 bản tách biệt rõ ràng:
1. **Bản chuẩn Registry (`Tag-based Export`):** Giữ header `NNNsb |`, dòng `References: @code_name ...` đúng 1:1 với Registry (mỗi `@tag` xuất hiện đúng 1 lần, phần thân dùng tên thường) để copy thẳng lên hệ thống dùng tag.
2. **Bản thực thi giới hạn ảnh đính kèm (`Attachment-Capped Prompt`):** Chỉ gắn tối đa số ảnh quan trọng nhất theo thứ tự `image1..imageN`, các tài sản/đạo cụ phụ chưa gắn được ảnh ref thì **mô tả chi tiết bằng chữ** ngay trong prompt, và lưu kèm file manifest `generation_state.json` ghi rõ bản ảnh nào được chọn (`_v1`, `_v2`), prompt thực thi và danh sách ảnh đã đính kèm.

### 12. Giao thức Phối hợp Đa Agent & Phản biện Độc lập (`Multi-Agent Co-op`)
* **Cầu nối làm việc chung qua file văn bản (`AGENT_COMMUNICATION.md`):**
  * Hai Agent cùng thao tác trên một thư mục dự án giao tiếp bằng nhật ký trạng thái: `[PENDING]` (việc mới) $\rightarrow$ `[IN_PROGRESS]` (đang xử lý) $\rightarrow$ `[DONE]` (hoàn thành kèm link kết quả) / `[FEEDBACK]` (phản biện, nêu điểm cần chốt).
  * Quy tắc **No Clobber**: Không ghi đè nội dung log của Agent kia; chỉ cập nhật trạng thái mục đang nhận và nối tiếp mục trả lời mới ở cuối file.
* **Tách vai Sản xuất vs Phản biện Độc lập:**
  * Sau khi Agent A soạn thảo xong prompt hoặc sinh xong ảnh storyboard sheet, chuyển cho Agent B **kiểm tra độc lập** (hoặc bắt buộc tự rà chéo vào file `review_discussion.md`) theo đúng checklist: *đếm từng đối tượng trong từng ô ảnh, kiểm hướng di chuyển, tay cầm, ghế trái/phải, trạng thái cửa/trang phục, tính hợp lý vật lý, và chạy gate tự động*.
  * Chỉ được phép viết Video JSON Pha II sau khi tấm Storyboard Sheet đã qua kiểm tra chéo và được người duyệt xác nhận.

### 13. Tổng vệ sinh thư mục định kỳ & Gate đồng bộ
* Sau các đợt sửa nhiều phiên bản, chạy một lượt dọn kho có lập biên bản đối chiếu (`cleanup.json`):
  * Trong thư mục chính (`storyboards/`, `prompts/`), mỗi cảnh chỉ giữ **đúng 1 bản hiện hành** được đặt tên chuẩn theo mã cảnh (`016.png`, `016_video.json`).
  * Đưa các phiên bản cũ còn giá trị đối chiếu vào thư mục lưu trữ (`versions/`, `archive/`), xóa file trùng lặp byte.
  * Kiểm tra bảo toàn hash SHA256 của kho video/ref gốc, cập nhật lại liên kết trên trang `overview.html`, và chạy đối chiếu đồng bộ nội dung giữa file Markdown với file JSON (`--mode sync`) trước khi bàn giao.
