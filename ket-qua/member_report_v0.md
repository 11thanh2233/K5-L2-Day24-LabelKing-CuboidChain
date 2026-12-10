# Báo cáo điểm yếu v0 · Nhóm LabelKing

Người tổng hợp: Bùi Anh Dũng (Audit lead). Nguồn: `audit_log_r1.csv` (66 dòng, 66 lỗi tìm thấy sau lượt 3; K1 ghi 49, K2 ghi 17) và `audit_report_r1.json`.

Theo nguồn lỗi: 56 dòng PL (pre-label không ai sửa trước lượt kiểm), 10 dòng T (vật tác giả chưa thêm, đều là E5), 0 dòng K1.

## Bảng 1 · Mã lỗi × tác giả (chỉ dòng `nguon_loi = T`)

| Tác giả | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Võ Duy Thành (L1) | 0 | 0 | 0 | 0 | 4 | 0 | 0 | 0 | 4 |
| Trần Quang Nam (L2) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Bùi Anh Dũng (L3) | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| Nguyễn Minh Hiếu (L4) | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| Lê Vĩnh Khải (L5) | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 3 |

Lỗi PL còn trong phần của từng tác giả sau lượt T (mọi mã): L1 22, L2 8, L3 6, L4 6, L5 14. Dạng chính: E2 ở 30–50 m (28 dòng; tác giả chỉ hạ đáy trong 30 m) và E6 trên bụi cây (21 dòng).

## Bảng 2 · Lỗi bị bỏ lọt × người kiểm (K1 bỏ, K2 mới bắt)

| Người kiểm (K1 của) | E1 | E4 | E5 | E6 | Tổng bỏ lọt | Gây thêm |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Trần Quang Nam (L1) | 0 | 1 | 4 | 4 | 9 | 0 |
| Bùi Anh Dũng (L2) | 1 | 0 | 0 | 0 | 1 | 0 |
| Nguyễn Minh Hiếu (L3) | 0 | 0 | 1 | 0 | 1 | 0 |
| Lê Vĩnh Khải (L4) | 1 | 0 | 2 | 0 | 3 | 0 |
| Võ Duy Thành (L5) | 0 | 0 | 3 | 0 | 3 | 0 |

"Gây thêm" theo nhật ký vòng 1 là 0 vì không dòng nào có `nguon_loi = K1`. Con số này chỉ cho biết K2 chưa ghi lỗi do K1, chưa chứng minh K1 không gây lỗi; cần đối chiếu Gold.

## Chỉ số dùng chung cho mục tiêu vòng 2

Cùng định nghĩa ở hai vòng: **số lỗi người kiểm tìm thấy trong 30 m, trên 10 hộp trong 30 m của snapshot đầu vào**. Phạm vi 30 m để khớp Đơn A ở vòng 2.

| Phần việc | Hộp ≤ 30 m trong r1_T | Lỗi ≤ 30 m (K1 + K2) | Lỗi / 10 hộp | Lỗi K2 tìm thêm sau K1 | Bỏ lọt / 10 hộp |
| --- | ---: | ---: | ---: | ---: | ---: |
| L1 | 50 | 10 | 2,00 | 5 | 1,00 |
| L2 | 63 | 4 | 0,63 | 1 | 0,16 |
| L3 | 44 | 4 | 0,91 | 1 | 0,23 |
| L4 | 67 | 6 | 0,90 | 2 | 0,30 |
| L5 | 45 | 7 | 1,56 | 1 | 0,22 |

## Mỗi người một điểm yếu, một hành động

| Thành viên | Điểm yếu (có số) | Hành động đo được ở vòng 2 | Chỉ số kiểm tra | Vòng 1 | Mục tiêu vòng 2 |
| --- | --- | --- | --- | ---: | ---: |
| Võ Duy Thành | Phần L1 còn 10 lỗi trong 30 m sau lượt tác giả (2,00/10 hộp); 4/10 là E5 xe buýt, người đi bộ chưa thêm | Mở đủ 7 camera và đánh dấu mọi xe buýt, người, xe hai bánh trong 30 m trước khi lưu | Lỗi/10 hộp ≤ 30 m trong phần L1 | 2,00 | 1,00 |
| Trần Quang Nam | Làm K1 của L1 bỏ lọt 5 lỗi trong 30 m (1,00/10 hộp), gồm 4 E5 và 1 E4 | Sau khi kiểm từng hộp, quét lại frame theo vòng 10 m / 20 m / 30 m ở view Top trước khi chuyền | Lỗi K2 tìm thêm sau lượt K1 của Trần Quang Nam / 10 hộp ≤ 30 m | 1,00 | 0,50 |
| Bùi Anh Dũng | Phần L3 còn 4 lỗi trong 30 m (0,91/10 hộp): 2 E6 trên bụi cây, 1 E4, 1 E5 | Với mọi hộp có cờ R_FLAT hoặc ở cạnh dải bụi cây: mở camera trước khi giữ | Lỗi/10 hộp ≤ 30 m trong phần L3 | 0,91 | 0,45 |
| Nguyễn Minh Hiếu | Phần L4 còn 6 lỗi trong 30 m (0,90/10 hộp): 4 E6, 2 E5 | Chạy `checks.py` trước khi chuyền và xử lý hết cờ R_FLAT/R_NARROW; quét VRU trong 30 m | Lỗi/10 hộp ≤ 30 m trong phần L4 | 0,90 | 0,45 |
| Lê Vĩnh Khải | Phần L5 còn 7 lỗi trong 30 m (1,56/10 hộp), 6/7 là E6 trên bụi cây và biển báo | Xóa hộp xe khi camera chỉ thấy bụi cây/cột; kiểm từng hộp ở cạnh dải phân cách | Lỗi/10 hộp ≤ 30 m trong phần L5 | 1,56 | 0,80 |

Chỉ số và mục tiêu chốt trước vòng 2 (phút 150) và không đổi sau đó.

## Lỗi lặp lại cả nhóm → đề xuất đổi quy tắc đã gửi

| Mã lỗi | Số lần | Quy tắc gây ra | Mã đề xuất đổi quy tắc |
| --- | ---: | --- | --- |
| E6 | 21 | R-LK-02 chưa nói cách xử lý hộp xe nằm trên bụi cây | ĐX-02 |
| E4 + E5 người/xe hai bánh | 5 + 1 | R-LK-06 chưa bắt buộc quét Pedestrian/Cyclist | ĐX-01 |
| E3 (Đơn A) | 0 (4 cờ R_SIZE) | Dung sai 15% của v0 | ĐX-03 |
| E8 chưa ai ghi | 0 | R-LK-01 chưa nói rõ xe sau bụi cây | ĐX-04 (chờ duyệt) |

E2 (28 lần) không cần đổi quy tắc: R-LK-04 đã đo được; lỗi đến từ việc tác giả chỉ sửa đáy trong 30 m vì thiếu giờ.

## Lưu ý

Báo cáo này là phản hồi nghề nghiệp, không dùng để xếp hạng.
