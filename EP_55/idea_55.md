# EP_55 — Fin and the Giant Yellow Digger! Ball Pit Rescue (Idea Brief, Step 1)

## 1. Episode Brief
- Mã tập: `EP_55` · Chế độ: `flow_clips` (58 cảnh + 1 cảnh mở đầu Cold-Open 3–5s, 100% `[REAL]` continuous theo khuôn `EP_46–EP_50`) · Cast: `FULL_FAMILY` (AI-Video Safe Cast: tối đa 1–2 nhân vật người/cảnh)
- Nhân vật dẫn cùng Fin: **Cả nhà (Full Family)** · Giá trị cốt lõi: **Phân loại & Hợp tác** · Kiểu leo thang: **Tích tụ (Accumulation)** · Running gag: *"Just one more!"*
- Ánh sáng khóa: trung tính `~5500K`, sạch trắng, 0% ám vàng. Khung ngang `16:9` toàn bộ ref.
- Concept: In an indoor playroom ball pit arena, Fin puts on a yellow toy hard hat and sits safely inside a slow-rolling giant soft-foam yellow toy digger (`160 cm` tall) while nobody is inside the ball pit to help find Ruby's lost blue plush puppy; saying *"Just one more!"*, each giant scoop piles a colorful rainbow mound of light plastic balls across the soft-block zone until the whole family turns cleanup into a cheerful color-sorting game, finds the plush puppy, and builds a cozy foam-block fort.

## 2. Sư phạm A1–A2
| Mã | Cấu trúc | Ghi chú |
| :--- | :--- | :--- |
| GR-01 | Scoop up the balls! | phrasal verb imperative |
| GR-02 | Drop them in the box! | object pronoun + preposition |

| Mã | Từ | IPA | Loại | Nghĩa đơn giản |
| :--- | :--- | :--- | :--- | :--- |
| VC-01 | digger | /ˈdɪɡ.ər/ | noun | yellow scooping truck |
| VC-02 | scoop | /skuːp/ | verb | lift up with a bucket |
| VC-03 | ball | /bɔːl/ | noun | round bouncy toy |
| VC-04 | build | /bɪld/ | verb | put blocks together |
| VC-05 | drop | /drɒp/ | verb | let something fall down |

## 3. Chuỗi nhân–quả, nhịp Hook & ranh giới an toàn
- **Cold-Open (3–5s):** Cắt nhanh khung gầu máy xúc vàng `160 cm` nâng ngọn núi bóng cầu vồng với đôi tai cún bông xanh ló ra trên đỉnh, Fin reo *"I found it!"* rồi cắt về đầu truyện.
- **Khởi phát sớm (`002–003`, ~8–24s):** Cún bông xanh của Ruby rơi lẫn trong bể bóng lục giác (bể bóng hoàn toàn trống người); Fin ngồi vững trong khoang máy xúc xốp vàng chạy chậm, nói *"Just one more!"* rồi múc một gầu bóng đầy hất nhẹ thành đợt sóng bóng nhựa cầu vồng tràn sang thảm xốp.
- **Leo thang tích tụ (`env_55` → `env_56`):** Mỗi lần Fin múc tìm cún bông, bóng nhựa nhẹ lại dồn cao dần thành núi bóng cầu vồng bên khu xếp khối `env_56`, lẫn cả giày thể thao và hộp phân loại.
- **Near-miss an toàn (`~016`):** Bố Ben bước qua vòm cửa cầm thùng dọn bóng, 3 quả bóng nhựa nhẹ lăn chạm mũi giày làm Ben hơi lảo đảo một nhịp hài hước rồi **đứng vững ngay (không té ngã)** và bật cười đề xuất trò đua phân loại bóng theo màu.
- **An toàn trẻ nhỏ:** Fin luôn ngồi gọn trong khoang máy xúc xốp mềm chạy chậm; **không bao giờ có người ở trong bể bóng hay vùng gầu xúc đang hoạt động**; 0% máy móc thật, 0% đất đá nặng, 0% góc nhọn.
- **Button Gag:** Cả nhà phân loại xong bóng theo màu và dựng xong cầu khối xốp, chiếc mũ bảo hộ vàng của Fin hơi nghiêng nhẹ với 1 quả bóng vàng giữ thăng bằng trên chóp.

## 4. Asset Handoff [REUSED] vs [NEW]
| Code | Source |
| :--- | :--- |
| `char_fin` | [REUSED: EP_00] |
| `char_ben` | [REUSED: EP_00] |
| `char_emma` | [REUSED: EP_00] |
| `char_ruby` | [REUSED: EP_00] |
| `char_alex` | [REUSED: EP_00] |
| `env_55_indoor_ball_pit_arena` | [NEW: EP_55] |
| `env_56_soft_block_construction_zone` | [NEW: EP_55] |
| `props_ep55_grid` | [NEW: EP_55] |
| `props_scale_ep55` | [NEW: EP_55] |
| `props_ep55_giant_digger_hero` | [NEW: EP_55] |
| `char_fin_builder_ep55` | [NEW: EP_55] |

## 5. Dàn ý phân cảnh
Chưa lập ở vòng ref này; lập `kb_55.md` + outline `001..058` ở Bước 3 sau Checkpoint 1 (duyệt ref).

## 6. Gate 1 (phần ref)
- G1-01: 5 nhân vật kế thừa `EP_00`, chỉ tạo 1 state ref `char_fin_builder_ep55` ghi rõ `[NEW: EP_55]`.
- G1-02: 6 ref `[NEW: EP_55]` đúng khuôn 2 env `3x3` (`env_55_indoor_ball_pit_arena`, `env_56_soft_block_construction_zone`), props `5x2`, `props_scale_ep55` review-only, hero prop `single`, state ref `4-view`.
- G1-03: Mỗi ảnh sinh độc lập từ ref gốc `EP_00` hoặc text-only; cấm dùng ảnh vừa hoàn thành làm ref cho ảnh sau.
