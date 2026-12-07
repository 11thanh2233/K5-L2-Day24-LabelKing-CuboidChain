# Chặng và điểm tự kiểm · Day 24

Làm một mình hoặc chưa quen CVAT? Bắt đầu bằng [bài tập ảnh thật](docs/lab/nhap-mon-day-24.html) và [phiếu cá nhân](ngay-24/phieu-ca-nhan.md). Bảng dưới theo lịch thực hành CVAT của nhóm.

| Khi nào | Bằng chứng cần có | Tự kiểm |
| --- | --- | --- |
| 14:10 · Nhận phần việc | Mã nhóm, SEED, dấu vết danh sách frame và vai T/K1/K2 | Mở đúng task, xem [TEAM](TEAM.md) và dấu vết trong `session.md` |
| 14:45 · Hoàn tất T2 | Guideline v0, task có pre-label và snapshot `r0_L<n>.csv` | Mở lại CVAT và đối chiếu frame, số hộp |
| 15:30 · Vòng 1 | Ba snapshot T/K1/K2 mỗi phần việc và audit vòng 1 | `python -m labkit --checkpoint round-1` |
| 16:30 · Đổi yêu cầu | ≥ 6 luật, recall/precision, báo cáo điểm yếu, đề xuất và guideline v1 | Lưu căn cứ chọn luật và changelog |
| 17:10 · Vòng 2 | Lịch vòng 2, audit cổng QC và ba snapshot mỗi phần việc | Đối chiếu số cờ còn lại với ghi chú xử lý |
| 17:20 · QC 5 | Mẫu cuboid, nhật ký quét frame và quyết định có căn cứ | `python -m labkit --checkpoint qc`; đối chiếu quyết định bằng [Phiếu QC 5](docs/qc5.html) |
| 18:00 · Bàn giao | Báo cáo sau mở gold, PDF trình bày, hồ sơ đủ và exit ticket cá nhân | `python -m labkit` và [hướng dẫn nộp](SUBMISSION.md) |

`labkit` kiểm cấu trúc hồ sơ, cột CSV, frame theo phần việc và việc đổi K1/K2 ở vòng 2. Coach xác nhận độ đúng, độ phủ mẫu và căn cứ nghiệm thu.
