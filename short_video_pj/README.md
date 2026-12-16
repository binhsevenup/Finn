# `short_video_pj` — Sub-Project Sản Xuất Video Dọc `9:16` (YouTube Shorts / TikTok / Reels)

Sub-project chuyên nghiên cứu, thử nghiệm Style và sản xuất hàng loạt video dọc học tiếng Anh (`9:16`, `15–60s`) trực thuộc workspace `E:\Finn`.

---

## 1. Cấu Trúc Thư Mục Chuẩn

```text
E:\Finn\short_video_pj\
├── README.md                          # Mục lục dự án & bảng tổng hợp QC Style Lab
├── docs\                              # Tài liệu quy chuẩn dùng chung
│   ├── SHORTS_STYLE_BIBLE.md          # 5 Style tỷ view gom nhóm từ 5 kênh mẫu quốc tế
│   └── POST_PRODUCTION_PLAYBOOK.md    # Tư duy hậu kỳ, Safe Zone 9:16, khử ồn đồng bộ, nhịp dựng
├── shared_assets\                     # Kho tài nguyên tái sử dụng cho mọi tập Shorts
│   ├── audio\                         # SFX sạch (Quack, Moo, Pop, Ding, Tick, Whoosh) & BGM
│   ├── graphics\                      # Asset 3D clay tách nền PNG RGBA
│   └── refs\                          # Ảnh tham chiếu nhân vật dùng chung (char_finn.png)
├── style_lab\                         # Phòng test nhanh 5 Style bằng video AI 15s (Omni Flash 1.2)
│   ├── prompts\                       # JSON Studio Director v5.15 & bản hướng dẫn
│   ├── renders_360p\                  # 5 clip test 15s (S01..S05) đã chuẩn hóa tên
│   └── qc\                            # Bảng đối chiếu hình ảnh qc_5styles_sheet.jpg
├── episodes\                          # Kho tập sản xuất chính thức (tạo EP_S01/, EP_S02/... khi chốt Style)
└── archive\
    └── he00_demo_closed\              # Toàn bộ hồ sơ & phiên bản v1–v4 của demo HE-00 đã đóng
```

---

## 2. Kết Quả QC 5 Style Test `15s` (`Omni Flash 1.2 · Draft 360p`)

Đã kiểm duyệt trực tiếp cả **hình ảnh** ([qc_5styles_sheet.jpg](file:///E:/Finn/short_video_pj/style_lab/qc/qc_5styles_sheet.jpg)) và **âm thanh/phát âm** trên cả 5 clip trong [style_lab/renders_360p/](file:///E:/Finn/short_video_pj/style_lab/renders_360p/):

| Mã | Tên Style | File Render `360p` | Điểm QC | Đánh giá chi tiết (Hình + Tiếng) |
| :-: | :--- | :--- | :-: | :--- |
| **S01** | `COLOR-SWAP DRILL` | [S01_color_swap_drill_360p.mp4](file:///E:/Finn/short_video_pj/style_lab/renders_360p/S01_color_swap_drill_360p.mp4) | **9.5 / 10** | **Xuất sắc nhất!** 100% chữ đúng chính tả (`BIG`, `SMALL`, `HAPPY`, `HOT`, `COLD`, `FAST`, `SLOW`), đổi màu nền + đổi màu yếm khớp nhịp hoàn hảo, phát âm tiếng Anh rõ & nhạc marimba cực cuốn. Đủ chuẩn bấm **Render 720p → 1080p** dùng ngay. |
| **S02** | `GAME-UI TRANSFORMATION` | [S02_game_ui_transformation_360p.mp4](file:///E:/Finn/short_video_pj/style_lab/renders_360p/S02_game_ui_transformation_360p.mp4) | **9.3 / 10** | **Cực ấn tượng!** Cậu bé 3D run lạnh + bàn tay trắng click `HAT / SCARF / COAT / GLOVES` + dấu `✓` xanh + chuyển cảnh nắng ấm ở 12s chuẩn 100%, không lỗi chính tả, tiếng click/ding rất đã. *(Chỉ lặp nhẹ chữ "gloves" 2 lần ở audio, cắt 0.5s hậu kỳ là sạch).* |
| **S04** | `STORY-STAGE SING-ALONG` | [S04_story_stage_sing_along_360p.mp4](file:///E:/Finn/short_video_pj/style_lab/renders_360p/S04_story_stage_sing_along_360p.mp4) | **9.2 / 10** | **Cực cuốn!** Hát đồng dao *Old MacDonald* thật bằng ukulele + vịt vàng + khủng long 3D thò ra sau chuồng + chữ karaoke vàng đúng chính tả (`FARM`, `DINOSAUR?!`, `ROAR, ROAR!`). *(Hơi hụt 0.3s chữ "Old MacDonald" ở đầu `00:00`, dễ xử lý khi render bản chính).* |
| **S05** | `TWIN-CLONE SKIT` | [S05_twin_clone_skit_360p.mp4](file:///E:/Finn/short_video_pj/style_lab/renders_360p/S05_twin_clone_skit_360p.mp4) | **8.8 / 10** | **Rất hài & tự nhiên!** 2 bản sao giống hệt nhau (yếm hồng vs xanh), bong bóng thoại đúng màu, cú **ngắt nhạc nền về im lặng trước chữ `"No!"`** ăn khớp 100%. *(Dính nhẹ 1 nhịp chữ mờ khi chuyển bong bóng số 2, dễ đè bong bóng sạch ở hậu kỳ).* |
| **S03** | `BEAT-CARD & MUSIC MODULE` | [S03_beat_card_rhythm_360p.mp4](file:///E:/Finn/short_video_pj/style_lab/renders_360p/S03_beat_card_rhythm_360p.mp4) | **7.8 / 10** | Diễn xuất gõ phách & tiếng marimba tốt, nhưng 4 ô thẻ trên cùng hơi nhỏ và lệch nhịp nhẹ ở 3 giây cuối. Nếu chọn Style này nên **render giáo viên trên nền trơn + ghép thanh 4 ô thẻ bằng code/hậu kỳ** để nét và đúng phách 100%. |

---

## 3. Quy Trình Triển Khai Tập Chính Thức (`episodes/EP_SXX/`)
Khi chốt Style mục tiêu (khuyến nghị mở đầu bằng **S01 `COLOR-SWAP DRILL`** hoặc **S02 `GAME-UI TRANSFORMATION`**):
1. Tạo thư mục `episodes/EP_S01/` theo đúng quy ước ASCII (`prompts/`, `renders/`, `audio/`, `master/`).
2. Tham chiếu quy chuẩn trong [docs/SHORTS_STYLE_BIBLE.md](file:///E:/Finn/short_video_pj/docs/SHORTS_STYLE_BIBLE.md) và [docs/POST_PRODUCTION_PLAYBOOK.md](file:///E:/Finn/short_video_pj/docs/POST_PRODUCTION_PLAYBOOK.md).
3. Chạy Nháp `360p` duyệt hình + tiếng → chỉ nâng lên `720p → 1080p` những clip đã đạt chuẩn QC.
