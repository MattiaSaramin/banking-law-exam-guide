"""Sum the mock rubric points by sub-question and case, read from sections/12_mock.tex."""
import re, collections
s = open("sections/12_mock.tex", encoding="utf8").read()
rows = re.findall(r"^(\d)\.(\d+) & .*? & ([\d.]+)\\\\", s, flags=re.M)
case = collections.Counter()
for c, i, p in rows:
    case[c] += float(p)
print("items:", len(rows), "| per case:", dict(case), "| total:", sum(case.values()))
heads = re.findall(r"Case (\d), Q(\d) \(([\d.]+) points\)", s)
print("declared per-question:", heads, "| sum:", sum(float(h[2]) for h in heads))
