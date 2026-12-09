# Đối chiếu Gold · Nhóm LabelKing

Bộ nhãn được so: v1 = `r2_L1_K2.csv` … `r2_L5_K2.csv` (SHA256 nối theo thứ tự `f9972428…76694425`), cùng bộ đã khóa cho QC5. Gold do Coach giữ, không có trong fork.

> **Trạng thái: chờ bảng Coach công bố.** Các ô `…` dưới đây chỉ điền bằng số Coach chiếu ở T8. Nhóm không tự tính hay ước lượng số Gold.

## Số Coach công bố

| Lớp | Số hộp Gold | TP | FP | FN | F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Car | … | … | … | … | … |
| Truck | … | … | … | … | … |
| Bus | … | … | … | … | … |
| Cyclist | … | … | … | … | … |
| Pedestrian | … | … | … | … | … |
| F1 trọng số theo số hộp Gold | | | | | … |

| Hình học | Giá trị |
| --- | ---: |
| Ca ngược đầu (lệch > 90°) | … |
| Sai số đáy trung bình (m) | … |
| Sai số kích thước trung bình (%) | … |
| Cặp E7 (BEV-IoU 0,50–0,70) | … |

| Chuyển tiếp theo Gold | T → K1 | K1 → K2 |
| --- | ---: | ---: |
| Bắt thật (sai → đúng) | … | … |
| Gây thêm (đúng → sai) | … | … |
| Bỏ lọt (sai → sai) | … | … |

## Dự đoán của nhóm trước khi mở Gold (để so sau)

Ghi trước để không sửa kết luận theo Gold:

- Pedestrian/Cyclist sẽ có FN cao: QC5 vẫn xác minh 2 người đi bộ thiếu hộp ở s01f24; pre-label chỉ có 52 hộp người/xe hai bánh trên 402 hộp.
- Cyclist sẽ có FP cao: 3/6 hộp ma trong mẫu QC5 là Cyclist pre-label trên cột, rào, dãy xe đạp.
- Ca ngược đầu: nhóm chưa phát hiện ca nào trong 137 hộp Car ≤ 20 m đã xem trên camera, nhưng hướng của 21 hộp Cyclist/Pedestrian thêm ở vòng 2 lấy theo trục cụm điểm, chưa kiểm đầu/đuôi.
- Sai đáy: mọi hộp đã hạ theo mặt đất cục bộ (phân vị 5%); nếu Gold lệch đều một phía thì cách đo mặt đất là nguyên nhân chung.

## Ba nhận xét có số

Điền sau khi Coach chiếu bảng:

1. Lỗi còn sót sau v1: …
2. Một thao tác kiểm gây thêm lỗi và cách phòng: đã thấy trước Gold 5 ca người kiểm gây lỗi (7283, 7638, 7641, 7301, 7648; xem `member_report_v1.md`). Gold cho biết thêm: …
3. Pre-label sai mà cả nhóm không sửa: …
