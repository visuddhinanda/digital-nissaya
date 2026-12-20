"""用 LLM 复核 palimyanmarpitaka 基础本的版本：把基础本与各候选版本本子在同一处的逐词释义并排给 LLM 看，判断是否同一版本。

候选：reports/base_vs_sheet.tsv 中该基础本对照过的本子，每个版本标签取对上词条最多的一个（分册各算各的标签时按归并后的版本名）。
样本：用 base_vs_sheet.match 的单调锚点，在基础本里均匀取 SAMPLES 处，每处取锚点前后共 WIN 个词条，对照本取对应位置同样多的词条。
LLM（claude -p，Sonnet，只输出 JSON）对每个候选给：same / different / unsure、理由；最后给结论版本。
输出：reports/base_edition_llm.tsv（基础本、候选、文本比对的释义相同率、LLM 判断、理由），中间结果 work/base_edition_llm/<基础本>.json
用法：python3 -I analysis/base_edition_llm.py [基础本 ...] [-j 3]
"""
import argparse
import collections
import csv
import json
import pathlib
import re
import subprocess
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from base_vs_sheet import entries, match  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
WORK = ROOT / "work/base_edition_llm"
SAMPLES = 6
WIN = 8

PROMPT = """You are checking which printed edition a Burmese nissaya (word-by-word Pāli gloss) belongs to.

Different editions (by different sayadaws / monasteries) gloss the same Pāli differently: different Burmese wording, word grouping, added explanations.
Two transcriptions of the SAME edition share the same glossing: most entries have the same or nearly the same Burmese, the same explanations in the same places.
They can still differ systematically, because the labelled transcriptions were editorially revised when typed in: abbreviated endings completed (`၍` → `ဖြစ်၍`), a word replaced by a synonym or fuller form (`ကပ်၏` → `ချဉ်းကပ်၏`, `နေကုန်၏` vs `ထိုင်နေကုန်၏`), Pāli readings adjusted to the Chaṭṭhasaṅgāyana text, modern spelling, an explanation shortened or dropped, typos, missing/extra lines.
Such scattered revisions do NOT make a different edition. Call it "different" only when the glossing is independent: in most aligned entries the Burmese is worded differently (not just one word changed), word grouping and added explanations differ throughout.
Known calibration: confirmed same-edition pairs in this corpus have 0.40–0.85 identical-gloss share; confirmed different editions have 0.00–0.25.

Below, text X is an unlabelled transcription. For each candidate edition you see the same {n} passages from X and from a labelled transcription of that candidate, aligned at the same Pāli word (format: `Pāli= Burmese gloss`).
The identical-gloss share is measured over all aligned entries of the whole text, so it is more reliable than a few passages; use the passages to see whether differences are scattered revisions or independent glossing.

{cands}

For each candidate answer "same" (X is this edition), "different", or "unsure", with a one-sentence reason citing concrete gloss differences or agreements. Then give "edition": the candidate label X belongs to, or null if none."""

SCHEMA = {"type": "object", "properties": {
    "candidates": {"type": "array", "items": {"type": "object", "properties": {
        "label": {"type": "string"}, "verdict": {"type": "string", "enum": ["same", "different", "unsure"]},
        "reason": {"type": "string"}}, "required": ["label", "verdict", "reason"], "additionalProperties": False}},
    "edition": {"type": ["string", "null"]}}, "required": ["candidates", "edition"], "additionalProperties": False}


def norm_label(v):
    v = re.sub(r"\s*\([^)]*\)$", "", v.strip())
    v = re.sub(r"မူ$", "", v).strip()
    return re.sub(r"^ဘာဋီ$", "ဘာသာဋီကာ", v)


def show(es, i0, i1):
    return "\n".join(f"{p}= {g}" for p, g, *_ in es[max(0, i0):i1])


def ask(prompt):
    cmd = ["claude", "-p", "--model", "sonnet", "--tools", "", "--output-format", "json", "--no-session-persistence",
           "--setting-sources", "", "--strict-mcp-config", "--json-schema", json.dumps(SCHEMA),
           "--system-prompt", "You are a careful philologist of Burmese nissaya literature. Answer with JSON only."]
    r = subprocess.run(cmd, input=prompt, capture_output=True, text=True, timeout=900)
    if r.returncode:
        raise RuntimeError(r.stderr.strip()[-300:])
    env = json.loads(r.stdout)
    return env.get("structured_output"), env.get("total_cost_usd")


def one(base, rows):
    out = WORK / f"{base}.json"
    if out.exists():
        return json.loads(out.read_text(encoding="utf-8"))
    best = {}
    for r in rows:                                     # 每个版本取对上词条最多的本子
        k = norm_label(r["对照标签"])
        if k not in best or int(r["对上词条"]) > int(best[k]["对上词条"]):
            best[k] = r
    A = entries(base)
    blocks, info = [], []
    for k, r in best.items():
        B = entries(r["对照本子"])
        m = match(A, B)
        if len(m) < SAMPLES:
            info.append(dict(label=k, sheet=r["对照本子"], same=float(r["释义相同率"]), anchors=len(m), skipped=True))
            continue
        step = len(m) // (SAMPLES + 1)
        ps = []
        for t in range(1, SAMPLES + 1):
            i, j = m[t * step]
            ps.append(f"-- passage {t}\nX:\n{show(A, i - WIN // 2, i + WIN // 2)}\n{k}:\n{show(B, j - WIN // 2, j + WIN // 2)}")
        blocks.append(f"=== Candidate \"{k}\" (file {r['对照本子']}; identical-gloss share {float(r['释义相同率']):.2f} over {r['对上词条']} aligned entries)\n"
                      + "\n".join(ps))
        info.append(dict(label=k, sheet=r["对照本子"], same=float(r["释义相同率"]), anchors=len(m)))
    res = dict(base=base, cands=info)
    if blocks:
        ans, cost = ask(PROMPT.format(n=SAMPLES, cands="\n\n".join(blocks)))
        res.update(answer=ans, cost=cost)
    WORK.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("bases", nargs="*")
    ap.add_argument("-j", "--jobs", type=int, default=3)
    a = ap.parse_args()
    rows = collections.defaultdict(list)
    cur = {}
    for r in csv.DictReader(open(ROOT / "reports/base_vs_sheet.tsv", encoding="utf-8"), delimiter="\t"):
        rows[r["基础本"]].append(r)
        cur[r["基础本"]] = (r["现有版本"], r["现有依据"])
    todo = a.bases or sorted(rows)
    import concurrent.futures as cf
    with cf.ThreadPoolExecutor(a.jobs) as ex:
        res = list(ex.map(lambda b: one(b, rows[b]), todo))
    with open(ROOT / "reports/base_edition_llm.tsv", "w", encoding="utf-8") as f:
        f.write("基础本\t现有版本\t现有依据\t候选版本\t对照本子\t释义相同率\tLLM判断\t理由\tLLM结论版本\n")
        for r in sorted((json.loads(p.read_text(encoding="utf-8")) for p in WORK.glob("*.json")), key=lambda r: r["base"]):
            ans = r.get("answer") or {}
            v = {c["label"]: c for c in ans.get("candidates", [])}
            for c in r["cands"]:
                x = v.get(c["label"], {})
                f.write(f"{r['base']}\t{cur.get(r['base'], ('', ''))[0]}\t{cur.get(r['base'], ('', ''))[1]}\t{c['label']}\t{c['sheet']}\t"
                        f"{c['same']:.3f}\t{'锚点太少' if c.get('skipped') else x.get('verdict', '')}\t{x.get('reason', '')}\t{ans.get('edition') or ''}\n")
    cost = sum((json.loads(p.read_text(encoding="utf-8")).get("cost") or 0) for p in WORK.glob("*.json"))
    print(f"→ reports/base_edition_llm.tsv；{len(res)} 个基础本，LLM 费用合计 ${cost:.2f}")


if __name__ == "__main__":
    main()
