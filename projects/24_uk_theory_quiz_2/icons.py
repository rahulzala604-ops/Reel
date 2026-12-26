"""Finds the sign pictures that the scenes use, so that soundtrack.py can put them in the timing file."""
import re, pathlib
NAMES = {"545", "601.1"}
for f in pathlib.Path(__file__).parent.glob("sets_*.js"): NAMES |= set(re.findall(r"(?:s\.post|s\.ask|s\.sign|s\.official|signMat|P\.unit\(s,|P\.manlamp\(s,)\(?\s*'([^']+)'", f.read_text()))
