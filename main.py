import os
from pathlib import Path

ENTRY = "Sorry I missed standup, I locked myself out in slippers with the trash bag and waved at my neighbor's doorbell camera for six minutes until she asked if I was selling something."

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
