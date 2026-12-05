# Hồ sơ làm bài · Day 24

Đọc [lab chi tiết](../docs/lab-day24.html) để biết thao tác từng lượt. Dùng trang này như sổ tay lệnh và ghi kết quả trong thư mục riêng của nhóm.

## T1–T3 · Chia lượt và xuất snapshot

Coach cấp `frames.txt` với sáu frame cho mỗi phần việc. Thay bí danh, task ID và địa chỉ CVAT theo phân công.

```sh
mkdir -p ket-qua/snapshots
python scripts/session.py local/frames.txt TA TB TC TD > ket-qua/schedule.csv
python scripts/export_snapshot.py --host http://localhost:8080 --user TEN_DANG_NHAP --task ID_TASK --out ket-qua/snapshots/r1_L1_K2.csv
```

Ghi SHA256 danh sách frame hiện trên terminal vào `session.md`. Chạy lệnh xuất với tên riêng cho r0 rồi cho T, K1 và K2. Giữ ID ở mỗi snapshot để nối audit đúng phiên bản. Chép [mẫu audit vòng 1](../templates/audit_log_r1.csv) vào hồ sơ riêng.

## T4–T6 · Sprint và cổng QC

Chép [starter](../scripts/checks_starter.py) thành `ket-qua/checks.py`. Thêm ít nhất ba hàm `rule_*`. Ba luật mẫu kiểm đáy, kích thước và số điểm trong hộp. Mở lại hình để xác nhận mỗi cờ.

```sh
python ket-qua/checks.py ket-qua/snapshots/r1_L1_K2.csv --data-vf /duong-dan/Data-VF > ket-qua/flags.csv
python scripts/audit_report.py ket-qua/audit_log_r1.csv --schedule ket-qua/schedule.csv > ket-qua/audit_report.json
```

Với `--audit`, cung cấp nhật ký đã đối chiếu ID với chính snapshot đang kiểm. Báo số dòng chưa nối được, chẳng hạn vật thiếu hộp. `null` biểu thị mẫu số bằng 0. Dùng [form đề xuất](../templates/cr_form.csv) và [mẫu audit v2](../templates/audit_log_r2.csv) cho vòng 2.

## T7–T9 · Nghiệm thu và bàn giao

Khóa v1. Điền [mẫu cuboid](../docs/qc5.csv) và [mẫu quét frame](../docs/qc5-frames.csv). Tính quyết định với [Phiếu QC 5](../docs/qc5.html) rồi lưu memo `decision.md` hoặc `qc5.pdf`. Chỉ ghi số coach công bố vào `gold_report.md`. Dùng [checklist nộp](../SUBMISSION.md) để soát hồ sơ.
