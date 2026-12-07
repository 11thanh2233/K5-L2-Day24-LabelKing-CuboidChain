# Nộp bài · Day 24

## Bài thực hành cá nhân

Dùng [bài bằng ảnh thật](docs/lab/nhap-mon-day-24.html) và [phiếu cá nhân](ngay-24/phieu-ca-nhan.md). Nộp một phiếu có nhận xét về hai ảnh, quyết định cho ba lô và một điều bạn sửa hoặc còn phân vân sau khi tự đối chiếu. Có thể lưu PDF từ trang bài tập hoặc ghi trên giấy theo hướng dẫn của lớp. Bài này dùng để tự luyện. Nếu dùng thay phần chấm bài nhóm, coach sẽ thông báo cách tính điểm trước buổi.

## Bài thực hành CVAT theo nhóm

### Tên fork và cách nộp

Khi nhận link bài, một thành viên fork repo Student, kiểm tra fork hiển thị **Public** và mời các bạn trong nhóm làm collaborator. Đặt tên `K5-<Level>-DAY24-TenNhom-CuboidChain`. Ví dụ `K5-L2-DAY24-Nhom03-CuboidChain`. Dùng mã Level của lớp và tên nhóm viết liền, không dấu.

Giữ hồ sơ trong `ket-qua/` của fork nhóm. Commit và push lên fork, rồi mỗi thành viên nộp URL trang chính của fork trên LMS. Dùng cửa sổ ẩn danh để kiểm tra có thể mở hồ sơ. Hạn theo thông báo của lớp trên LMS. Nếu chưa có mốc riêng, hạn mặc định là **23:59 giờ Việt Nam (UTC+7) trong ngày lab**. Coach chấm theo commit cuối trước hạn. Không commit dữ liệu trong file zip của coach (BIN/PCD, ảnh camera) và ảnh BEV trong `ket-qua/bev/`; `.gitignore` đã bỏ qua các loại tệp này.

Hồ sơ trên fork Public chỉ chứa số liệu nhãn (tọa độ, kích thước, mã lỗi) và văn bản. Trong `present.pdf` và `qc5.pdf`, dùng bảng, biểu đồ và sơ đồ; không chèn ảnh camera, ảnh chụp màn hình CVAT hay ảnh BEV. Cần minh họa một ca thì mở CVAT local khi trình bày. Gold của coach không bao giờ nằm trong fork; `gold_report.md` chỉ ghi số từ bảng coach chiếu.

| Mốc | Hồ sơ |
| --- | --- |
| Vòng 1 | `session.md`, `schedule.csv`, `guideline_v0.md`, `audit_log_r1.csv` và snapshot `r0_L<n>.csv`, `r1_L<n>_T.csv`, `r1_L<n>_K1.csv`, `r1_L<n>_K2.csv` |
| QC 5 | `schedule_r2.csv`, `guideline_v1.md`, `audit_log_r2.csv`, snapshot `r2_L<n>_T.csv`, `r2_L<n>_K1.csv`, `r2_L<n>_K2.csv`, `qc5.csv`, `qc5-frames.csv`, `decision.md` hoặc `qc5.pdf` |
| Cuối buổi | Hồ sơ từ hai mốc trên, `checks.py`, `script_report.md`, `member_report_v0.md`, `member_report_v1.md`, `cr_form.csv`, `gold_report.md` và `present.pdf` đủ 5 slide |

Nếu thiếu thời gian, Coach có thể yêu cầu trình bày 3 slide. Nhóm vẫn nộp đủ 5 slide trong `present.pdf`.

Đặt các snapshot dưới `ket-qua/snapshots/`. Bản nhãn v0 là tập `r1_L<n>_K2.csv` của mọi phần việc. Bản nhãn v1 là tập `r2_L<n>_K2.csv`. Khóa tên tệp và mốc commit của v1 trước QC5, rồi dùng cùng bộ CSV khi Coach so Gold. Chép [TEAM](TEAM.md) vào hồ sơ nhóm. Exit ticket nộp cá nhân.

```sh
python -m labkit --checkpoint round-1
python -m labkit --checkpoint qc
python -m labkit --checkpoint submit
```

Các lệnh soát hình thức. Đọc [CHECKPOINTS](CHECKPOINTS.md) và đối chiếu [rubric](RUBRIC.md) trước khi gửi.
