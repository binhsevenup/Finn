# EP_53 — Fin the Baby Doctor! Giant Bandage Checkup for Dad (Idea Brief, Step 1)

## 1. Episode Brief
- Mã tập: `EP_53` · Chế độ: `flow_clips` (58 cảnh + 1 cảnh mở đầu Cold-Open 3–5s, 100% `[REAL]` continuous theo khuôn `EP_46–EP_50`) · Cast: `FULL_FAMILY` (AI-Video Safe Cast: tối đa 1–2 nhân vật người/cảnh)
- Nhân vật dẫn cùng Fin: **Ben** · Giá trị cốt lõi: **Quan tâm & Chăm sóc nhẹ nhàng** · Kiểu leo thang: **Hiểu lầm hài (Misunderstanding)** · Running gag: *"Just one more!"*
- Ánh sáng khóa: trung tính `~5500K`, sạch trắng, 0% ám vàng. Khung ngang `16:9` toàn bộ ref.
- Concept: Fin opens a cozy playroom clinic with his giant plush teddy patient (`160 cm` tall); when Dad Ben lets out one tiny ticklish sneeze, playful Ben happily joins Fin's pretend checkup as Doctor Fin says *"Just one more!"* and sticks colorful pastel star bandages on Ben's arms and knees (never near the face/nose) and wraps loose play gauze around Ben's wrist and the teddy's paw—turning one funny misunderstanding into a warm family lesson about gentle care.

## 2. Sư phạm A1–A2
| Mã | Cấu trúc | Ghi chú |
| :--- | :--- | :--- |
| GR-01 | Where does it hurt? | Wh-question health care |
| GR-02 | You will feel better soon! | simple future reassurance |

| Mã | Từ | IPA | Loại | Nghĩa đơn giản |
| :--- | :--- | :--- | :--- | :--- |
| VC-01 | doctor | /ˈdɒk.tər/ | noun | person who helps you |
| VC-02 | bandage | /ˈbæn.dɪdʒ/ | noun | soft strip for bumps |
| VC-03 | check | /tʃek/ | verb | look carefully at something |
| VC-04 | better | /ˈbet.ər/ | adjective | feeling good again |
| VC-05 | rest | /rest/ | verb | sit quietly and relax |

## 3. Chuỗi nhân–quả, nhịp Hook & ranh giới an toàn
- **Cold-Open (3–5s):** Cắt nhanh khung Bố Ben cười rạng rỡ với cánh tay dán đầy băng ngôi sao pastel đủ màu ngồi cạnh gấu bông `160 cm`, Bác sĩ Fin chống nạnh nói *"All better!"* rồi cắt về đầu truyện.
- **Khởi phát sớm (`002–003`, ~8–24s):** Bố Ben hắt xì nhẹ 1 tiếng do bụi bông gấu ngoài hành lang `env_52` → Bác sĩ Fin lập tức đón Bố vào phòng khám `env_51` và dán miếng băng dán ngôi sao pastel đầu tiên lên **cánh tay** Bố; Bố Ben vui vẻ nhập vai bệnh nhân tự nguyện.
- **Leo thang hiểu lầm hài (`env_52` → `env_51`):** Fin đo nhiệt kế mặt cười, gật gù *"Just one more!"* rồi dán thêm băng ngôi sao pastel lên **cánh tay, đầu gối và má** của Bố, sau đó quấn nhẹ 1 vòng gạc bông lỏng quanh **cổ tay Bố và bàn chân gấu bông** để "bắt tay nghỉ ngơi cùng nhau".
- **Near-miss vui nhộn (`~016`):** Chị Ruby mở cửa phòng chờ mang thỏ bông tới khám, thấy Bố ngồi cười tít mắt với tay áo đầy sao pastel liền xếp hàng xin Bác sĩ Fin khám cho thỏ bông.
- **Khóa an toàn tuyệt đối (Zero Suffocation / Zero Imitation Risk):** **CẤM TUYỆT ĐỐI** dán băng lên mũi, miệng, mắt hoặc kính; **CẤM TUYỆT ĐỐI** quấn gạc quanh cổ, mặt hoặc trói kín thân người. Băng dán chỉ đặt ở **tay, đầu gối, má**; gạc chỉ quấn lỏng ở **cổ tay/bàn chân**; Ben hoàn toàn tự nguyện, vui vẻ cười suốt tập; 0% kim tiêm, 0% kéo nhọn, 0% thuốc thật.
- **Button Gag:** Emma mang trà mật ong chanh ấm vào, cả nhà gỡ nhẹ băng dán cất gọn và tặng Bác sĩ Fin 1 ngôi sao vàng lên túi áo blouse trắng.

## 4. Asset Handoff [REUSED] vs [NEW]
| Code | Source |
| :--- | :--- |
| `char_fin` | [REUSED: EP_00] |
| `char_ben` | [REUSED: EP_00] |
| `char_emma` | [REUSED: EP_00] |
| `char_ruby` | [REUSED: EP_00] |
| `char_alex` | [REUSED: EP_00] |
| `env_51_cozy_playroom_clinic` | [NEW: EP_53] |
| `env_52_sunny_hallway_waiting_room` | [NEW: EP_53] |
| `props_ep53_grid` | [NEW: EP_53] |
| `props_scale_ep53` | [NEW: EP_53] |
| `props_ep53_giant_teddy_patient_hero` | [NEW: EP_53] |
| `char_fin_doctor_ep53` | [NEW: EP_53] |

## 5. Dàn ý phân cảnh
Chưa lập ở vòng ref này; lập `kb_53.md` + outline `001..058` ở Bước 3 sau Checkpoint 1 (duyệt ref).

## 6. Gate 1 (phần ref)
- G1-01: 5 nhân vật kế thừa `EP_00`, chỉ tạo 1 state ref `char_fin_doctor_ep53` ghi rõ `[NEW: EP_53]`.
- G1-02: 6 ref `[NEW: EP_53]` đúng khuôn 2 env `3x3` (`env_51_cozy_playroom_clinic`, `env_52_sunny_hallway_waiting_room`), props `5x2`, `props_scale_ep53` review-only, hero prop `single`, state ref `4-view`.
- G1-03: Mỗi ảnh sinh độc lập từ ref gốc `EP_00` hoặc text-only; cấm dùng ảnh vừa hoàn thành làm ref cho ảnh sau.
