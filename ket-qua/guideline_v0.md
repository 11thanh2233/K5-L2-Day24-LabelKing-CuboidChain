# Guideline v0 · Cuboid VF · Nhóm LabelKing

Phạm vi: tâm hộp trong 50 m (ngang). Năm lớp: Car, Truck, Bus, Cyclist, Pedestrian. Mỗi vật một cuboid **Shape** trên từng frame. Kiểm mỗi hộp ở 3 view (Top, Side, Front) và ít nhất một ảnh camera thấy vật.

| Rule ID | Chủ đề | Quy tắc đo được |
| --- | --- | --- |
| [R-LK-01] | Che khuất | Bật `occluded` khi ≥ 20% thân vật bị che trên camera hoặc mất điểm LiDAR. Vật bị che vẫn vẽ đủ kích thước thật theo Bảng 4.3, không co theo phần nhìn thấy. |
| [R-LK-02] | Thưa điểm | Chỉ vẽ khi có ≥ 5 điểm LiDAR trong hộp **và** camera thấy vật. Hộp < 5 điểm hoặc camera không thấy vật là hộp ma (E6), xóa. |
| [R-LK-03] | Hướng đầu xe | Mũi tên hướng chỉ về đầu xe (đèn pha, kính lái trước). Xe đứng yên: theo đầu xe trên camera. Trục hộp lệch trục cụm điểm > 30° là E1. |
| [R-LK-04] | Đáy chạm đường | Đáy hộp cách mặt đường cục bộ (phân vị 5% điểm trong vòng 4 m quanh hộp) ≤ 0,3 m. Sửa bằng cách hạ/nâng cả hộp ở view Side, giữ chiều cao. |
| [R-LK-05] | Car / Truck | Bán tải, van, SUV dài ≤ 5,6 m và cao ≤ 2,4 m là Car. Xe có thùng hàng hoặc dài > 5,6 m hoặc cao > 2,4 m là Truck. Bus: chở khách, dài ≥ 9 m. |
| [R-LK-06] | Người trên xe hai bánh | Người đang ngồi trên xe máy/xe đạp là **một** hộp Cyclist bao cả người và xe. Xe hai bánh dựng không người: không gán. |

## Mã lỗi

Dùng E1–E8 của lab (mục 8.1), không thêm mã riêng. Mức: E1 ngược đầu nặng, lệch 30–90° chính; E5 ≤ 30 m nặng, 30–50 m chính; E4 Pedestrian ↔ Cyclist nặng, cặp khác chính; còn lại theo mức mặc định.

## Thứ tự kiểm mỗi hộp (T, K1, K2 như nhau)

1. Camera: vật có thật không, lớp gì (R-LK-02, R-LK-05, R-LK-06).
2. Top: tâm, trục, hướng đầu (R-LK-03).
3. Side: đáy (R-LK-04), chiều cao.
4. Front: bề rộng; bật `occluded` nếu cần (R-LK-01).
5. Quét frame tìm vật chưa có hộp trong 50 m (E5).

Mỗi dòng nhật ký ghi bằng chứng đo được (số mét, số điểm, camera) và Rule ID liên quan trong `ghi_chu` khi có.
