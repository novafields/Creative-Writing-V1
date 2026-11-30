#!/usr/bin/env python3
"""Build the repo pages and data from source/round2/.

Usage:  python3 scripts/build.py

Before writing anything, the build checks that every judge included in JUDGES:
- has one row per scored story (stories in LATE may be pending until judged);
- has totals equal to the sum of its 22 trait scores, with every score in 0-20;
- has a note for every story;
- the consensus file has one line per story.

A judge's score for a story it wrote is skipped. Such pairs are found by
matching the judge's name against the key, and listed in data/excluded.csv.
A judge set to False in JUDGES is left out of every output.
"""

import csv
import json
import re
import shutil
import statistics as st
import sys
from decimal import Decimal
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "source" / "round2"
STORY_DIR = "Stories"
JUDGE_DIR = "LLM Judgement"
JUDGE_URL = quote(JUDGE_DIR)
AVERAGES_FILE = "average-scores.md"
N_TRAITS = 22
MAX_TOTAL = 20 * N_TRAITS
WORDS = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven"}
ORDINALS = {1: "first", 2: "second", 3: "third", 4: "fourth", 5: "fifth", 6: "sixth", 7: "seventh"}

# (display name, scores CSV, notes file, used in this build)
JUDGES = [
    ("Meta Muse Spark 1.3", "muse_spark_1_3.csv", "muse_spark_1_3_notes.md", True),
    ("Opus 5.5", "opus_5_5.csv", "opus_5_5_notes.md", True),
    ("GLM 5.3", "glm_5_3.csv", "glm_5_3_notes.md", True),
    ("Gemini Hydrogen", "gemini_hydrogen.csv", "gemini_hydrogen_notes.md", True),
    ("Luna 6 Thinking", "luna_6_thinking.csv", "luna_6_thinking_notes.md", True),
    ("Qwen 4 Max", "qwen_4_max.csv", "qwen_4_max_notes.md", True),
    ("Grok 4.7", "grok_4_7.csv", "grok_4_7_notes.md", True),
]

# Judges that are the same model as a contestant. That judge's score for the
# contestant's story is excluded, as with a judge's own story.
SAME_MODEL_AS = {"Luna 6 Thinking": "Luna 6"}

# Stories added after the others were judged; each judge scored them on their own.
# A LATE story with no judge rows yet is pending: kept in the stories file and key,
# left out of every generated output until scored.
LATE = {"OC3L", "GR42", "G4O1"}

# Consensus of the judges' notes: one strength sentence and one weakness
# sentence per story, shown in its own table after the leaderboard.
CONSENSUS_FILE = "consensus.md"


class DataError(Exception):
    pass


def slugify(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def read(path):
    return path.read_text(encoding="utf-8")


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def md_table(header, rows, align=None):
    align = align or ["---"] * len(header)
    out = ["| " + " | ".join(header) + " |", "|" + "|".join(align) + "|"]
    out += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return "\n".join(out)


def fmt(x):
    """Whole numbers without .0; medians of an even number of judges can be .5."""
    x = float(x)
    return str(int(x)) if x.is_integer() else f"{x:.1f}"


def parse_key():
    key = {}
    for line in read(SRC / "story_key.txt").splitlines():
        m = re.match(r"^([A-Z0-9]{4})\s{2}(.+)$", line)
        if m:
            key[m.group(1)] = m.group(2).strip()
    if not key:
        raise DataError("story_key.txt: no entries found")
    return key


def parse_stories():
    text = read(SRC / "stories_anonymized.txt")
    parts = re.split(r"^=+\nSTORY ([A-Z0-9]{4})\n=+\n", text, flags=re.M)
    stories = {}
    for i in range(1, len(parts), 2):
        body = parts[i + 1].strip("\n")
        if parts[i] in stories:
            raise DataError(f"stories file: code {parts[i]} appears twice")
        stories[parts[i]] = {"full": body, "words": len(body.split())}
    return stories


def parse_prompt():
    text = read(SRC / "judge_prompt.txt")
    brief = re.search(r"=== ORIGINAL BRIEF ===\n(.*?)\n=== END BRIEF ===", text, re.S)
    block = re.search(r"\nTRAITS\n(.*?)\n\nRULES\n", text, re.S)
    if not brief or not block:
        raise DataError("judge prompt: brief or TRAITS section not found")
    traits = []
    for line in block.group(1).splitlines():
        m = re.match(r"^(\d+)\. (.+)$", line)
        if m:
            raw = m.group(2)
            traits.append({"n": int(m.group(1)), "raw": raw,
                           "name": re.sub(r"\s*\(.*\)$", "", raw.rstrip("*")).strip(),
                           "negative": raw.endswith("*")})
    if [t["n"] for t in traits] != list(range(1, N_TRAITS + 1)):
        raise DataError("judge prompt: traits are not numbered 1-22")
    return {"text": text, "brief": brief.group(1).strip("\n"), "traits": traits,
            "scale": re.search(r"Each trait is scored out of 20[^\n]*", text).group(0),
            "neg_note": re.search(r"For negative traits \(marked \*\)[^\n]*", text).group(0)}


def parse_scores(filename, codes, allow_missing=frozenset()):
    rows = [[c.strip() for c in r] for r in csv.reader(read(SRC / filename).splitlines()) if r and any(r)]
    header = rows[0]
    if header[:2] != ["Story", "Est. Words"] or len(header) != 25 or header[-1] != "Total":
        raise DataError(f"{filename}: unexpected header")
    out = {}
    for r in rows[1:]:
        code = r[0]
        if len(r) != 25:
            raise DataError(f"{filename} {code}: {len(r)} columns, expected 25")
        if code in out:
            raise DataError(f"{filename}: {code} appears twice")
        traits = [int(x) for x in r[2:24]]
        total = int(r[24])
        if any(not 0 <= t <= 20 for t in traits):
            raise DataError(f"{filename} {code}: a trait score is outside 0-20")
        if sum(traits) != total:
            raise DataError(f"{filename} {code}: traits sum to {sum(traits)}, stated total {total}")
        out[code] = {"traits": traits, "total": total, "est_words": int(re.sub(r"[^0-9]", "", r[1]))}
    extra = set(out) - set(codes)
    if extra:
        raise DataError(f"{filename}: unknown story codes {sorted(extra)}")
    missing = set(codes) - set(out) - allow_missing
    if missing:
        raise DataError(f"{filename}: no rows for {sorted(missing)}")
    return out


def parse_notes(filename, codes, allow_missing=frozenset()):
    notes = {}
    for line in read(SRC / filename).splitlines():
        m = re.match(r"^([A-Z0-9]{4}): (.+)$", line.strip())
        if m:
            if m.group(1) in notes:
                raise DataError(f"{filename}: two notes for {m.group(1)}")
            notes[m.group(1)] = m.group(2)
    missing = set(codes) - set(notes) - allow_missing
    if missing:
        raise DataError(f"{filename}: no note for {sorted(missing)}")
    return notes


def main():
    key = parse_key()
    codes = sorted(key)
    stories = parse_stories()
    if sorted(stories) != codes:
        raise DataError("stories file and story key list different codes")
    prompt = parse_prompt()
    traits = prompt["traits"]

    judges = [name for name, _, _, use in JUDGES if use]
    data = {}
    for name, csv_file, notes_file, use in JUDGES:
        if use:
            data[name] = {"scores": parse_scores(csv_file, codes, LATE), "notes": parse_notes(notes_file, codes, LATE)}
    consensus = parse_notes(CONSENSUS_FILE, codes, LATE)
    pending = sorted(c for c in codes if any(c not in data[j]["scores"] for j in judges))
    active = [c for c in codes if c not in pending]
    excluded = [(j, c) for j in judges for c in codes if key[c] == SAME_MODEL_AS.get(j, j)]
    skip = set(excluded)
    n_judges = len(judges)

    per = {}
    for c in active:
        who = [j for j in judges if (j, c) not in skip]
        if len(who) < 2:
            raise DataError(f"story {c} has fewer than two judges")
        totals = [data[j]["scores"][c]["total"] for j in who]
        cols = [[data[j]["scores"][c]["traits"][t] for j in who] for t in range(N_TRAITS)]
        per[c] = {"who": who,
                  "totals": {j: data[j]["scores"][c]["total"] for j in who},
                  "median": st.median(totals),
                  "mean": Decimal(sum(totals)) / len(totals),
                  "spread": max(totals) - min(totals),
                  "trait_median": [st.median(col) for col in cols],
                  "trait_mean": [Decimal(sum(col)) / len(col) for col in cols]}

    order = sorted(active, key=lambda c: (-per[c]["median"], -per[c]["mean"]))
    rank, prev = {}, None
    for i, c in enumerate(order, 1):
        if per[c]["median"] != prev:
            rank_val, prev = i, per[c]["median"]
        rank[c] = rank_val
    stem = {c: f"{rank[c]:02d}-{slugify(key[c])}" for c in active}

    # ---- clear old outputs, then write
    for d in (ROOT / STORY_DIR, ROOT / JUDGE_DIR, ROOT / "data"):
        shutil.rmtree(d, ignore_errors=True)

    write(ROOT / "brief.md",
          "# The brief\n\nEvery model got this brief, word for word, in a single prompt. It is copied "
          "from the [judge prompt](judge_prompt.md).\n\n" + prompt["brief"]
          + "\n\n[Back to the leaderboard](README.md)\n")

    trait_rows = [[t["n"], t["name"], "Negative (20 = flaw absent)" if t["negative"] else "Positive"] for t in traits]
    write(ROOT / "rubric.md",
          "# The rubric\n\nThe traits are adapted from the rubric used in "
          "[EQ-Bench Creative Writing v3](https://eqbench.com/creative_writing.html). "
          "The text below is copied from the [round-two judge prompt](source/round2/judge_prompt.txt):\n\n"
          + prompt["scale"] + "\n\n" + prompt["neg_note"].replace("*", "\\*", 1) + "\n\n"
          + "\n".join(f"{t['n']}. {t['raw'].replace('*', chr(92) + '*')}" for t in traits)
          + "\n\n## At a glance\n\nTraits 10 to 18 are negative traits: a high score means the flaw is absent.\n\n"
          + md_table(["#", "Trait", "Type"], trait_rows, ["--:", "---", "---"])
          + "\n\n[Back to the leaderboard](README.md)\n")

    write(ROOT / "judge_prompt.md",
          "# Judge prompt\n\n"
          "This is the current judge prompt, with the stories attached. The first judging used a version that said 28 stories; the count was updated as stories were added, and the traits have not changed. "
          "The source file is [source/round2/judge_prompt.txt](source/round2/judge_prompt.txt).\n\n"
          "````text\n" + prompt["text"].rstrip("\n") + "\n````\n\n[Back to the leaderboard](README.md)\n")

    for c in order:
        write(ROOT / STORY_DIR / f"{stem[c]}.txt", stories[c]["full"] + "\n")

    for c in order:
        for j in per[c]["who"]:
            s = data[j]["scores"][c]
            trows = [[t["n"], t["name"], "Negative" if t["negative"] else "", s["traits"][t["n"] - 1]] for t in traits]
            trows.append(["", "**Total**", "", f"**{s['total']} / {MAX_TOTAL}**"])
            others = " · ".join(f"[{o}]({slugify(o)}.md)" for o in per[c]["who"] if o != j)
            page = (f"# {j} on {key[c]}\n\n"
                    + md_table(["", ""], [
                        ["Judge", j],
                        ["Model", f"[{key[c]}](../../{STORY_DIR}/{stem[c]}.txt)"],
                        ["Code", c],
                        ["Total", f"{s['total']} / {MAX_TOTAL}"],
                      ])
                    + "\n\n## Trait scores\n\nEach trait is out of 20. For negative traits, 20 means the flaw is "
                      "absent. See the [rubric](../../rubric.md).\n\n"
                    + md_table(["#", "Trait", "Type", "Score"], trows, ["--:", "---", "---", "--:"])
                    + "\n\n## Commentary\n\n> " + data[j]["notes"][c] + "\n\n"
                    + (f"Other judges on this story: {others}\n\n" if others else "")
                    + f"[Back to the story](../../{STORY_DIR}/{stem[c]}.txt) · "
                      f"[Average scores](../{AVERAGES_FILE}) · [Leaderboard](../../README.md)\n")
            write(ROOT / JUDGE_DIR / stem[c] / f"{slugify(j)}.md", page)

    overall = []
    for c in order:
        cells = [f"[{per[c]['totals'][j]}]({stem[c]}/{slugify(j)}.md)" if j in per[c]["totals"] else "—"
                 for j in judges]
        overall.append([rank[c], f"[{key[c]}](../{STORY_DIR}/{stem[c]}.txt)", stories[c]["words"]] + cells
                       + [fmt(per[c]["median"]), f"{float(per[c]['mean']):.1f}", per[c]["spread"]])
    cat_rows = [[rank[c], f"[{key[c]}](../{STORY_DIR}/{stem[c]}.txt)"]
                + [f"{float(x):.1f}" for x in per[c]["trait_mean"]] + [f"{float(per[c]['mean']):.1f}"]
                for c in order]
    by_judge = []
    for c in order:
        by_judge.append([rank[c], f"[{key[c]}](../{STORY_DIR}/{stem[c]}.txt)"])
    write(ROOT / JUDGE_DIR / AVERAGES_FILE,
          "# Average scores\n\n"
          f"Each judge scored every story it did not write, on 22 traits, each out of 20. A total is out of {MAX_TOTAL}. "
          f"Averages here are means over the judges who scored each story: {n_judges}, or {n_judges - 1} where one of them wrote it. "
          "Ranks in the [leaderboard](../README.md) use the median, not the mean; the mean only orders ties.\n\n"
          "## Overall\n\n"
          "Judge spread is the highest minus the lowest total for that story.\n\n"
          + md_table(["Rank", "Model", "Words"] + judges + ["Median", "Average", "Spread"], overall,
                     ["--:", "---", "--:"] + ["--:"] * n_judges + ["--:", "--:", "--:"])
          + "\n\n## Average by category\n\n"
            "Each category is the average of the judges' scores for that story, out of 20. Higher is better in "
            "every column, including the flaw categories from Meandering to Unearned Transformations.\n\n"
          + md_table(["Rank", "Model"] + [t["name"] for t in traits] + [f"Average total (/{MAX_TOTAL})"],
                     cat_rows, ["--:", "---"] + ["--:"] * (N_TRAITS + 1))
          + "\n\n## Consensus\n\n"
          "One sentence on each story's biggest strength and one on its biggest weakness, synthesized from the "
          f"judges' notes ([source](../source/round2/{CONSENSUS_FILE})). The same table appears in the "
          "[leaderboard](../README.md#consensus).\n\n"
          + md_table(["Rank", "Model", "Consensus (strength \u00b7 weakness)"],
                     [[rank[c], f"[{key[c]}](../{STORY_DIR}/{stem[c]}.txt)", consensus[c]] for c in order],
                     ["--:", "---", "---"])
          + "\n\n[Back to the leaderboard](../README.md)\n")

    write(ROOT / "data" / "scores.csv",
          "judge,model,code,trait_number,trait_name,score\n"
          + "".join(f"{csv_quote(j)},{csv_quote(key[c])},{c},{t['n']},{csv_quote(t['name'])},"
                    f"{data[j]['scores'][c]['traits'][t['n'] - 1]}\n"
                    for c in active for j in per[c]["who"] for t in traits))
    rows = []
    for c in order:
        rows.append([rank[c], key[c], c, stories[c]["words"]]
                    + [per[c]["totals"].get(j, "") for j in judges]
                    + [fmt(per[c]["median"]), f"{float(per[c]['mean']):.1f}", per[c]["spread"]])
    write(ROOT / "data" / "totals.csv",
          "\n".join(",".join(csv_quote(str(x)) for x in r)
                    for r in [["rank", "model", "code", "words"] + judges + ["median", "mean", "spread"]] + rows) + "\n")
    write(ROOT / "data" / "excluded.csv",
          "judge,code,model,reason\n"
          + "".join(f"{csv_quote(j)},{c},{csv_quote(key[c])},"
                    f"{'same model as the writer' if j in SAME_MODEL_AS else 'judge wrote this story'}\n"
                    for j, c in excluded))
    commentary = {j: {key[c]: data[j]["notes"][c] for c in active if j in per[c]["who"]} for j in judges}
    write(ROOT / "data" / "commentary.json", json.dumps(commentary, ensure_ascii=False, indent=2) + "\n")

    lb_header = ["Rank", "Model", "Median total (/440)"] + [t["name"] for t in traits]
    lb_rows = [[rank[c], f"[{key[c]}]({STORY_DIR}/{stem[c]}.txt)", f"**{fmt(per[c]['median'])}**"]
               + [fmt(x) for x in per[c]["trait_median"]] for c in order]
    leaderboard = md_table(lb_header, lb_rows, ["--:", "---", "--:"] + ["--:"] * N_TRAITS)
    consensus_table = md_table(["Rank", "Model", "Consensus (strength \u00b7 weakness)"],
                               [[rank[c], f"[{key[c]}]({STORY_DIR}/{stem[c]}.txt)", consensus[c]] for c in order],
                               ["--:", "---", "---"])

    caveats = ["- **The judges are AI.** They followed the rubric, but they can't tell you whether a story moved a person. "
               "Treat the scores as one reference point.",
               "- **One run per model.** A second run could reorder the table.",
               "- **One brief.** Literary realism with fixed details. Other genres or looser prompts might come out differently."]
    for j, c in excluded:
        if j in SAME_MODEL_AS:
            caveats.insert(0, f"- **{j} is the same model as {SAME_MODEL_AS[j]}, which wrote the {key[c]} story.** "
                              "Its score and notes for that story are not included.")
        else:
            caveats.insert(0, f"- **{j} wrote one of the stories.** Its score and notes for its own story are not included.")
    for name, _, _, use in JUDGES:
        if not use:
            caveats.insert(0, f"- **{name} is not in this version.** Its scores need correcting before they can be used.")
    for c in sorted(LATE & set(active)):
        caveats.insert(0, f"- **{key[c]} was added later.** Each judge scored it on its own, not alongside the other "
                          f"{len(active) - 1} stories. Its text ends mid-sentence, exactly as received.")
    for c in pending:
        caveats.insert(0, f"- **{key[c]} ({c}) is pending.** It is in the stories file and key, but no judge has scored "
                          "it yet, so it is left out of every table until then.")
    big = max(active, key=lambda c: per[c]["spread"])
    caveats.insert(3, f"- **The judges disagreed.** The widest spread is {key[big]}: its totals run from "
                      f"{min(per[big]['totals'].values())} to {max(per[big]['totals'].values())}.")

    readme = ("# One brief, " + WORDS.get(len(active), str(len(active))).capitalize() + " models: a blind short-fiction comparison\n\n"
              f"Each of {len(active)} language models wrote one short story from the same literary brief, in one shot, "
              f"with no edits. {WORDS.get(n_judges, str(n_judges)).capitalize()} judges then scored the stories blind. "
              "Each story has a random code, and no judge knew which model wrote which story. A second comparison, with a reader-ranking prompt, five judges and 31 stories, is in [Creative-Writing-v2](https://github.com/novafields/Creative-Writing-v2).\n\n"
              "## The brief\n\n" + "\n".join("> " + l if l else ">" for l in prompt["brief"].split("\n")) + "\n\n"
              "## Method\n\n"
              f"- **Judges:** {', '.join(judges[:-1])}; {judges[-1]} was added later as the "
              f"{ORDINALS.get(n_judges, str(n_judges) + 'th')} judge.\n"
              "- **Scoring:** each judge scored every story on 22 traits, adapted from "
              "[EQ-Bench Creative Writing v3](https://eqbench.com/creative_writing.html), each out of 20. "
              "A judge never scores its own story.\n"
              "- **Ranking:** each category below is the median of the judges' scores for that story. The total is "
              f"the median of the judges' totals, out of {MAX_TOTAL}. Ties share a rank, ordered by the average. "
              "The judges use different scales, so the median keeps one harsh or generous judge from moving a "
              "story; the average is used only to break ties.\n"
              "- **Consensus:** the table after the leaderboard summarizes the judges' notes per story: one sentence "
              "on the biggest strength, one on the biggest weakness.\n\n"
              "## Leaderboard\n\nClick a model to read its story. Higher is better in every column, including the "
              "flaw categories from Meandering to Unearned Transformations.\n\n"
              + leaderboard + "\n\n"
              "## Consensus\n\nOne sentence on each story's biggest strength and one on its biggest weakness, "
              f"synthesized from the judges' notes ([source](source/round2/{CONSENSUS_FILE})).\n\n"
              + consensus_table + "\n\n"
              "## Caveats\n\n" + "\n".join(caveats) + "\n\n"
              "## Materials\n\n"
              "- [The brief](brief.md) and [the rubric](rubric.md)\n"
              "- [The judge prompt](judge_prompt.md)\n"
              f"- [Stories/]({STORY_DIR}/): each story as a plain text file\n"
              f"- [{JUDGE_DIR}/]({JUDGE_URL}/): one folder per story, with one file per judge\n"
              f"- [Average scores]({JUDGE_URL}/{AVERAGES_FILE}): averages by category and by judge\n"
              "- [data/](data/): scores, totals, notes and the list of excluded judgments\n"
              "- [source/round2/](source/round2/): the raw judge output, the inputs, and the consensus summary\n\n"
              "## License\n\nStories, judge notes and data: [CC BY 4.0](LICENSE-DATA.md). Scripts: [MIT](LICENSE).\n\n## Rebuilding\n\nRun `python3 scripts/build.py`, then `python3 scripts/check_links.py`. "
              "The build stops with an error if a judge's totals don't match its trait scores, or if a note is missing.\n")
    write(ROOT / "README.md", readme)
    print(f"Built {len(active)} stories, {sum(len(per[c]['who']) for c in active)} judgments, "
          f"{n_judges} judges. Excluded self-judgments: {excluded}. Pending: {pending}.")


def csv_quote(s):
    s = str(s)
    return '"' + s.replace('"', '""') + '"' if any(ch in s for ch in ',"\n') else s


if __name__ == "__main__":
    try:
        main()
    except DataError as exc:
        print("Data check failed; nothing was written:\n" + str(exc), file=sys.stderr)
        sys.exit(1)
