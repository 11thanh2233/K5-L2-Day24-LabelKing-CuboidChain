#!/usr/bin/env python3
"""Check Python, starter commands, and optional Day 24 inputs."""

import argparse
import json
from pathlib import Path
import subprocess
import sys
from urllib.error import URLError
from urllib.parse import urlsplit
from urllib.request import urlopen


ROOT = Path(__file__).resolve().parent
SCRIPTS = ("session.py", "export_snapshot.py", "checks_starter.py", "audit_report.py")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-vf", type=Path, help="Thư mục Data-VF cục bộ")
    parser.add_argument("--cvat-url", help="Địa chỉ gốc của CVAT, chưa cần đăng nhập")
    args = parser.parse_args()
    if sys.version_info < (3, 10):
        parser.exit(1, "Cần Python 3.10 trở lên.\n")

    problems = []
    for script in SCRIPTS:
        result = subprocess.run(
            [sys.executable, "-X", "utf8", str(ROOT / "scripts" / script), "--help"],
            capture_output=True, text=True, encoding="utf-8",
        )
        if result.returncode:
            details = result.stderr.strip().splitlines()
            problems.append(f"{script}: {details[-1] if details else result.returncode}")
    if args.data_vf and not any(args.data_vf.glob("sequence_*/lidar/*.bin")):
        problems.append("Thư mục Data-VF thiếu sequence_*/lidar/*.bin.")
    if args.cvat_url:
        try:
            url = urlsplit(args.cvat_url)
            if url.scheme not in {"http", "https"} or not url.netloc or url.query or url.fragment:
                raise ValueError("Cần địa chỉ bắt đầu bằng http:// hoặc https://")
            with urlopen(args.cvat_url.rstrip("/") + "/api/server/about", timeout=5) as response:
                if not json.load(response).get("version"):
                    raise ValueError("API không trả phiên bản CVAT")
        except (URLError, OSError, ValueError) as exc:
            problems.append(f"Chưa xác minh được CVAT: {exc}")
    if problems:
        for issue in problems:
            print(f"✗ {issue}", file=sys.stderr)
        parser.exit(1, "Chưa sẵn sàng. Cài phụ thuộc bằng python -m pip install -r requirements.txt.\n")
    print("Sẵn sàng. Các lệnh starter mở được.")
    if not (args.data_vf and args.cvat_url):
        print("Kiểm thêm CVAT local bằng --cvat-url http://localhost:8080 và dữ liệu zip của coach bằng --data-vf.")


if __name__ == "__main__":
    main()
