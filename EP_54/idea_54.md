# EP_54 — Fin and Dad's Giant Toy Grabber Crane! (Idea Brief, Step 1)

## 1. Episode Brief
- Mã tập: `EP_54` · Chế độ: `flow_clips` (58 cảnh + 1 cảnh mở đầu Cold-Open 3–5s, 100% `[REAL]` continuous theo khuôn `EP_46–EP_50`) · Cast: `FULL_FAMILY` (AI-Video Safe Cast: tối đa 1–2 nhân vật người/cảnh)
- Nhân vật dẫn cùng Fin: **Alex** · Giá trị cốt lõi: **Kiên nhẫn & Làm theo chỉ dẫn** · Kiểu leo thang: **Thử–sai chính xác (Trial & Error)** · Running gag: *"Just one more!"*
- Ánh sáng khóa: trung tính `~5500K`, sạch trắng, 0% ám vàng. Khung ngang `16:9` toàn bộ ref.
- Concept: In the bright family toy workshop corner, Ruby's giant plush panda (`75 cm`) and Dad's beige cap accidentally roll behind the tall toy cubby wall; Alex and Fin use **Dad's homemade wooden & pastel toy grabber crane (`190 cm` tall)**—a pure skill-and-directions pulley toy with **zero coins and zero random-prize arcade mechanics**—and through funny trial-and-error (*"Left! Right! Push!"*) they rescue every dropped item together.

## 2. Sư phạm A1–A2
| Mã | Cấu trúc | Ghi chú |
| :--- | :--- | :--- |
| GR-01 | Move it to the left! | spatial direction imperative |
| GR-02 | Push the red button! | simple action command |

| Mã | Từ | IPA | Loại | Nghĩa đơn giản |
| :--- | :--- | :--- | :--- | :--- |
| VC-01 | crane | /kreɪn/ | noun | tall lifting arm toy |
| VC-02 | button | /ˈbʌt.ən/ | noun | round thing you push |
| VC-03 | left | /left/ | adverb | opposite of right |
| VC-04 | right | /raɪt/ | adverb | opposite of left |
| VC-05 | lift | /lɪft/ | verb | pick something up |

## 3. Chuỗi nhân–quả, nhịp Hook & ranh giới an toàn
- **Cold-Open (3–5s):** Cắt nhanh khung cánh tay cần cẩu gỗ pastel `190 cm` đang nhẹ nhàng nâng gấu trúc bông `75 cm` đội chiếc mũ be của Bố lơ lửng qua vách tủ đồ chơi, Fin và Alex reo *"We got it!"* rồi cắt về đầu truyện.
- **Khởi phát sớm (`002–003`, ~8–24s):** Gấu trúc bông của Ruby lăn lọt vào khe kệ đồ chơi cao cùng chiếc mũ be của Bố; Alex kéo chiếc **cần cẩu đồ chơi thủ công do Bố đóng (`190 cm`)** lại để gắp hộ, Fin hào hứng nói *"Just one more!"* rồi bấm nút đỏ quá sớm làm kẹp cao su mềm nhấc nhầm 1 chuỗi ngôi sao bông trước!
- **Leo thang thử–sai (`env_53` → `env_54`):** Mỗi lần Fin nhầm trái–phải, cần cẩu lại nhấc lên 1 món đồ thất lạc hài hước khác (gối sao vàng, nơ hồng của Ruby, mũ của Bố) rồi đặt gọn sang giỏ ở phòng chơi `env_54` — biến cuộc giải cứu thành màn "tìm lại đồ thất lạc" cực vui.
- **Near-miss trung thực (`~017`, không giấu bố mẹ):** Mẹ Emma đi ngang qua vòm cửa hỏi *"Have you seen Dad's cap?"*, Fin lập tức chỉ lên kẹp cao su đang giữ chiếc mũ cười tươi *"Look Mom, the crane found it!"* — Emma bật cười khen cả hai anh em kiên nhẫn.
- **Khóa chính sách 100% phi cờ bạc (Zero Gambling / Zero Arcade Mechanics):** Không có đồng xu/token, không có máy gắp thú thương mại, không có cơ chế giải thưởng ngẫu nhiên — hoàn toàn là **đồ chơi ròng rọc/cần cẩu tự chế kỹ năng phương hướng** (trái/phải/nâng/hạ) góc bo tròn an toàn.
- **Button Gag:** Cả nhà nhấc được gấu trúc bông an toàn, Fin đội mũ của Bố lên đầu gấu trúc rồi cả nhà cùng ôm chúc mừng.

## 4. Asset Handoff [REUSED] vs [NEW]
| Code | Source |
| :--- | :--- |
| `char_fin` | [REUSED: EP_00] |
| `char_ben` | [REUSED: EP_00] |
| `char_emma` | [REUSED: EP_00] |
| `char_ruby` | [REUSED: EP_00] |
| `char_alex` | [REUSED: EP_00] |
| `env_53_pastel_toy_workshop_corner` | [NEW: EP_54] |
| `env_54_prize_counter_play_lounge` | [NEW: EP_54] |
| `props_ep54_grid` | [NEW: EP_54] |
| `props_scale_ep54` | [NEW: EP_54] |
| `props_ep54_giant_toy_crane_hero` | [NEW: EP_54] |
| `char_plush_panda_ep54` | [NEW: EP_54] |

## 5. Dàn ý phân cảnh
Chưa lập ở vòng ref này; lập `kb_54.md` + outline `001..058` ở Bước 3 sau Checkpoint 1 (duyệt ref).

## 6. Gate 1 (phần ref)
- G1-01: 5 nhân vật kế thừa `EP_00`, chỉ tạo 1 plush character ref `char_plush_panda_ep54` ghi rõ `[NEW: EP_54]`.
- G1-02: 6 ref `[NEW: EP_54]` đúng khuôn 2 env `3x3` (`env_53_pastel_toy_workshop_corner`, `env_54_prize_counter_play_lounge`), props `5x2`, `props_scale_ep54` review-only, hero prop `single`, plush ref `4-view`.
- G1-03: Mỗi ảnh sinh độc lập từ ref gốc `EP_00` hoặc text-only; cấm dùng ảnh vừa hoàn thành làm ref cho ảnh sau.
