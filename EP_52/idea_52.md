# EP_52 — Fin the Little Chef! Giant 20-Layer Pancake Tower (Idea Brief, Step 1)

## 1. Episode Brief
- Mã tập: `EP_52` · Chế độ: `flow_clips` (58 cảnh + 1 cảnh mở đầu Cold-Open 3–5s, 100% `[REAL]` continuous theo khuôn `EP_46–EP_50`) · Cast: `FULL_FAMILY` (AI-Video Safe Cast: tối đa 1–2 nhân vật người/cảnh)
- Nhân vật dẫn cùng Fin: **Emma** · Giá trị cốt lõi: **Làm bất ngờ tặng Mẹ & Chia sẻ** · Kiểu leo thang: **Thăng bằng (Balance)** · Running gag: *"Just one more!"*
- Ánh sáng khóa: trung tính `~5500K`, sạch trắng, 0% ám vàng. Khung ngang `16:9` toàn bộ ref.
- Concept: At the sunny garden bakery cafe, Fin puts on a puffy chef hat to prepare a surprise pancake brunch for Emma; saying *"Just one more!"*, Fin keeps adding pancakes until a giant 20-layer tower (`155 cm` tall) wobbles gently—the whole family teams up with serving trays so **zero pancakes or berries touch the ground**, turning the giant stack into five neat shared brunch plates for Emma.

## 2. Sư phạm A1–A2
| Mã | Cấu trúc | Ghi chú |
| :--- | :--- | :--- |
| GR-01 | Put one more on top. | imperative + quantifier |
| GR-02 | Be careful, it is tall! | warning + adjective |

| Mã | Từ | IPA | Loại | Nghĩa đơn giản |
| :--- | :--- | :--- | :--- | :--- |
| VC-01 | pancake | /ˈpæn.keɪk/ | noun | soft round flat cake |
| VC-02 | tall | /tɔːl/ | adjective | very high up |
| VC-03 | syrup | /ˈsɪr.əp/ | noun | sweet golden sauce |
| VC-04 | berry | /ˈber.i/ | noun | small sweet red fruit |
| VC-05 | share | /ʃer/ | verb | give some to everyone |

## 3. Chuỗi nhân–quả, nhịp Hook & ranh giới an toàn
- **Cold-Open (3–5s):** Cắt nhanh khung tháp pancake 20 tầng `155 cm` đang lắc lư hình chữ S, Fin mở to mắt kêu *"Whoa, so tall!"* rồi cắt về đầu truyện.
- **Khởi phát sớm (`002–003`, ~8–24s):** Fin muốn làm bữa sáng bất ngờ tặng Mẹ Emma (động cơ tích cực, không giấu lỗi); đứng vững hai chân trên ghế đẩu gỗ `25 cm` đặt sát bàn, Fin nói *"Just one more!"* và xếp thêm tầng bánh khiến tháp bắt đầu rung nhẹ.
- **Leo thang thăng bằng (`env_49` → `env_50`):** Siro làm các tầng trượt nhẹ sang trái/phải; Ben và Ruby giúp đẩy chiếc xe/khay bánh ra bàn ăn `env_50` trong khi cả nhà cùng giữ thăng bằng cực hồi hộp.
- **Near-miss trùng hợp (`~017`, không giấu lỗi):** Alex đi ngang mang khăn ăn tưởng tháp bánh là bánh trưng bày khổng lồ liền vỗ tay khen, ngay lúc đó 2 quả dâu trượt xuống và được Ruby hứng gọn ngay trên khay sạch.
- **0% lãng phí thực phẩm & An toàn:** Tuyệt đối **không có bánh hay dâu nào rơi xuống đất** — mọi tầng bánh nghiêng đều được cả nhà dùng khay xanh hứng trọn và chia đều lên 5 đĩa cho bữa tiệc brunch tặng Mẹ Emma; Fin luôn đứng vững, người lớn giữ phần đỉnh tháp; 0% bếp lửa, 0% chảo nóng, 0% dao nhọn.
- **Button Gag:** Cả nhà nâng đĩa thưởng thức ngon lành, một chấm kem tươi nhỏ xíu dính ngay đầu mũi Fin làm Emma bật cười lau giúp.

## 4. Asset Handoff [REUSED] vs [NEW]
| Code | Source |
| :--- | :--- |
| `char_fin` | [REUSED: EP_00] |
| `char_ben` | [REUSED: EP_00] |
| `char_emma` | [REUSED: EP_00] |
| `char_ruby` | [REUSED: EP_00] |
| `char_alex` | [REUSED: EP_00] |
| `env_49_garden_bakery_cafe` | [NEW: EP_52] |
| `env_50_berry_garden_terrace` | [NEW: EP_52] |
| `props_ep52_grid` | [NEW: EP_52] |
| `props_scale_ep52` | [NEW: EP_52] |
| `props_ep52_pancake_tower_hero` | [NEW: EP_52] |
| `char_fin_chef_ep52` | [NEW: EP_52] |

## 5. Dàn ý phân cảnh
Chưa lập ở vòng ref này; lập `kb_52.md` + outline `001..058` ở Bước 3 sau Checkpoint 1 (duyệt ref).

## 6. Gate 1 (phần ref)
- G1-01: 5 nhân vật kế thừa `EP_00`, chỉ tạo 1 state ref `char_fin_chef_ep52` ghi rõ `[NEW: EP_52]`.
- G1-02: 6 ref `[NEW: EP_52]` đúng khuôn 2 env `3x3` (`env_49_garden_bakery_cafe`, `env_50_berry_garden_terrace`), props `5x2`, `props_scale_ep52` review-only, hero prop `single`, state ref `4-view`.
- G1-03: Mỗi ảnh sinh độc lập từ ref gốc `EP_00` hoặc text-only; cấm dùng ảnh vừa hoàn thành làm ref cho ảnh sau.
