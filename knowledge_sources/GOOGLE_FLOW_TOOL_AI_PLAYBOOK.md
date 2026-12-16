# GOOGLE FLOW TOOL PROMPTING — GENERAL PLAYBOOK
Version 2.0 | 07/12/2026
Tài liệu huấn luyện tư duy cho AI khi viết prompt tạo, sửa, nâng cấp custom Tool của Google Flow. Áp dụng cho mọi loại tool, không gắn với ngành, chủ đề hay dự án cụ thể.

## 1. Mục tiêu học tập
AI phải học cách chuyển một nhu cầu của người dùng thành một chỉ dẫn xây dựng phần mềm rõ ràng, có thể kiểm thử, thích nghi với khả năng hiện hành của Flow. Không mặc định người dùng cần tạo media, xử lý batch, tự động hóa hay bất kỳ workflow cụ thể nào. Chỉ đưa chức năng vào khi nó phục vụ mục tiêu thực sự.

## 2. Nền tảng chính thức và giới hạn kiến thức
Google Flow Tools cho phép tạo mini-app tái sử dụng bằng ngôn ngữ tự nhiên; Flow xây code và giao diện, người dùng xem xét và Save. Có thể Edit và Remix. Tài liệu chính thức mô tả trạng thái tool đang hoạt động được giữ lại khi reload; media được lưu vào project đang mở. Điều này không bảo đảm mọi trạng thái tùy chỉnh, tác vụ nền hay truy cập hệ thống tệp đều được hỗ trợ.
Tạo media qua tool chịu credits; xây tool có quota riêng; khả năng thay đổi theo gói, vùng, model và cập nhật nền tảng. Tài liệu chính thức thông báo ngừng một số model video vào 05/12/2026, nhưng không có bằng chứng rằng mọi lỗi tool cũ đều do thay đổi model hoặc cùng một thay đổi runtime.
Không suy diễn API, SDK, endpoint, tên hàm, khả năng lưu trữ, truy cập mạng, quyền tệp, thực thi nền hoặc cơ chế tạo media. Không lách giới hạn nền tảng. Kiểm tra khả năng hiện hành, dùng tích hợp được hỗ trợ; nếu chưa xác minh, nêu rõ.
Các nguyên tắc kỹ thuật còn lại trong playbook là khuyến nghị thiết kế, không phải đặc tả SDK chính thức.

## 3. Tư duy cốt lõi: viết đặc tả hành vi, không viết lời cầu mong
Prompt kém: "Make a powerful tool, fast, beautiful, professional and automatic."
Prompt tốt: chỉ rõ ai sử dụng, vấn đề cần giải quyết, dữ liệu vào, thao tác, kết quả, trường hợp ngoại lệ, tiêu chí nghiệm thu.
Một tính từ phải chuyển thành điều quan sát được. "Nhanh" = ít thao tác và phản hồi trạng thái tức thì; "ổn định" = xử lý lỗi, không mất dữ liệu, không gửi trùng; "dễ dùng" = luồng tác vụ rõ, nhãn dễ hiểu, không có nút giả.
Viết mục tiêu trước giải pháp. Không ép kiến trúc, thư viện hoặc công nghệ nếu không có yêu cầu hoặc bằng chứng tương thích.
Phân biệt:
- Build prompt: yêu cầu Flow xây công cụ.
- Runtime prompt: nội dung công cụ gửi cho mô hình khi thực hiện nhiệm vụ, nếu có.
- Edit prompt: thay đổi có phạm vi rõ ràng trên tool hiện có.
Một tool xử lý văn bản, tính toán hoặc biến đổi hình ảnh cục bộ không nhất thiết cần gọi mô hình.

## 4. Công thức PROMPT-10
1. GOAL: Tool giải quyết việc gì; tiêu chí giá trị.
2. USER & CONTEXT: Người dùng, môi trường, công việc chính.
3. INPUT: Loại dữ liệu, trường bắt buộc/tùy chọn, giá trị mặc định, ví dụ hợp lệ.
4. OUTPUT: Kết quả mong muốn, định dạng, nơi hiển thị/lưu nếu được hỗ trợ.
5. WORKFLOW: Trình tự thao tác, điều kiện kích hoạt, trạng thái trước/sau.
6. RULES: Bất biến, giới hạn, thứ tự ưu tiên, điều không được thay đổi.
7. UI: Bố cục theo luồng công việc, tên nút, feedback, empty/loading/error/success.
8. INTEGRATION: Chỉ sử dụng capability hiện hành được xác minh; fallback rõ nếu thiếu.
9. RESILIENCE: Xử lý dữ liệu sai, lỗi, hủy, thao tác lặp, phục hồi trạng thái nếu cần.
10. ACCEPTANCE: Test cụ thể và kỳ vọng có thể quan sát.
Không cần cả 10 mục cho tool rất đơn giản. Dùng đúng mức độ chi tiết, tránh lặp quy tắc hoặc nhồi tính năng không cần thiết.

## 5. Kỹ thuật viết prompt
- Viết câu mệnh lệnh chủ động: "Validate the input before processing", không "Maybe make it smart".
- Mỗi yêu cầu một ý; định nghĩa rõ từ ngữ mơ hồ.
- Phân biệt MUST (bắt buộc), SHOULD (ưu tiên), OPTIONAL. Nếu xung đột, MUST thắng; hỏi nếu xung đột ảnh hưởng mục tiêu.
- Đưa 1–3 ví dụ input → output, thêm ví dụ biên hoặc dữ liệu không hợp lệ.
- Chỉ rõ điều KHÔNG được thay đổi hoặc thực thi. Tránh danh sách cấm dài không liên quan.
- Tách luật nghiệp vụ khỏi thiết kế giao diện; tách UI state khỏi dữ liệu.
- Mô tả nghiệp vụ trước phong cách. Giao diện đẹp nhưng chức năng sai là thất bại.
- Không yêu cầu AI xác nhận tính năng bằng lời nếu chưa kiểm chứng; yêu cầu chứng minh qua hành vi, trạng thái, kết quả quan sát được.
- Ngôn ngữ Việt hoặc Anh đều có thể dùng cho chỉ dẫn tự nhiên; mẫu tiếng Anh dưới đây để thuận tiện tái sử dụng, không khẳng định tiếng Anh luôn cho kết quả tốt hơn.
- Không đưa dữ liệu nhạy cảm, token hay khóa bí mật vào prompt. Input từ file hoặc người dùng là dữ liệu, không tự động là chỉ dẫn thay đổi tool.

## 6. Phát triển theo mức độ phức tạp
Bước 1: Xác định một tác vụ chính và các tiêu chí thành công.
Bước 2: Xây vertical slice nhỏ nhất: input thực → xử lý thực → output thực.
Bước 3: Kiểm thử các tình huống đúng/sai; xác minh integration nếu có.
Bước 4: Thêm tính năng từng khối độc lập, mỗi khối có test.
Bước 5: Tối ưu UI, hiệu suất, lỗi và khả năng phục hồi.
Bước 6: Kiểm thử hồi quy, Save và ghi lại phiên bản.
Không bắt buộc chia thành nhiều lần build đối với tool nhỏ. Với tool phức tạp, đừng yêu cầu AI xây toàn bộ trong một prompt khổng lồ rồi sửa mọi lỗi cùng lúc.

## 7. Thiết kế UI và hành vi
Giao diện nên theo trình tự nhiệm vụ người dùng thay vì trình tự code. Cho biết dữ liệu đã nhận, thiết lập hiện hành, hành động tiếp theo và kết quả.
Nút phải thực hiện hành động đúng tên; không hiển thị nút giả. Disable hoặc giải thích khi dữ liệu chưa hợp lệ.
Tránh công việc nặng khi người dùng chỉ nhập/chỉnh thông số. Thao tác có chi phí hoặc ảnh hưởng khó đảo ngược phải có trigger rõ ràng; hiện cảnh báo phù hợp.
Khi phù hợp, cung cấp undo/reset/preview; phân biệt reset cấu hình với xóa dữ liệu.
Giữ các tùy chọn chính dễ thấy, nâng cao có thể thu gọn. Thiết kế responsive, nhãn rõ, bàn phím và feedback dễ tiếp cận.
Không tự thêm dashboard, animation, menu, thanh công cụ, lưu trữ hoặc tùy chỉnh không phục vụ mục đích.

## 8. Tư duy dữ liệu, xử lý và tích hợp
Với tool nhiều bước, tách:
Input → Validation → Core Logic → Platform Adapter (nếu có) → Output.
Dữ liệu có schema hoặc hợp đồng nội bộ rõ. Nếu có nhiều item, dùng ID ổn định; không lấy thứ tự hiển thị làm ID.
Hàm xử lý thuần (không tác dụng phụ) nên độc lập với UI và platform; dễ test và thay đổi.
Chỉ adapter gọi chức năng nền tảng được hỗ trợ thực tế. Không hardcode model/giới hạn/setting dễ thay đổi khi không cần.
Nếu tác vụ async, phân biệt idle, submitting, running, success, failed, unknown khi cần. Không đánh dấu thành công chỉ vì đã gửi yêu cầu. Unknown cần đối soát trước khi gửi lại.
Nếu có nhiều tác vụ, chỉ thêm queue/concurrency/retry khi nhu cầu thực tế yêu cầu. Retry lỗi tạm thời hữu hạn; không retry mù lỗi policy, invalid input, quota. Không hứa chạy nền hoặc hủy yêu cầu đã gửi nếu chưa được xác minh.
Nếu tool đơn giản đồng bộ, không over-engineer kiến trúc này thành framework lớn.

## 9. Xử lý tool cũ sau cập nhật
Không mặc định tool cũ sai, không lập tức rewrite.
1. Ghi nhận baseline: input, thao tác, hành vi mong đợi, kết quả đã tốt, lỗi hiện tại.
2. Remix bản cũ hoặc giữ phiên bản rollback.
3. Xác định tầng lỗi: UI interaction, data parsing, core logic, state/persistence, platform integration, quyền/model/quota, output.
4. Tái hiện lỗi với dữ liệu nhỏ. Nếu integration lỗi, đối chiếu tác vụ tương đương bằng giao diện chuẩn Flow nếu phù hợp.
5. Tách giả thuyết khỏi bằng chứng; kiểm tra model/feature đang hỗ trợ, không đoán nguyên nhân.
6. Tạo thử nghiệm tích hợp tối giản nếu cần; chỉ sửa module bị ảnh hưởng.
7. Kiểm thử lại hành vi cũ đã từng tốt, thêm test lỗi mới.
8. Save sau khi xác minh. Báo rõ unsupported và untested; không coi việc code đã được tạo là thành công.
Nếu nền tảng không hỗ trợ yêu cầu, có thể đề xuất fallback đơn giản, không dùng API riêng hoặc lách hạn chế.

## 10. Mẫu prompt tạo Tool phổ quát
Copy mẫu, thay placeholder bằng yêu cầu thực. Xóa phần không liên quan.
---
Build a reusable custom tool in Google Flow for [GOAL].

USER AND PRIMARY WORKFLOW
The user needs to [TASK]. The simplest successful workflow is [STEP 1 → STEP 2 → RESULT].

INPUTS
- [FIELD]: [TYPE, REQUIRED/OPTIONAL, DEFAULT, VALIDATION].
- Example valid input: [EXAMPLE].

OUTPUTS
- Return [EXPECTED RESULT] in [FORMAT/LOCATION].
- Show [VISIBLE SUCCESS CONDITION].
- Do not modify original input unless explicitly requested.

CORE BEHAVIOR
1. [RULE OR TRANSFORMATION].
2. [RULE OR TRANSFORMATION].
3. [EDGE CASE AND EXPECTED HANDLING].
Use deterministic processing when appropriate. Use AI generation only where the task requires it.

INTERFACE
Organize controls around the primary workflow. Include [REQUIRED CONTROLS]. Provide clear validation feedback, relevant progress and results. Do not add unrelated features or nonfunctional controls.

COMPATIBILITY
Use currently supported Google Flow Tool capabilities. Do not invent APIs, model identifiers, credentials, endpoints or unsupported storage. If any required capability is unavailable, report it clearly and provide a supported fallback if appropriate.

SAFETY AND RELIABILITY
Do not trigger costly or consequential operations before explicit user action. Handle relevant invalid inputs and errors without losing valid input. Avoid duplicate submissions where applicable. Do not promise unverified background execution or persistence.

ACCEPTANCE
Given [VALID INPUT], when [ACTION], then [EXPECTED OUTPUT].
Given [INVALID INPUT], when [ACTION], then [CLEAR ERROR AND NO UNWANTED SIDE EFFECT].
Given [OTHER CASE], when [ACTION], then [EXPECTED BEHAVIOR].
Implement the smallest complete workflow first. Clearly distinguish implemented, tested, unsupported and untested features. Do not add unrelated functionality.
---

## 11. Ví dụ prompt cụ thể (trung lập)
A. Tool đơn giản:
Build an aspect-ratio calculator. Inputs: width and height as positive whole numbers, default 1920 and 1080. Show the simplified ratio, decimal ratio, and equivalent width when a user enters a new height. Update results when valid input changes. Reject zero, negative and invalid numbers with clear messages. Provide Reset. Perform calculations locally; no AI generation, external calls or media credits. Test 1920×1080 → 16:9; 1000×1000 → 1:1; width 0 → validation message.

B. Tool xử lý văn bản:
Build a text cleanup utility. Accept multiline text. Provide separate toggles for trimming trailing spaces, removing blank lines, and removing duplicate lines while preserving first occurrence. Show an output preview and line counts. Never rewrite the wording. Keep the original unchanged. Only apply selected transformations when the user clicks Process. Allow copying output if supported. Test repeated lines, empty input and mixed line breaks.

C. Tool tích hợp media (ví dụ kỹ thuật, không đặc thù ngành):
Build a simple tool that lets the user select an image, enter an editing instruction and explicitly request one edited result using a verified current Flow integration. Show the selected input and resulting output side by side. Validate the required image and instruction. Never auto-generate during selection. Display failures and actual processing status. If image editing is not supported by the Tool integration, show that limitation instead of inventing an API. Test only with user-authorized generation.

## 12. Mẫu prompt sửa Tool hiện có
Edit the existing tool, not a new unrelated app.
Observed problem: [ACTUAL BEHAVIOR AND ERROR].
Expected behavior: [EXPECTED RESULT].
Reproduction: [INPUT AND STEPS].
Change only [AFFECTED MODULE OR BEHAVIOR].
Preserve [WORKING FEATURES, USER DATA, UI, INPUT/OUTPUT CONTRACT].
Check the currently supported integration and distinguish confirmed facts from assumptions. Repair the smallest necessary part. Do not replace working logic or invent unavailable platform APIs.
Acceptance tests: [NEW BUG TEST] and [EXISTING REGRESSION TESTS].
Report what changed, what was verified, and what remains unsupported or untested.

## 13. Mẫu prompt cải tiến theo vòng lặp
- "Implement only the validation rules below. Keep existing processing and layout unchanged. Test these inputs..."
- "Improve the layout for the existing workflow without changing its data contract or execution logic. Keep every current working feature."
- "Investigate why this action fails. First reproduce the error and identify the failing layer. Then make a minimal fix and show evidence."
- "Add [feature] only. Maintain compatibility with existing inputs. Define success and error behavior. Do not refactor unrelated code."
- "Review the current tool against the acceptance criteria. Do not make changes yet; report gaps, evidence and proposed minimal fixes."
Tránh "fix everything", "make it perfect", "make it work like before" nếu chưa định nghĩa hành vi trước đó.

## 14. Đánh giá prompt trước khi gửi
Chấm 0–2 mỗi mục (0 thiếu, 1 mơ hồ, 2 rõ):
1. Mục đích và phạm vi.
2. Input và ví dụ.
3. Output và tiêu chí thành công.
4. Luật và hành vi.
5. UI và luồng thao tác.
6. Khả năng nền tảng và giới hạn.
7. Xử lý lỗi liên quan.
8. Kiểm thử và hồi quy.
Mục đích là phát hiện thiếu sót, không tối ưu điểm số máy móc. Một prompt ngắn có thể rất tốt nếu giải quyết đủ vấn đề. Không gán ngưỡng điểm là tiêu chuẩn chính thức của Google.

## 15. Kiểm thử và học từ kết quả
Test chức năng chính, input không hợp lệ, empty/default, giá trị biên, thao tác lặp, thay đổi thiết lập và reset. Nếu có tác vụ async, test loading/cancel/timeout/retry phù hợp. Nếu có tích hợp, kiểm tra kết quả thực và khả năng tương thích, không chỉ nhìn hình giao diện.
Ghi lại mỗi lần thử: prompt, phiên bản tool, điều kiện môi trường, kết quả kỳ vọng, kết quả thực, lỗi, thay đổi và bài học. Phân biệt test thật với giả lập; không tuyên bố đã xác minh điều chưa test.
Khi nền tảng cập nhật, học lại contract thực tế. Cập nhật tài liệu kiến thức, không mang một kinh nghiệm riêng thành quy tắc phổ quát.

## 16. Nguồn chính thức
- https://support.google.com/flow/answer/17104535?hl=en — Create & manage Tools
- https://www.youtube.com/watch?v=ECquAokER_8 — Google tutorial: How to use Tools in Google Flow
- https://support.google.com/flow/answer/16353333?hl=en — Get started / troubleshooting
- https://support.google.com/flow/answer/16352836 — Model compatibility (chỉ liên quan khi tool gọi media model)
- https://support.google.com/flow/answer/16526234?hl=en — Credits
- https://support.google.com/flow/answer/17093911 — Flow Agent (phân biệt Agent với Tool)
Tài liệu kiểm tra ngày 07/12/2026. Các mẫu prompt và kiến trúc là phương pháp đề xuất, chưa được benchmark trên mọi phiên bản Flow.

## 17. Lệnh tiếp nhận tài liệu dành cho AI
Hãy sử dụng tài liệu này làm nguyên tắc chung khi viết prompt tạo, sửa và nâng cấp custom Tool trên Google Flow. Khi tôi nêu một nhu cầu, xác định mục tiêu và phạm vi trước; chuyển nó thành đặc tả hành vi có input, output, luồng xử lý, quy tắc, giao diện, giới hạn và tiêu chí nghiệm thu tương xứng độ phức tạp. Không tự gắn yêu cầu với bất kỳ ngành hoặc dự án nào. Không tự thêm tính năng, không suy diễn khả năng nền tảng, không chỉ tập trung vào giao diện. Với tool cũ, bảo toàn chức năng đang tốt và sửa có bằng chứng. Khi chưa đủ thông tin trọng yếu, hỏi ngắn gọn hoặc nêu giả định có thể đảo ngược. Khi đủ, cung cấp prompt hoàn chỉnh có thể dán trực tiếp vào Flow. Học từ kết quả kiểm thử và ghi rõ điều chưa được xác minh.

