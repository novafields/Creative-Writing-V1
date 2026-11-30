"""Build the version 2 reader-ranking leaderboard from v2/judgments/*_raw.csv.

Writes v2/leaderboard.md, v2/data/ranks.csv, v2/data/own_story_excluded.csv,
the leaderboard section of v2/README.md, and the main README.md.

Each judge's own story is dropped and its ranks recounted 1..n. Stories are
ordered by median rank, then mean rank. Stories tied on both share a rank.
Tiers group stories whose rank range overlaps the range of the tier's top story.
"""
import csv, re, statistics as st
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KEY = dict(re.findall(r"^([A-Z0-9]{4})  (.+)$", (ROOT / "source/round2/story_key.txt").read_text(encoding="utf-8"), re.M))
JUDGES = {"Qwen 4 Max": "qwen_4_max", "Opus 5.5": "opus_5_5", "Gemini Hydrogen": "gemini_hydrogen",
          "GLM 5.3": "glm_5_3", "Grok 4.7": "grok_4_7"}

data, own_dropped = {}, {}
for judge, slug in JUDGES.items():
    rows = [[c.strip() for c in r] for r in csv.reader((ROOT / f"v2/judgments/{slug}_raw.csv").open(encoding="utf-8"), skipinitialspace=True) if r]
    d = {r[0]: {"rank": int(r[8]), "brief": r[7], "scores": [int(x) for x in r[1:7]]} for r in rows[1:]}
    assert len(d) == 31 and set(d) == set(KEY), judge
    own = [c for c, n in KEY.items() if n == judge]
    for c in own:
        del d[c]
    own_dropped[judge] = own
    for i, c in enumerate(sorted(d, key=lambda c: d[c]["rank"]), 1):
        d[c]["v2"] = i
    assert sorted(x["v2"] for x in d.values()) == list(range(1, len(d) + 1)), judge
    data[judge] = d

stories = []
for c, name in KEY.items():
    js = [j for j in data if c in data[j]]
    ranks = [data[j][c]["v2"] for j in js]
    stories.append({
        "code": c, "model": name, "ranks": {j: data[j][c]["v2"] for j in js},
        "median": st.median(ranks), "mean": sum(ranks) / len(ranks), "lo": min(ranks), "hi": max(ranks),
        "pass": sum(data[j][c]["brief"] == "PASS" for j in js), "n": len(js),
        "reader": sum(sum(data[j][c]["scores"]) / 6 for j in js) / len(js),
    })
stories.sort(key=lambda s: (s["median"], s["mean"]))
for s in stories:
    s["rank"] = 1 + sum((t["median"], t["mean"]) < (s["median"], s["mean"]) for t in stories)

anchor, tier_no = None, 0
for s in stories:
    if anchor is None or s["lo"] > anchor["hi"]:
        tier_no += 1; anchor = s
    s["tier"] = tier_no

def spearman(a, b):
    n = len(a); ma = sum(a) / n; mb = sum(b) / n
    num = sum((x - ma) * (y - mb) for x, y in zip(a, b))
    den = (sum((x - ma) ** 2 for x in a) * sum((y - mb) ** 2 for y in b)) ** 0.5
    return num / den
js = list(data); pairs = []
for i in range(len(js)):
    for k in range(i + 1, len(js)):
        common = [c for c in KEY if c in data[js[i]] and c in data[js[k]]]
        pairs.append(spearman([data[js[i]][c]["v2"] for c in common], [data[js[k]][c]["v2"] for c in common]))
agree = sum(pairs) / len(pairs)

def fmt(x):
    return str(int(x)) if float(x).is_integer() else f"{x:.1f}"

table = ["| Tier | Rank | Model | Story | Median rank | Range | Judges | Brief PASS | Reader avg (/10) |",
         "|--:|--:|---|---|--:|--:|--:|--:|--:|"]
for s in stories:
    table.append(f"| {s['tier']} | {s['rank']} | {s['model']} | {s['code']} | {fmt(s['median'])} | {s['lo']}–{s['hi']} | {s['n']} | {s['pass']}/{s['n']} | {s['reader']:.1f} |")
table = "\n".join(table)

(ROOT / "v2/leaderboard.md").write_text(
    "# Version 2 leaderboard\n\nRanked by median rank across judges. Each judge's own story is left out and its ranks are recounted. "
    "Ties on the median go to the mean rank; stories tied on both share a rank. Tiers group stories whose rank ranges overlap "
    f"their tier's top story. Average agreement between judges (Spearman, pairwise): {agree:.2f}.\n\n"
    + table + "\n\n[Back to the version 2 README](README.md)\n", encoding="utf-8")

with (ROOT / "v2/data/ranks.csv").open("w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["rank", "tier", "code", "model", "median_rank", "mean_rank", "min_rank", "max_rank", "judges", "brief_pass", "reader_avg"] + list(JUDGES))
    for s in stories:
        w.writerow([s["rank"], s["tier"], s["code"], s["model"], fmt(s["median"]), f"{s['mean']:.2f}", s["lo"], s["hi"], s["n"], s["pass"], f"{s['reader']:.2f}"]
                   + [s["ranks"].get(j, "") for j in JUDGES])
(ROOT / "v2/data/own_story_excluded.csv").write_text(
    "judge,excluded_story\n" + "".join(f"{j},{c or 'none'}\n" for j, cs in own_dropped.items() for c in (cs or [None])), encoding="utf-8")

readme_v2 = ROOT / "v2/README.md"
text = readme_v2.read_text(encoding="utf-8")
text = re.sub(r"<!-- leaderboard:start -->.*?<!-- leaderboard:end -->",
              lambda m: "<!-- leaderboard:start -->\n" + table + "\n<!-- leaderboard:end -->", text, flags=re.S)
readme_v2.write_text(text, encoding="utf-8")

(ROOT / "README.md").write_text(
    "# One brief, 31 stories: a reader-ranking comparison\n\n"
    "Five judges each read all 31 stories and ranked them from 1 to 31, in one prompt. The leaderboard uses each story's median rank "
    "across the judges. Each judge's own story is left out.\n\n"
    "- **Judges:** Qwen 4 Max, Opus 5.5, Gemini Hydrogen, GLM 5.3 and Grok 4.7.\n"
    f"- **Agreement:** the judges' orders correlate at {agree:.2f} on average (Spearman).\n"
    "- **Brief check:** pass or fail beside each story. It does not change the ranking.\n\n"
    "## Leaderboard\n\n"
    "Ties on the median go to the mean rank. Stories whose rank ranges overlap their tier's top story share a tier.\n\n"
    + table + "\n\n"
    "## More\n\n"
    "- [Method, results and limits](v2/README.md)\n"
    "- [Judge prompt](v2/judge_prompt.txt) and [pairwise prompt](v2/pairwise_prompt.txt)\n"
    "- [Ranks data](v2/data/ranks.csv) and [each judge's ranking](v2/judgments/)\n", encoding="utf-8")

print("stories:", len(stories), "| tiers:", tier_no, "| agreement:", round(agree, 2))
