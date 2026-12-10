# Quyết định nghiệm thu QC 5 · Nhóm LabelKing

**Quyết định: REWORK**

Người ký: Nguyễn Minh Hiếu (QA lead). Ngày 10/12/2026.

## Lô đã khóa

| Mục | Giá trị |
| --- | --- |
| Lô | LabelKing-Day24, 5 phần việc L1–L5, 30 frame, task CVAT 59–63 |
| Bộ snapshot v1 | `r2_L1_K2.csv` … `r2_L5_K2.csv`: 391 cuboid, 259 cuboid trong 30 m |
| SHA256 nối 5 tệp v1 theo thứ tự L1→L5 | `f9972428125089a134fb80bb3d7a1507841452dbc5e6d50da365fadf76694425` |
| Guideline | `guideline_v1.md` (SHA256 `f15b459e…6fb339`), phạm vi 30 m theo Đơn A |
| Lịch | `schedule_r2.csv` |
| Đã đối chiếu phiên bản và phạm vi | Có: mọi dòng trong `qc5.csv` khớp ID và frame của bộ v1, tâm ≤ 30 m |

## Mẫu cuboid (`qc5.csv`)

Seed bốc mẫu: `QC5-LABELKING-20261209`. Mỗi phần việc lấy 13 hộp trong 30 m: trước hết 2 hộp ở mỗi frame khó có mặt trong phần việc, rồi mọi Truck/Bus, phần còn lại bốc ngẫu nhiên. Frame khó (nhóm tự chỉ định vì không có frame bẫy của Coach): s05f29, s05f14, s05f35, s03f43 (dải bụi cây, ảnh tối).

| Chỉ tiêu | Giá trị | Yêu cầu |
| --- | ---: | --- |
| Cuboid duy nhất đã kiểm | 65 | ≥ 60 ✔ |
| Ít nhất mỗi phần việc | 13 | ≥ 10 ✔ |
| Ở frame khó | 12 | ≥ 6 ✔ |
| Truck hoặc Bus | 4 | ≥ 1 ✔ |
| Dải 30–50 m | không áp dụng | Đơn A thu phạm vi về 30 m |
| Lỗi nặng | 0 | |
| Lỗi chính | 8 (6 E6, 2 E7) | ≤ 3/60 để Release |
| Lỗi nhẹ | 0 | |
| Chờ phân xử | 1 (Q56, hộp 7618 sau bụi cây) | |

Tỷ lệ lỗi chính = 8/65 = 12,3%, khoảng tin cậy Wilson 95% ≈ 6,4%–22,5%. Cả cận dưới cũng trên ngưỡng 5%.

Lỗi chính trong mẫu: 6 hộp ma E6 (7306, 7477, 7472, 7445, 7503, 7583: rào chắn, bụi cây, cột, dãy xe đạp dựng) và 2 hộp lệch tâm E7 (7301 xe tải, 7648 xe đạp). Cả 6 hộp ma là hộp pre-label còn sót qua 2 vòng: 3 hộp Cyclist (R_FLAT không xét Cyclist) và 3 hộp Car mà R_FLAT không gắn cờ vì cây, cột trong hộp cao hơn 1 m.

## Quét frame (`qc5-frames.csv`)

Danh sách chốt trước khi quét: 1 frame mỗi phần việc, ưu tiên frame đông người hoặc thưa hộp: s01f24 (L1), s05f29 (L2), s05f35 (L3), s01f42 (L4), s05f45 (L5).

| Chỉ tiêu | Giá trị |
| --- | ---: |
| Frame trong danh sách / đã quét | 5 / 5 |
| Frame có E5 đã xác minh | 2/5 (s01f24, s05f45) |
| E5 nặng (≤ 30 m) đã xác minh | 3: 2 người đi bộ 13–16 m ở s01f24, 1 xe tải ben 22 m ở s05f45 |
| E5 chính (30–50 m) | ngoài phạm vi v1, chỉ ghi chú: 2 xe tải/buýt xanh lá 34–35 m ở s05f45 |
| Phát hiện chờ phân xử | 1 (QF-07: xe con xanh dương ở s05f45 dính cụm điểm bồn cây) |
| Phát hiện E6 thêm | 3 (QF-03, QF-04, QF-05) |

## Áp luật quyết định theo thứ tự

1. Lỗi nặng trong mẫu: 0. **E5 nặng đã xác minh ở lượt quét: 3 → Rework.** Dừng ở bước này.
2. (Đối chiếu thêm) Lỗi chính 8/65 = 12,3% > 5% → cũng dẫn tới Rework ở bước 4.
3. (Đối chiếu thêm) Còn 1 cuboid và 1 phát hiện chờ phân xử → sau Rework phải giải quyết trước khi kiểm lại.

## Việc phải làm trước khi kiểm lại

| Việc | Phần việc | Đo bằng |
| --- | --- | --- |
| Thêm 3 E5 nặng đã xác minh; quét lại mọi frame có người ở vạch qua đường | L1, L5 | 0 E5 nặng ở lượt quét mới, ≥ 2 frame/phần việc |
| Xóa hộp Cyclist/Car trên cột, rào, bụi cây: mở camera cho mọi Cyclist pre-label trong 30 m | Cả 5 | 0 E6 trong mẫu mới |
| Dời tâm 7301 và 7648 theo cụm điểm ở view Top | L1, L2 | BEV-IoU với cụm điểm, kiểm lại ở QC |
| Phân xử 7618 và QF-07 trên CVAT với Coach | L5 | 0 ca chờ phân xử |
| Bổ sung luật E6 cho Cyclist (cụm điểm không có phần người cao 1,2–1,9 m) | script | Precision E6 vòng sau |

Sau khi sửa, lấy mẫu mới ≥ 60 hộp với seed mới và quét ≥ 2 frame mỗi phần việc.
