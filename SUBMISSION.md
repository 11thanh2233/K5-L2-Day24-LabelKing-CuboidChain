# Nộp bài · Day 24

Giữ hồ sơ trên máy trong `ket-qua/`. Gửi hồ sơ qua kênh riêng do coach chỉ định. Nếu nhóm dùng thư mục khác, thêm `--out-dir DUONG_DAN` khi chạy lệnh tự kiểm.

| Mốc | Hồ sơ |
| --- | --- |
| Vòng 1 | `session.md`, `schedule.csv`, `guideline_v0.md`, `annotations_v0.xml`, `audit_log_r1.csv` và snapshot `r0_L<n>.csv`, `r1_L<n>_T.csv`, `r1_L<n>_K1.csv`, `r1_L<n>_K2.csv` |
| QC 5 | `guideline_v1.md`, `annotations_v1.xml`, `audit_log_r2.csv`, snapshot `r2_L<n>_T.csv`, `r2_L<n>_K1.csv`, `r2_L<n>_K2.csv`, `qc5.csv`, `qc5-frames.csv`, `decision.md` hoặc `qc5.pdf` |
| Cuối buổi | Hồ sơ từ hai mốc trên, `checks.py`, `script_report.md`, `member_report_v0.md`, `member_report_v1.md`, `cr_form.csv`, `gold_report.md` và `present.pdf` |

Đặt các snapshot dưới `ket-qua/snapshots/`. Chép [TEAM](TEAM.md) vào hồ sơ nhóm. Exit ticket nộp cá nhân.

```sh
python -m labkit --checkpoint round-1
python -m labkit --checkpoint qc
python -m labkit --checkpoint submit
```

Các lệnh soát hình thức. Đọc [CHECKPOINTS](CHECKPOINTS.md) và đối chiếu [rubric](RUBRIC.md) trước khi gửi.
