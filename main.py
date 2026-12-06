"""Write the last-$100 entry as one UTF-8 line without a newline.
The exact bus fare and a mother's waiting plate make the reason concrete.
"""

import os
from pathlib import Path


LINE = "A $100 bus ticket home, because my mother still sets my plate out."

if not LINE.strip():
    raise ValueError("The entry line must not be empty or whitespace-only.")
if len(LINE) > 280:
    raise ValueError("The entry line must be at most 280 characters.")

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_bytes(LINE.encode("utf-8"))
