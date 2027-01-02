#!/usr/bin/env python3
# FULL ROOT 0101/1010 V15 | Adi Karic 418 | qp = 1 | seed 418
# Same proven V14 code, only penalty sweep changed: 0.010, 0.020, 0.040
from pathlib import Path
src = Path(__file__).with_name("full_root_v14_kingston.py").read_text(encoding="utf-8")
src = src.replace("V14", "V15").replace("v14", "v15")
src = src.replace("PENS=[0.0,0.002,0.01]", "PENS=[0.01,0.02,0.04]")
assert "PENS=[0.01,0.02,0.04]" in src
code = compile(src, "full_root_v15_kingston.py", "exec")
exec(code, {"__name__": "__main__", "__file__": str(Path(__file__).resolve())})
