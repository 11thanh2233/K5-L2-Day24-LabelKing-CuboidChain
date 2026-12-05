<h1 align="center">Day 24 · Dây chuyền cuboid</h1>

<p align="center">
  <a href="docs/lab/nhap-mon-day-24.html"><img src="docs/assets/nhap-mon/hoi-an.jpg" alt="Phố Hội An, hai người đi cạnh xe đạp. Bấm để mở bài tập đọc ảnh." width="720"></a>
</p>

<p align="center"><a href="docs/assets/nhap-mon/NGUON-ANH.md">Ảnh Hội An · Mark Fischer · CC BY-SA 2.0</a></p>

<p align="center">
  <img alt="Bài nhập môn bằng ảnh" src="https://img.shields.io/badge/Nh%E1%BA%ADp%20m%C3%B4n-25%E2%80%9335%20ph%C3%BAt-2e548a?style=flat-square">
  <img alt="CVAT 3D" src="https://img.shields.io/badge/CVAT-3D-1a3355?style=flat-square">
  <img alt="240 phút" src="https://img.shields.io/badge/Bu%E1%BB%95i-240%20ph%C3%BAt-2f8f5b?style=flat-square">
  <img alt="Có bài làm cá nhân" src="https://img.shields.io/badge/Th%E1%BB%B1c%20h%C3%A0nh-C%C3%A1%20nh%C3%A2n%20%7C%20Nh%C3%B3m-667085?style=flat-square">
</p>

<h3 align="center">Ba người đã kiểm một lô nhãn.<br><em>Bạn cần bằng chứng gì trước khi ký giao lô?</em></h3>

---

## Bắt đầu ở đây

| Bạn muốn làm gì? | Mở gì trước? | Bạn làm ra gì? |
| --- | --- | --- |
| **Làm một mình hoặc mới học** | [Bài tập bằng ảnh thật](docs/lab/nhap-mon-day-24.html) · 25–35 phút, dùng trình duyệt hoặc giấy | Chọn nhãn, ghi dấu hiệu, quyết định ba lô và tự kiểm lại |
| **Làm thực hành CVAT theo nhóm** | [Hướng dẫn lab](docs/lab-day24.html) · [Lệnh thực hành](ngay-24/lab-24.md) · [Tự kiểm từng chặng](CHECKPOINTS.md) | Sửa nhãn 3D qua hai lượt kiểm, chạy luật và nghiệm thu cả lô |

**Làm nhóm mà chưa quen code?** Bạn có thể bắt đầu ở phần kiểm bằng mắt hoặc ghi bằng chứng vào nhật ký. Khi nhóm thử script, lấy các ca bạn đã kiểm để xem công cụ bắt đúng hay báo nhầm.

**Thử ngay trên ảnh đầu trang.** Bạn sẽ gán nhãn gì cho người áo tím đang cầm tay lái? Nhìn vị trí chân và tư thế rồi mở [bài bằng ảnh thật](docs/lab/nhap-mon-day-24.html#hoi-an) để tự đối chiếu.

Ngày 13 bạn đã căn cuboid. Ngày 14 bạn dùng PointPillars để tạo nhãn gợi ý. Hôm nay, cả nhóm sửa các nhãn đó, chuyền qua hai người kiểm và ghi lại vì sao từng hộp được giữ, sửa, thêm hoặc xóa. Cuối buổi, nhóm ký một quyết định cho cả lô: **Release** để giao, **Hold** để chờ kiểm thêm hoặc **Rework** để sửa rồi kiểm lại.

**Sau buổi này, bạn làm được:**

- Căn tâm, đáy, kích thước và hướng đầu của cuboid bằng camera và các góc nhìn LiDAR.
- Chuyền một phần việc từ tác giả qua K1 và K2, xuất snapshot sau từng lượt và ghi bằng chứng vào audit.
- Viết luật gắn cờ, đọc precision/recall và giải thích cờ nhầm hoặc lỗi bỏ sót.
- Dùng Phiếu QC 5 để kiểm cả hộp đã có và frame có thể còn thiếu vật.

## Ba hình đúng/sai · Thử nhìn trước khi mở lời giải

Dùng [ảnh bãi xe thật](docs/assets/nhap-mon/bai-xe.jpg) để tìm đèn hậu, mặt đường và phần thân xe bị che. [Bài nhập môn đặt ảnh cạnh cả ba sơ đồ](docs/lab/nhap-mon-day-24.html#anh-xe).

**Thử trên CVAT:** Trỏ chuột vào dòng **Car** trong bảng **Objects** để hiện chấm điều khiển. Vòng vàng trong ảnh chỉ vị trí bắt đầu kéo. Cả ba ảnh chụp dùng [cảnh điểm minh họa tự tạo](docs/assets/nhap-mon/NGUON-ANH.md#ảnh-chụp-cvat).

### A · Hộp quay ngược đầu

![Hai hộp cùng vị trí và kích thước. Bên đúng chỉ đầu xe, bên sai chỉ đuôi.](docs/assets/nhap-mon/huong-hop.png)

![Ảnh CVAT Top. Vòng số 1 bao quanh chấm xanh nằm ngoài hộp, ngay phía trên cạnh dài.](docs/assets/cvat-demo/top-xoay.png)

**1 · Xoay ở Top (góc trên).** Nhấn giữ **chấm xanh** phía ngoài hộp rồi kéo theo cung quanh tâm. So lại mũi tên hướng đầu xe với camera.

**Thử nhìn:** Dấu hiệu nào cho biết mũi tên đang chỉ về đuôi?

<details>
<summary>Mở lời giải · Hướng đầu xe</summary>

Đèn hậu giúp nhận ra đuôi xe. Nếu tâm và kích thước còn khớp, chỉ chỉnh hướng đầu hộp sau khi kiểm camera.

</details>

### B · Hộp lơ lửng

![Góc nhìn bên. Hộp đúng chạm mặt đường. Hộp sai có khoảng hở dưới đáy.](docs/assets/nhap-mon/day-hop.png)

![Ảnh CVAT Side. Vòng số 2 nằm trong lòng hộp, cách các chấm đỏ ở góc.](docs/assets/cvat-demo/side-ha.png)

**2 · Hạ ở Side (góc bên).** Nhấn giữ **trong lòng hộp**, tránh các chấm góc, rồi kéo thẳng xuống. Dừng khi đáy chạm hàng điểm nền. Cách này giữ nguyên chiều cao hộp.

**Thử nhìn:** Hạ cả hộp hay chỉ kéo cạnh đáy?

<details>
<summary>Mở lời giải · Đáy hộp</summary>

Hạ cả hộp. Kéo riêng cạnh đáy làm thay đổi chiều cao của khung.

</details>

### C · Hộp quá nhỏ hay lệch tâm?

![Cùng một thân xe với hộp đúng, hộp co nhỏ quanh cùng tâm và hộp giữ kích thước nhưng bị lệch tâm.](docs/assets/nhap-mon/kich-thuoc-va-tam.png)

![Ảnh CVAT Front. Vòng số 3 bao quanh chấm đỏ ở góc trên bên phải của hộp.](docs/assets/cvat-demo/front-noi.png)

**3 · Nới ở Front (góc trước).** Nhấn giữ **chấm đỏ ở góc trên bên phải** rồi kéo ngang ra ngoài để nới chiều rộng. Mép đối diện giữ nguyên nên tâm hộp sẽ dịch theo. Kiểm lại cả hai mép trước khi lưu.

**Thử nhìn:** Hộp nào cần nới cạnh? Hộp nào cần dời nguyên khung?

<details>
<summary>Mở lời giải · Kích thước và tâm</summary>

Khung giữa cắt thân xe dù tâm đúng, nên nới cạnh. Khung phải giữ kích thước nhưng sai vị trí, nên dời cả hộp.

</details>

## Chuẩn bị nếu làm thực hành CVAT

1. Một bạn fork repo này về GitHub của mình và thêm các bạn cùng nhóm làm collaborator. Cả nhóm dùng chung fork đó. Mỗi người clone fork, mở terminal ở thư mục repo rồi chạy:

   ```sh
   python -m pip install -r requirements.txt
   python check_setup.py
   ```

   Thấy **Sẵn sàng** nghĩa là các lệnh starter mở được.
2. Bật CVAT local đã cài ở Day 12–13. Lớp không có server CVAT chung, mỗi người dùng CVAT trên máy mình tại `http://localhost:8080`. Coach gửi dữ liệu VF bằng file zip. Giải nén vào `data/` (Git bỏ qua thư mục này) hoặc ra ngoài repo, rồi kiểm lại:

   ```sh
   python check_setup.py --cvat-url http://localhost:8080 --data-vf /duong-dan/Data-VF
   ```
3. Điền [TEAM](TEAM.md). Với mỗi phần việc, ghi rõ ai gán nhãn, ai kiểm lần 1 và ai kiểm lần 2. Mở [đồng hồ Day 24](docs/lab/timer-lab-24.html) nếu nhóm tự canh giờ.

## Lịch buổi thực hành CVAT · 240 phút

```mermaid
flowchart LR
    T1["14:00 · Chia vai và tạo pre-label"] --> T3["14:45 · Kiểm chéo vòng 1"]
    T3 --> T4["15:30 · Viết luật"]
    T4 --> T6["16:30 · Kiểm chéo vòng 2"]
    T6 --> T7["17:10 · Nghiệm thu"]
    T7 --> T9["17:35 · Trình bày"]
```

| Giờ | Chặng | Nhóm cần có khi xong |
| --- | --- | --- |
| 14:00–14:45 | T1–T2 · Chia vai, guideline v0, pre-label | Lịch chuyền và snapshot gốc r0 cho từng phần việc |
| 14:45–15:30 | T3 · Tác giả → K1 → K2 | Ba snapshot mỗi phần việc, nhật ký vòng 1 |
| 15:30–16:30 | T4–T5 · Viết luật, tìm điểm yếu, duyệt thay đổi | `checks.py`, báo cáo script, guideline v1 |
| 16:30–17:10 | T6 · Vòng 2 có cổng QC | Nhãn v1, snapshot và nhật ký vòng 2 |
| 17:10–17:35 | T7–T8 · Nghiệm thu, đối chiếu gold do coach mở | Hai CSV QC, quyết định lô, nhận xét có số |
| 17:35–18:00 | T9 · Trình bày và exit ticket | Năm slide của nhóm, phiếu cá nhân |

## Làm lab · Mở đúng công cụ ở từng chặng

| Khi cần | Dùng |
| --- | --- |
| Chia lượt và xuất snapshot CVAT | [Lệnh T1–T3](ngay-24/lab-24.md#t1t3--chia-lượt-và-xuất-snapshot), [mẫu audit vòng 1](templates/audit_log_r1.csv) |
| Viết thêm luật và xem audit | [Lệnh T4–T6](ngay-24/lab-24.md#t4t6--sprint-và-cổng-qc), [starter ba luật](scripts/checks_starter.py), [mẫu audit vòng 2](templates/audit_log_r2.csv) |
| Quyết định có giao lô | [Phiếu QC 5](docs/qc5.html), [mẫu kiểm cuboid](docs/qc5.csv), [mẫu quét frame](docs/qc5-frames.csv) |
| Soát đủ tệp trước khi nộp | `python -m labkit`; dùng `--checkpoint round-1` hoặc `--checkpoint qc` nếu đang giữa buổi |

> [!IMPORTANT]
> T7 kiểm ít nhất 60 cuboid của **cả nhóm** và quét thêm frame để tìm vật chưa có hộp. Một E5 nặng đã xác minh trong lượt quét dẫn đến **Rework** dù các hộp trong mẫu đạt. Nếu bằng chứng còn thiếu, ghi ca chờ phân xử. Xem [quy định làm bài](RULES.md) và [luật quyết định đầy đủ](docs/lab-day24.html#khuon-qc5).

## Chấm điểm và nộp bài

Bài cá nhân bằng ảnh dùng phiếu tự kiểm. Các tiêu chí dưới đây áp dụng cho bài nhóm 100 điểm. [Rubric](RUBRIC.md) cho biết coach chấm guideline, audit, script, cải thiện qua hai vòng, QC 5, đối chiếu gold và trình bày như thế nào. Exit ticket nộp cá nhân.

Trước khi nộp, chạy `python -m labkit --checkpoint submit` và đối chiếu [danh sách tệp phải nộp](SUBMISSION.md). Commit hồ sơ trong `ket-qua/` lên fork của nhóm, rồi mỗi thành viên nộp link fork lên LMS. Không commit dữ liệu trong file zip của coach (BIN/PCD, ảnh camera) và ảnh BEV dựng từ dữ liệu đó.

## Bản đồ repo

| Vị trí | Nội dung |
| --- | --- |
| [`docs/`](docs/) | Hướng dẫn HTML, đồng hồ và Phiếu QC 5 |
| [`ngay-24/`](ngay-24/) | Sổ tay lệnh theo chặng |
| [`scripts/`](scripts/) | Lịch chuyền, xuất snapshot, starter kiểm hộp và báo cáo audit |
| [`templates/`](templates/) | Mẫu nhật ký và đề xuất đổi guideline |
| [`ket-qua/`](ket-qua/) | Hồ sơ làm bài, commit lên fork để nộp |
