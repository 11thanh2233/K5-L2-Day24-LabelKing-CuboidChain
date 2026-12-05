"""Build an L1…LN handoff schedule from coach-assigned frame IDs."""

import argparse
import csv
import hashlib
from pathlib import Path
import re
import sys


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("frames", type=Path, help="Một mã sSSfII trên mỗi dòng, theo thứ tự coach cấp")
    parser.add_argument("members", nargs="+", help="Bí danh thành viên")
    args = parser.parse_args()
    frames = args.frames.read_text(encoding="utf-8").split()
    total = len(args.members)
    if not (3 <= total <= 5 and len(set(args.members)) == total):
        parser.error("Cần 3–5 bí danh riêng biệt")
    if (len(frames) != total * 6 or len(set(frames)) != len(frames)
            or any(re.fullmatch(r"s\d{2}f\d{2}", frame) is None for frame in frames)):
        parser.error("Cần đúng 6 frame hợp lệ và khác nhau cho mỗi thành viên")
    payload = "\n".join(frames) + "\n"
    print(f"SHA256 danh sách frame: {hashlib.sha256(payload.encode()).hexdigest()}", file=sys.stderr)
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(("lat", "frames", "T", "K1", "K2"))
    for i, author in enumerate(args.members):
        writer.writerow((f"L{i+1}", " ".join(frames[6*i:6*i+6]), author,
                         args.members[(i + 1) % total], args.members[(i + 2) % total]))


if __name__ == "__main__":
    main()
