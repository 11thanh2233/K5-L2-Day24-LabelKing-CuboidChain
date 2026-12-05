# Day 24 · Dây chuyền cuboid

Mở [bài lab](docs/lab-day24.html) trong trình duyệt. Nhận địa chỉ CVAT, danh sách frame và dữ liệu VF từ coach. Dùng một bộ VF có đúng hệ trục của task. Mẫu phiếu gồm [phiếu quyết định](docs/qc5.html), [CSV mẫu cuboid](docs/qc5.csv) và [CSV quét frame](docs/qc5-frames.csv).

## Khởi động

Cần Python 3.10 trở lên. Các lệnh dưới đây chạy từ thư mục repo. Thay đường dẫn và ID bằng phần việc của nhóm.

```sh
python -m pip install -r requirements.txt
mkdir -p local
python scripts/session.py local/frames.txt TA TB TC TD > local/schedule.csv
python scripts/export_snapshot.py --host http://localhost:8080 --user TEN_DANG_NHAP --task ID_TASK --out local/r1_L1_K2.csv
python scripts/checks_starter.py local/r1_L1_K2.csv --data-vf /duong-dan/Data-VF > local/flags.csv
python scripts/audit_report.py local/audit_log_r1.csv --schedule local/schedule.csv > local/audit_report.json
```

Lệnh xuất hỏi mật khẩu tại terminal. Lưu snapshot sau từng lượt với tên riêng. Khi nhập tâm trong CVAT, giữ cuboid thẳng đứng và dùng Shape cho từng frame.

Ở T4, sao chép `checks_starter.py` thành `checks.py` và thêm ít nhất ba hàm `rule_*`. Ba luật mẫu kiểm đáy, kích thước và số điểm trong hộp. Mở lại hình để xác nhận mỗi cờ. Với `--audit`, dùng nhật ký đã đối chiếu ID với chính snapshot đang kiểm. Công cụ loại khỏi mẫu số các dòng chưa nối được với hộp đang có, ví dụ vật chưa được gán. Ghi cả số dòng loại khi báo recall/precision. Giá trị `null` nghĩa là mẫu số bằng 0.

Dùng các [mẫu nhật ký và đề xuất](templates/) rồi nộp theo §7–8 của lab. Giữ dữ liệu VF, ảnh, snapshots, nhật ký thật và kết quả trong thư mục `local/` hoặc kênh nộp riêng của lớp.
