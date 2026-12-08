import os
from pathlib import Path

ENTRY = (
    "HOOK0-2:06:00 alarm→wallet↑;“AI farmed asleep,5 broke it”loop:loss? "
    "CAP 1word InterXB72 y65% wht/blk,yel$/time,red fail. "
    "RET2-8 02claim,8-14 3:30swap,14-20 05fail=rehook,20-26fix,"
    "26-30bal+tomorrow?↺alarm. Runway9:16,11Lab1.1x,CapCut auto,.4cut. "
    "Daily:lock frame/font/clock,swap#"
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
