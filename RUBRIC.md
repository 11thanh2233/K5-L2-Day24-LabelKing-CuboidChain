# Cách chấm · Day 24

| Tiêu chí | Điểm | Bằng chứng |
| --- | ---: | --- |
| Guideline v0 → v1 | 10 | Guideline v0 tối đa 1 trang và có ít nhất 5 Rule ID đo được. Changelog v1 ghi mã đề xuất đã duyệt cho mỗi thay đổi. |
| Nhật ký và mã lỗi | 12 | Hai vòng audit đủ cột, ≥90% dòng có mã lỗi, mức và bằng chứng, ghi nguồn nhất quán |
| Sprint script và cổng QC | 15 | ≥6 luật, báo recall và precision kèm tử số và mẫu số, minh họa luật mới và dùng cổng QC ở vòng 2. Chấp nhận `null` khi mẫu số bằng 0 và nhóm giải thích rõ. |
| Điểm yếu, hành động và cải thiện | 15 | Điểm yếu có số và hành động đo được (8 điểm), mức đạt mục tiêu cải thiện của các thành viên (7 điểm) |
| Nghiệm thu QC 5 | 10 | Đủ hạn ngạch mẫu toàn nhóm, nhật ký quét frame, quyết định và căn cứ khớp bản v1 |
| Đối chiếu gold | 23 | F1 theo lớp, lấy trung bình theo số hộp Gold của từng lớp (15 điểm, tăng tuyến tính từ 0 ở F1 ≤0,50 đến 15 ở F1 ≥0,85), ca ngược đầu (4 điểm), sai đáy và kích thước (4 điểm) |
| Trình bày | 8 | `present.pdf` đủ 5 slide, mỗi kết luận có số |
| Exit ticket | 7 | Ba câu, coach chấm |

### Cách tính 7 điểm cải thiện

Mỗi thành viên chốt trước vòng 2 một chỉ số và mục tiêu khác số vòng 1. Đo hai vòng trên cùng định nghĩa, đơn vị và cơ sở so sánh (ví dụ số lỗi trên 10 hộp). Tỷ lệ đạt mục tiêu = (số vòng 2 − số vòng 1) / (mục tiêu − số vòng 1), giới hạn từ 0 đến 1. Giữ nguyên, xấu đi hoặc thiếu số liệu so sánh được tính 0 cho thành viên đó. Điểm cải thiện của nhóm bằng 7 nhân trung bình tỷ lệ của tất cả thành viên. Ví dụ lỗi giảm từ 20% xuống 15% với mục tiêu 10% thì đạt 50% mục tiêu.

### Trình bày

Nếu thiếu thời gian, Coach có thể yêu cầu trình bày 3 slide. Nhóm vẫn nộp đủ 5 slide trong `present.pdf`.

### Đối chiếu Gold

Coach chấm từ chính bộ snapshot v1 sau K2 đã dùng cho QC5.

- F1 dùng cặp đúng lớp có BEV-IoU ≥ 0,50. Các cặp có BEV-IoU từ 0,50 đến dưới 0,70 vẫn được tính khi đo F1 và được ghi riêng là lỗi E7 khi đánh giá hình học.
- Hướng đầu được 4, 3, 1 hoặc 0 điểm tương ứng với 0, 1, 2 hoặc từ 3 ca ngược đầu trở lên. Một ca được tính là ngược đầu khi góc lệch lớn hơn 90°.
- Sai đáy và kích thước tối đa 4 điểm khi sai số đáy trung bình ≤ 0,20 m và sai số kích thước trung bình ≤ 15%. Với mỗi cặp, lấy sai số tương đối lớn nhất trong ba chiều dài, rộng và cao rồi tính trung bình các cặp.
- Nếu không có cặp đúng lớp nào ghép được, cả hai mục điểm hình học đều bằng 0.

Điểm kết quả nhãn tính theo nhóm. Coach có thể điều chỉnh điểm quy trình của một thành viên nếu quan sát thấy người đó không tham gia và ghi rõ lý do.

Các trường hợp trừ điểm gồm kết luận thiếu số liệu (−5/câu, tối đa −10), đổi quy tắc ngoài quy trình (−5), xếp hạng người kiểm (−5). Coach loại phần so gold nếu dùng gold từ nguồn ngoài buổi để làm bài. Công cụ tự kiểm của repo chỉ soát hồ sơ.
