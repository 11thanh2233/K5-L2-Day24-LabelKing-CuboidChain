# Báo cáo điểm yếu v1 · Nhóm LabelKing

Người tổng hợp: Bùi Anh Dũng (Audit lead). Bản v1 nộp cuối buổi: giữ nguyên số vòng 1, thêm kết quả vòng 2 từ `audit_log_r2.csv` (23 dòng) và `audit_report_r2.json`.

Nguồn vòng 1: `audit_log_r1.csv` (66 dòng, 66 lỗi tìm thấy sau lượt 3; K1 ghi 49, K2 ghi 17) và `audit_report_r1.json`.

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

## Mỗi người một điểm yếu, một hành động · kết quả vòng 2

Chỉ số đo lại trên cùng định nghĩa (lỗi người kiểm tìm thấy trong 30 m / 10 hộp trong 30 m của snapshot đầu vào). Mức đạt = (vòng 2 − vòng 1) / (mục tiêu − vòng 1), giới hạn 0–1.

| Thành viên | Điểm yếu (có số) | Hành động | Chỉ số | Vòng 1 | Mục tiêu | Kết quả vòng 2 | Mức đạt |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| Võ Duy Thành | L1 còn 10 lỗi/50 hộp sau lượt tác giả | Mở 7 camera, đánh dấu xe buýt, người, xe hai bánh trước khi lưu | Lỗi/10 hộp, L1 | 2,00 | 1,00 | 1,28 (6/47) | 0,72 |
| Trần Quang Nam | Làm K1 bỏ lọt 5 lỗi/50 hộp | Quét frame theo vòng 10/20/30 m trước khi chuyền | Bỏ lọt sau K1/10 hộp (vòng 2: K1 của L5) | 1,00 | 0,50 | 1,32 (5/38) | 0 |
| Bùi Anh Dũng | L3 còn 4 lỗi/44 hộp | Mở camera cho mọi hộp cạnh bụi cây | Lỗi/10 hộp, L3 | 0,91 | 0,45 | 0,00 (0/39) | 1,00 |
| Nguyễn Minh Hiếu | L4 còn 6 lỗi/67 hộp | Xử lý hết cờ R_FLAT/R_NARROW, quét VRU | Lỗi/10 hộp, L4 | 0,90 | 0,45 | 0,81 (5/62) | 0,20 |
| Lê Vĩnh Khải | L5 còn 7 lỗi/45 hộp, 6 là E6 | Xóa hộp khi camera chỉ thấy bụi cây/cột | Lỗi/10 hộp, L5 | 1,56 | 0,80 | 1,32 (5/38) | 0,32 |

Trung bình mức đạt = (0,72 + 0 + 1,00 + 0,20 + 0,32) / 5 = 0,448 → ước tính 7 × 0,448 = 3,1/7 điểm cải thiện.

Khác biệt cần biết khi đọc số vòng 2:

- Vai đã đổi: K1/K2 đổi chỗ theo `schedule_r2.csv`, nên lỗi bỏ lọt của Trần Quang Nam ở vòng 2 đo trên L5 (38 hộp), không phải L1.
- Quy tắc đã đổi: ĐX-01 buộc quét Pedestrian/Cyclist nên vòng 2 tìm 14 E5 người/xe hai bánh mà vòng 1 không ai tìm. Các vật này đã có từ vòng 1; số vòng 2 cao hơn một phần vì người kiểm tìm kỹ hơn, không chỉ vì tác giả làm kém đi.
- Số hộp đã đổi: cổng QC xóa 12 hộp ma trước khi K1 vòng 2 nhận việc (L1 47, L2 60, L3 39, L4 62, L5 38 hộp trong 30 m).
- E8: 7 dòng E8 ở L2, L5 là hộp có từ pre-label; vòng 1 không ai ghi E8.

## Bảng 1 và Bảng 2 · vòng 2

| Tác giả | E4 | E5 | E6 | E8 | Tổng (`nguon_loi = T`) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Võ Duy Thành (L1) | 1 | 4 | 1 | 0 | 6 |
| Trần Quang Nam (L2) | 0 | 4 | 0 | 0 | 4 |
| Bùi Anh Dũng (L3) | 0 | 0 | 0 | 0 | 0 |
| Nguyễn Minh Hiếu (L4) | 0 | 5 | 0 | 0 | 5 |
| Lê Vĩnh Khải (L5) | 0 | 1 | 0 | 0 | 1 |

| Người kiểm (K1 của) | E5 | E8 | Tổng bỏ lọt |
| --- | ---: | ---: | ---: |
| Bùi Anh Dũng (L1) | 2 | 0 | 2 |
| Nguyễn Minh Hiếu (L2) | 3 | 3 | 6 |
| Lê Vĩnh Khải (L3) | 0 | 0 | 0 |
| Võ Duy Thành (L4) | 1 | 0 | 1 |
| Trần Quang Nam (L5) | 1 | 4 | 5 |

## Lỗi do người kiểm gây ra (thấy ở vòng 2 và QC5)

| Hộp | Lượt gây lỗi | Lỗi | Ai phát hiện |
| --- | --- | --- | --- |
| 7283 (s02f37) | K1 vòng 1 (Trần Quang Nam) dời hộp Pedestrian lên gốc cây | E6 | K1 vòng 2 (Bùi Anh Dũng) |
| 7638 (s04f07) | K2 vòng 1 (Bùi Anh Dũng) thêm xe tải thành Bus | E4 | K1 vòng 2 (Bùi Anh Dũng) |
| 7641 (s04f19) | K2 vòng 1 (Võ Duy Thành) thêm xe, đáy cao hơn mặt đường > 0,3 m | E2 | Cổng QC (R_DAY), Nguyễn Minh Hiếu sửa |
| 7301 (s04f07) | K2 vòng 1 (Bùi Anh Dũng) đổi Car → Truck nhưng tâm vẫn lệch | E7 | Mẫu QC5 (Q02) |
| 7648 (s02f09) | K2 vòng 2 (Bùi Anh Dũng) thêm Cyclist, hộp phủ chốt cảnh sát | E7 | Mẫu QC5 (Q23) |

## Kết luận có số

1. Cổng QC xử lý 39 hộp có cờ trước khi chuyền (31 sửa, 8 giữ có lý do); sau cổng, 22/23 dòng vòng 2 là lỗi script không bắt (E5 14, E8 6, E4 1, E6 1).
2. Chỉ 1/5 thành viên (Bùi Anh Dũng) đạt mục tiêu; mức đạt trung bình 0,448. Trần Quang Nam xấu đi từ 1,00 lên 1,32 bỏ lọt/10 hộp vì L5 có 4 xe sau bụi cây chưa bật `occluded`.
3. Người kiểm gây ít nhất 5 lỗi (bảng trên), 3/5 do cùng một người kiểm (Bùi Anh Dũng) khi thêm hoặc đổi lớp xe lớn: K2 cần kiểm lại tâm hộp ở view Top sau mỗi lần thêm hộp.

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
