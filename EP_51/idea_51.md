# EP_51 — Fin the Little Firefighter! Giant Foam Fire Truck Rescue (Idea Brief, Step 1)

## 1. Episode Brief
- Mã tập: `EP_51` · Chế độ: `flow_clips` (58 cảnh + 1 cảnh mở đầu Cold-Open 3–5s, 100% `[REAL]` continuous theo khuôn `EP_46–EP_50`) · Cast: `FULL_FAMILY` (AI-Video Safe Cast: tối đa 1–2 nhân vật người/cảnh)
- Nhân vật dẫn cùng Fin: **Ruby** (mèo bông của Ruby) · Giá trị cốt lõi: **Giúp đỡ & Lòng tốt** · Kiểu leo thang: **Lan tỏa (Spread)** · Running gag: *"Just one more!"*
- Ánh sáng khóa: trung tính `~5500K`, sạch trắng, 0% ám vàng. Khung ngang `16:9` toàn bộ ref.
- Concept: In the backyard play yard, Fin dresses up as a little firefighter beside a giant soft-foam toy fire truck (`165 cm` tall) to help Ruby fetch her plush kitten from a low wooden play perch; Fin gives the bubble soap bottle *"Just one more!"* gentle squeeze and the loose cap pops off by accident, turning the yard into a bouncy bubble-foam parade—Ben arrives smiling and turns the extra foam into a fun family truck-wash and plush-kitten rescue.

## 2. Sư phạm A1–A2
| Mã | Cấu trúc | Ghi chú |
| :--- | :--- | :--- |
| GR-01 | Turn on the water! | imperative phrasal verb |
| GR-02 | Let's help the cat! | Let's + base verb |

| Mã | Từ | IPA | Loại | Nghĩa đơn giản |
| :--- | :--- | :--- | :--- | :--- |
| VC-01 | truck | /trʌk/ | noun | big red rescue vehicle |
| VC-02 | ladder | /ˈlæd.ər/ | noun | steps to climb up |
| VC-03 | hose | /hoʊz/ | noun | long soft water tube |
| VC-04 | foam | /foʊm/ | noun | soft white soap bubbles |
| VC-05 | help | /help/ | verb | make it easy for someone |

## 3. Chuỗi nhân–quả, nhịp Hook & ranh giới an toàn
- **Cold-Open (3–5s):** Cắt nhanh khung đỉnh điểm đám mây bọt khổng lồ bao quanh xe cứu hỏa đỏ `165 cm`, Fin tròn mắt thốt *"Uh-oh!"* rồi cắt về đầu truyện.
- **Khởi phát sớm (`002–003`, ~8–24s):** Fin muốn rửa xe cho sạch trước khi giúp Ruby lấy mèo bông, nói *"Just one more!"* và bóp nhẹ chai xà phòng — nắp chai bị lỏng nên tuột ra vô ý (không cố tình đổ cả chai gây lãng phí) → bọt xà phòng phồng thành đám mây trắng bồng bềnh.
- **Leo thang lan tỏa (`env_47` → `env_48`):** Bọt tràn qua nắp bình phủ lên xe → bánh xe kéo vệt bọt sang khu chướng ngại vật `env_48`, đẩy các chóp nón xanh và vịt cao su trượt vui nhộn.
- **Near-miss trung thực (`~016`, không giấu bố mẹ):** Bố Ben tình cờ bước ra sân cầm khăn tắm, đúng lúc 1 chùm bọt bay lên đậu ngay trên tóc Ben; Fin trung thực chỉ vào bình bọt nói *"Oops, too much foam!"* — Ben bật cười ấm áp và rủ cả nhà tận dụng chính số bọt đó để **rửa sạch xe cứu hỏa** (không lãng phí).
- **An toàn trẻ nhỏ:** Fin luôn đứng vững dưới đất; **người lớn (Ben)** mới là người nhấc mèo bông từ khung gỗ `110 cm` xuống trao cho Ruby; 0% lửa thật, 0% khói, 0% nước nóng.
- **Button Gag:** Cả nhà rửa xe sạch bóng, một quả bong bóng nhỏ cuối cùng đậu nhẹ lên chóp mũ cứu hỏa vàng của Fin.

## 4. Asset Handoff [REUSED] vs [NEW]
| Code | Source |
| :--- | :--- |
| `char_fin` | [REUSED: EP_00] |
| `char_ben` | [REUSED: EP_00] |
| `char_emma` | [REUSED: EP_00] |
| `char_ruby` | [REUSED: EP_00] |
| `char_alex` | [REUSED: EP_00] |
| `env_47_sunny_firehouse_play_yard` | [NEW: EP_51] |
| `env_48_backyard_foam_obstacle_lane` | [NEW: EP_51] |
| `props_ep51_grid` | [NEW: EP_51] |
| `props_scale_ep51` | [NEW: EP_51] |
| `props_ep51_giant_fire_truck_hero` | [NEW: EP_51] |
| `char_fin_firefighter_ep51` | [NEW: EP_51] |

## 5. Dàn ý phân cảnh
Chưa lập ở vòng ref này; lập `kb_51.md` + outline `001..058` ở Bước 3 sau Checkpoint 1 (duyệt ref).

## 6. Gate 1 (phần ref)
- G1-01: 5 nhân vật kế thừa `EP_00`, chỉ tạo 1 state ref `char_fin_firefighter_ep51` ghi rõ `[NEW: EP_51]`.
- G1-02: 6 ref `[NEW: EP_51]` đúng khuôn 2 env `3x3` (`env_47_sunny_firehouse_play_yard`, `env_48_backyard_foam_obstacle_lane`), props `5x2`, `props_scale_ep51` review-only, hero prop `single`, state ref `4-view`.
- G1-03: Mỗi ảnh sinh độc lập từ ref gốc `EP_00` hoặc text-only; cấm dùng ảnh vừa hoàn thành làm ref cho ảnh sau.
