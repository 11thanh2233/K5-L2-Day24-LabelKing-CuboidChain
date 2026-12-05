# Day 24 · Dây chuyền cuboid

**AI20K K5 · 240 phút · Nhóm 4–5 người**

Một cuboid đi qua tác giả, K1 rồi K2. Nhóm dùng camera và LiDAR để sửa nhãn, viết luật bắt lỗi, rồi quyết định có giao cả lô hay chưa bằng Phiếu QC 5.

**Bắt đầu:** [Mở hướng dẫn lab](docs/lab-day24.html) · [Hồ sơ làm bài](ngay-24/lab-24.md) · [Đồng hồ 240 phút](docs/lab/timer-lab-24.html)

## Trước buổi học

Clone repo Student được cấp. Nhận địa chỉ CVAT, phần việc và bộ dữ liệu VF đúng phiên bản từ coach. Từ thư mục repo, chạy:

```sh
python -m pip install -r requirements.txt
python check_setup.py
```

Khi có địa chỉ CVAT và đường dẫn dữ liệu, có thể kiểm thêm bằng `python check_setup.py --cvat-url http://localhost:8080 --data-vf /duong-dan/Data-VF`. Thay giá trị bằng địa chỉ và đường dẫn thực tế. Mốc dữ liệu của lab là 50 m và task có năm lớp VF.

## Lịch buổi và sản phẩm

| Giờ | Việc | Kết quả |
| --- | --- | --- |
| 14:00–14:45 | Chia vai, chốt guideline v0 và chuẩn bị pre-label | Lịch chuyền, task CVAT, snapshot r0 |
| 14:45–15:30 | Tác giả → K1 → K2, vòng 1 | Ba snapshot mỗi phần việc, nhật ký vòng 1 |
| 15:30–16:30 | Sprint script, tìm điểm yếu, duyệt thay đổi | `checks.py`, báo cáo script, guideline và lịch v1 |
| 16:30–17:10 | Vòng 2 với cổng QC | Ba snapshot mỗi phần việc, audit vòng 2, bản v1 |
| 17:10–17:35 | Phiếu QC 5, coach mở gold | Hai CSV QC, quyết định lô, báo cáo sau đối chiếu |
| 17:35–18:00 | Trình bày, tình huống khách trả lô, exit ticket | Bài trình bày 5 slide và phiếu cá nhân |

Xem [CHECKPOINTS](CHECKPOINTS.md) để biết khi nào qua chặng. Điền [TEAM](TEAM.md) bằng mã vai hoặc bí danh. Khi chuẩn bị nộp, xem [SUBMISSION](SUBMISSION.md), [RUBRIC](RUBRIC.md) và [RULES](RULES.md).

## Công cụ và biểu mẫu

- [Lệnh thực hành](ngay-24/lab-24.md) cho lịch chuyền, xuất snapshot, chạy luật và đọc audit.
- [Phiếu QC 5](docs/qc5.html), [CSV mẫu cuboid](docs/qc5.csv), [CSV quét frame](docs/qc5-frames.csv) và [mẫu audit/đề xuất](templates/).
- `python -m labkit --checkpoint qc` soát hồ sơ ở mốc nghiệm thu. Dùng `round-1` để kiểm vòng 1 hoặc `submit` để kiểm hồ sơ cuối buổi.

Kết quả làm bài nằm trong `ket-qua/` trên máy. Giữ dữ liệu VF, gold, ảnh, nhãn và kết quả chấm trong phạm vi lớp.
