"""Fail unless the only `sorry`/`admit` in code is the deliberate one in Challenge.lean."""
import pathlib, re, sys

def code(text):
    out, i, depth = [], 0, 0
    while i < len(text):
        two = text[i:i + 2]
        if depth == 0 and two == "--":
            j = text.find("\n", i); i = len(text) if j < 0 else j; continue
        if two == "/-": depth += 1; i += 2; continue
        if depth and two == "-/": depth -= 1; i += 2; continue
        if not depth: out.append(text[i])
        i += 1
    return "".join(out)

hits = {}
for f in sorted(pathlib.Path(".").rglob("*.lean")):
    if ".lake" in f.parts: continue
    n = len(re.findall(r"\b(?:sorry|admit)\b", code(f.read_text(encoding="utf-8"))))
    if n: hits[str(f)] = n
print(hits)
sys.exit(0 if hits == {"Challenge.lean": 1} else 1)
