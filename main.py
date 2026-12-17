#!/usr/bin/env python3
"""Write the entry text to /output/entry.txt.

Entry for the make.fun bounty "Cron Job Confessions: A 140-Character One-Line Excuse"
($2, https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d), by @piratedyan-02.
Deterministic: the same bytes are written on every run.
"""
import os
from pathlib import Path

TEXT = "Sorry — I set the cron to 'monthly' in dog years, so it fired every minute and still thinks it's being patient."

def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
