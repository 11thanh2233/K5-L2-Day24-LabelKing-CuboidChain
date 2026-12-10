# Báo cáo sprint script · Nhóm LabelKing

Người viết: Trần Quang Nam (Script lead). Công cụ đo: `scripts/script_eval.py`, chạy trên snapshot **T** và **K1** của cả 5 phần việc (lượt 2 nối với `_T`, lượt 3 nối với `_K1`). Không đo trên `_K2`.

## Bộ luật trong `checks.py` (8 luật, 5 luật nhóm thêm)

| Luật | Mã | Điều kiện gắn cờ | Nguồn |
| --- | --- | --- | --- |
| R_DAY | E2 | Đáy hộp lệch mặt đất cục bộ > 0,3 m | starter |
| R_SIZE | E3 | Dài/rộng/cao ngoài Bảng 4.3 ± dung sai (v0: 15%; v1: 5% xe, 10% người) | starter, sửa theo ĐX-03 |
| R_PTS | E6 | < 5 điểm trong hộp | starter |
| R_FLAT | E6 | Hộp Car/Truck/Bus mà < 20% điểm của vật cao hơn đất 1,0 m (bụi cây, bồn hoa) | nhóm, từ 17 dòng E6 vòng 1 |
| R_NARROW | E6 | Hộp Car mà 90% điểm trải < 1,3 m theo cả hai trục (cột, xe đạp dựng, xe máy) | nhóm |
| R_AXIS | E1 | Trục dài cụm điểm (≥ 60 điểm, dẹt ≥ 3:1) lệch trục hộp > 30° | nhóm |
| R_OVERLAP | E6 | Hai hộp chồng nhau BEV-IoU > 0,3 | nhóm |
| R_SPILL | E7 | > 60% điểm của vật trong vùng nới 0,8 m nằm ngoài hộp | nhóm |

`checks.py` mặc định chạy cấu hình v1 (30 m, dung sai Đơn A). Đặt `DAY24_GUIDELINE=v0` để chạy lại đúng cấu hình đã đo vòng 1 (50 m, ±15%); đã chạy lại và ra cùng số cờ, cùng số khớp.

## Vòng 1 · `script_eval_r1.json`

| Chỉ số | Tử số / mẫu số | Giá trị |
| --- | --- | ---: |
| Recall | 38 lỗi khớp / 56 dòng audit có hộp | 0,679 |
| Precision tối thiểu | 38 cờ khớp / 137 cờ | 0,277 |
| Dòng audit ngoài mẫu | 10 dòng E5 (vật chưa có hộp, script không thể gắn cờ) | — |

### Theo mã lỗi

| Mã | Audit | Cờ | Khớp | Recall | Precision tối thiểu |
| --- | ---: | ---: | ---: | ---: | ---: |
| E1 | 2 | 10 | 1 | 1/2 = 0,50 | 1/10 = 0,10 |
| E2 | 28 | 28 | 28 | 28/28 = 1,00 | 28/28 = 1,00 |
| E3 | 0 | 4 | 0 | null (mẫu số 0) | 0/4 = 0,00 |
| E4 | 5 | 0 | 0 | 0/5 = 0,00 | null (không có cờ E4) |
| E6 | 21 | 58 | 9 | 9/21 = 0,43 | 9/58 = 0,16 |
| E7 | 0 | 37 | 0 | null (mẫu số 0) | 0/37 = 0,00 |

### Theo luật

| Luật | Cờ | Khớp | Precision tối thiểu |
| --- | ---: | ---: | ---: |
| R_DAY | 28 | 28 | 1,00 |
| R_FLAT | 37 | 7 | 0,19 |
| R_NARROW | 25 | 3 | 0,12 |
| R_AXIS | 10 | 1 | 0,10 |
| R_SIZE | 4 | 0 | 0,00 |
| R_PTS | 1 | 0 | 0,00 |
| R_SPILL | 37 | 0 | 0,00 |
| R_OVERLAP | 0 | 0 | null |

## Nhận xét

1. **R_DAY 28/28 không phải bằng chứng độc lập.** K1 đo khoảng hở đáy ở view Side bằng cùng cách lấy mặt đất (phân vị 5% trong vòng 4 m) như luật. Luật và người dùng một thước nên khớp tuyệt đối. Chỉ Gold mới cho biết thước này đúng hay không.
2. **R_FLAT là luật mới bắt E6 tốt nhất**: 7/21 lỗi E6 (33%), chủ yếu hộp trên bụi cây dải phân cách. Nó bỏ sót 14 hộp ma trên bụi cây cao, bồn hoa có biển quảng cáo hoặc cột, vì ở đó > 20% điểm vẫn cao hơn 1 m.
3. **R_SPILL 37 cờ, 0 khớp.** Hộp pre-label bám sát cụm điểm, phần điểm "tràn" là vật bên cạnh (xe máy đỗ sát, lan can). Ngưỡng 60% vẫn quá nhạy; vòng 2 chỉ dùng làm gợi ý mở camera.
4. **E4 recall 0/5.** R_NARROW gắn E6 cho cùng loại hộp (xe máy bị gán Car) nên 7249 có cờ nhưng sai mã. Cờ đúng hộp, sai mã vẫn tính là không khớp.
5. **Script không chạm tới E5**: 10/66 dòng vòng 1 (15%) là vật thiếu hộp.

### Cờ đúng (đã đối chiếu audit)

| Snapshot | Frame | Hộp | Luật | Lỗi trong audit |
| --- | --- | --- | --- | --- |
| r1_L2_T | s05f29 | 7403 | R_FLAT + R_NARROW | E6, bụi cây sát lề, 8,9 m |
| r1_L1_K1 | s01f24 | 7268 | R_NARROW | E6, dãy xe đạp công cộng dựng, 32 m |
| r1_L4_K1 | s01f42 | 7484 | R_AXIS | E1, trục hộp lệch 37° so với cụm điểm |

### Cờ nhầm (mở `bev_viz.py` và camera trước khi kết luận)

| Snapshot | Frame | Hộp | Luật | Vì sao nhầm |
| --- | --- | --- | --- | --- |
| r1_L2_T | s02f09 | 7352 | R_FLAT | BEV: hàng lan can cắt qua hộp, 80 điểm sát đất. Camera cam03 thấy taxi thật sau lan can. Xe bị che nên điểm thấp. |
| r1_L2_T | s04f37 | 7392 | R_FLAT | SUV đen thật sau rào chắn vàng (cam06); rào che phần thân dưới. |

## Vòng 2 · cổng QC và `script_eval_r2.json`

Cổng QC chạy `checks.py` v1 trên bản v0 của từng phần việc trước khi chuyền:

| Phần việc | Cờ trước cổng | Hộp có cờ | Hộp đã sửa | Hộp giữ có lý do | Cờ còn lại khi chuyền |
| --- | ---: | ---: | ---: | ---: | ---: |
| L1 | 9 | 8 | 8 | 0 | 0 |
| L2 | 8 | 8 | 3 | 5 (7352, 7367, 7392, 7393 xe thật bị che; 7380 xe máy đỗ sát) | 5 |
| L3 | 11 | 9 | 8 | 1 (7470 chờ phân xử, ảnh tối) | 3 |
| L4 | 7 | 7 | 5 | 2 (7531, 7565 xe thật bị che) | 2 |
| L5 | 7 | 7 | 7 | 0 | 0 |
| Tổng | 42 | 39 | 31 | 8 | 10 |

Đo vòng 2: recall 0/9 = 0,00, precision tối thiểu 0/18 = 0,00. 14 dòng E5 nằm ngoài mẫu. Kết quả này là hệ quả của cổng: mọi lỗi luật bắt được đã được sửa trước khi K1/K2 nhận việc. 18 cờ còn lại là 8 hộp giữ có lý do, đếm trên cả snapshot T và K1. 9 lỗi người tìm thêm thuộc loại không luật nào đo (E8 7 dòng, E4 1, E6 1), chỉ 1/23 dòng vòng 2 có cờ script (`co_bi_script_co = co`).

## Việc tiếp theo cho script

- Thêm luật E8: hộp xe có điểm thấp hơn 60% chiều cao hộp và có cụm điểm khác chắn giữa hộp và cảm biến, gợi ý bật `occluded`.
- Thêm cờ E5 cho Pedestrian/Cyclist: cụm 25–400 điểm, cao 1,4–2,0 m, rộng ≤ 1 m, chưa có hộp trong 1,5 m. Thử trên vòng 1 cho 106 ứng viên, kiểm camera thấy khoảng 15 vật thật (≈ 14%), nên chỉ dùng làm danh sách quét, không làm cổng.
