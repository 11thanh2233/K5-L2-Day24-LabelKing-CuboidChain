# Phiên làm việc · Day 24 · Nhóm LabelKing

| Mục | Giá trị |
| --- | --- |
| Mã nhóm | LabelKing |
| Lớp | K5-L2 |
| Số thành viên | 5: Võ Duy Thành (2A202603211), Trần Quang Nam (2A202603118), Bùi Anh Dũng (2A202603033), Nguyễn Minh Hiếu (2A202603169), Lê Vĩnh Khải (2A202603322) |
| SEED gói frame | `DAY24-LABELKING-20261209` |
| SHA256 `local/frames.txt` (in bởi `session.py`) | `fd5d1abd8211194aeb27172838b5d47b68d729060aeaac7eafc8f2b85cf583f2` |
| Dữ liệu | Data-VF (5 sequence × 60 frame), 30 frame = 6 frame × 5 phần việc |
| CVAT | CVAT local 2.74.1, SDK `cvat-sdk==2.74.1` (cùng nhánh 2.74) |
| Pre-label | PointPillars Day 14, `best_config.json` chung (score_thr 0,5, nms 0,01, range 50 m, truck_l_min 5,6 m, bus_l_min 9,0 m) |

Gói frame không đi kèm danh sách cố định nên nhóm bốc 6 frame/sequence bằng SEED trên (bỏ các frame thưa điểm của Day 14), mỗi phần việc lấy một frame của mỗi sequence cộng một frame thứ sáu. Danh sách theo đúng thứ tự nằm trong cột `frames` của `schedule.csv`.

## Phần việc, task CVAT và lịch vòng 1

| Phần việc | Frame | Task CVAT | T | K1 | K2 | Hộp pre-label (r0) |
| --- | --- | ---: | --- | --- | --- | ---: |
| L1 | s01f02 s01f24 s02f37 s03f34 s04f07 s05f20 | 59 | Võ Duy Thành | Trần Quang Nam | Bùi Anh Dũng | 88 |
| L2 | s01f48 s02f09 s02f46 s03f22 s04f37 s05f29 | 60 | Trần Quang Nam | Bùi Anh Dũng | Nguyễn Minh Hiếu | 90 |
| L3 | s01f15 s02f23 s03f00 s03f43 s04f56 s05f35 | 61 | Bùi Anh Dũng | Nguyễn Minh Hiếu | Lê Vĩnh Khải | 66 |
| L4 | s01f42 s02f01 s03f52 s04f19 s04f28 s05f06 | 62 | Nguyễn Minh Hiếu | Lê Vĩnh Khải | Võ Duy Thành | 88 |
| L5 | s01f31 s02f55 s03f14 s04f46 s05f14 s05f45 | 63 | Lê Vĩnh Khải | Võ Duy Thành | Trần Quang Nam | 70 |

Tổng r0: 402 cuboid (Car 350, Cyclist 47, Pedestrian 5; model không ra Truck/Bus ở gói này).

## Vai phụ trách cả buổi

| Vai | Thành viên |
| --- | --- |
| Guideline owner | Võ Duy Thành |
| Script lead | Trần Quang Nam |
| Audit lead | Bùi Anh Dũng |
| QA lead | Nguyễn Minh Hiếu |
| Điều phối lịch, đồng hồ, kiểm tên snapshot | Lê Vĩnh Khải |

## Số hộp qua các lượt vòng 1

| Phần việc | r0 | r1 T | r1 K1 | r1 K2 (v0) |
| --- | ---: | ---: | ---: | ---: |
| L1 | 88 | 88 | 85 | 85 |
| L2 | 90 | 89 | 87 | 87 |
| L3 | 66 | 66 | 64 | 65 |
| L4 | 88 | 88 | 84 | 86 |
| L5 | 70 | 70 | 64 | 67 |
| Tổng | 402 | 401 | 384 | 390 |

Lượt T sửa 52 hộp (51 hộp hạ/nâng đáy trong 30 m, 1 hộp ma < 5 điểm). Lượt T không ghi nhật ký; nhật ký vòng 1 có 66 dòng lỗi do K1 (49 dòng) và K2 (17 dòng) ghi.

## Ca khó chờ phân xử (mục 9.1)

| Frame | Hộp | Lý do |
| --- | --- | --- |
| s05f35 | 7470, 7471 (Car, 28–30 m) | Ảnh cam05 tối, cụm điểm dẹt và lệch trục hộp 84–89°. Chưa đủ bằng chứng để xóa hay xoay. |

## Đổi yêu cầu lúc phút 145

Coach công bố **Đơn A**: phạm vi kiểm chỉ còn 30 m, sai số kích thước siết còn ±5% cho Car/Truck/Bus và ±10% cho Pedestrian/Cyclist. Nhóm gửi ĐX-01…ĐX-04 (`cr_form.csv`); ĐX-01, ĐX-02, ĐX-03 được duyệt, ĐX-04 chờ duyệt nên vòng 2 vẫn theo quy tắc v0 tương ứng. Guideline v1 và `checks.py` cập nhật theo ĐX đã duyệt.

Lịch vòng 2 (`schedule_r2.csv`) giữ tác giả và frame, đổi chỗ K1/K2:

| Phần việc | T | K1 vòng 2 | K2 vòng 2 |
| --- | --- | --- | --- |
| L1 | Võ Duy Thành | Bùi Anh Dũng | Trần Quang Nam |
| L2 | Trần Quang Nam | Nguyễn Minh Hiếu | Bùi Anh Dũng |
| L3 | Bùi Anh Dũng | Lê Vĩnh Khải | Nguyễn Minh Hiếu |
| L4 | Nguyễn Minh Hiếu | Võ Duy Thành | Lê Vĩnh Khải |
| L5 | Lê Vĩnh Khải | Trần Quang Nam | Võ Duy Thành |
