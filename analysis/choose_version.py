"""bio 与 palimyanmarpitaka 基础本重复的书：逐书给出取哪一版的建议。

依据：
  1. 有同版本第三份录入作见证本的书（reports/bio_vs_pmp_witness.tsv）：比较“bio 错”与“pmp 错”
     （其他 + 编码类；正字法 ါ/ာ 不计）。比值 ≥ 1.5 取错得少的一方，否则视为相当。
  2. 无见证本的书：默认取 palimyanmarpitaka（有见证本的 57 对中 53 对它更好，且无 Zawgyi 转换残留），
     除非人工核实发现 palimyanmarpitaka 有系统性错误（SYSTEMATIC）。
  3. 大段漏文：一方独有的 >200 字段落（见证本可查时按见证本，否则按 reports/bio_vs_pmp_quality.tsv），
     提示用另一方补。
输出：reports/bio_vs_pmp_choice.tsv、work/report_tables/choice.md
用法：python3 -I analysis/choose_version.py
"""
import csv
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent

# 人工核实的系统性问题（上下文见报告 5.6）
SYSTEMATIC = {
    "131": ("bio", "palimyanmarpitaka 被改写：系统性增加 ဖြစ်、ထို့、ဤ、ဆိုအပ်、သို့မဟုတ် 等说明性词（见证本与 bio 均无）"),
    "138": ("bio", "palimyanmarpitaka 系统性错字：ဟ→တ 4,608 处（如 နဟိ→နတိ）、တ→ဘ 837 处"),
    "141": ("bio", "palimyanmarpitaka 系统性错字：ဣတိ ဝိဿဇ္ဇနာ→ပိဿဇ္ဇနာ 2,658 处（双论问答套语）"),
}


def tsv(p):
    return list(csv.DictReader(open(ROOT / p, encoding="utf-8"), delimiter="\t"))


def main():
    d = json.loads((ROOT / "palimyanmarpitaka/nissaya_downloads.json").read_text(encoding="utf-8"))
    title = {b["id"]: b["title"] for b in d["books"]}
    final = {x["文本"]: x["版本"] for x in tsv("reports/text_edition_final.tsv")}
    wit = {x["bio"]: x for x in tsv("reports/bio_vs_pmp_witness.tsv") if x["bio"] != "合计"}
    rows = []
    for q in tsv("reports/bio_vs_pmp_quality.tsv"):
        bio, base = q["bio"], q["pmp"]
        t = title.get(base) or base.split("/")[-1].replace(".md", "")
        ver = final.get(base) or final.get("bio:" + bio, "")
        w = wit.get(bio)
        if w:
            be = int(w["其他_bio错"]) + int(w["编码_bio错"])
            pe = int(w["其他_pmp错"]) + int(w["编码_pmp错"])
            ratio = round(be / max(pe, 1), 2)
            choice = "palimyanmarpitaka" if be >= 1.5 * pe else ("bio" if pe >= 1.5 * be else "均可")
            evid = f"见证本投票：bio 错 {be}，pmp 错 {pe}"
            bio_gap, pmp_gap = int(w["大段_bio漏"]), int(w["大段_pmp漏"])
            gap = (f"bio 缺 {bio_gap} 段" if bio_gap else "") + ("；" if bio_gap and pmp_gap else "") + (f"pmp 缺 {pmp_gap} 段" if pmp_gap else "")
        else:
            be = pe = ratio = ""
            choice, evid = "palimyanmarpitaka", "无见证本，按总体结论"
            bg, pg = int(q["pmp独有大块字数"]), int(q["bio独有大块字数"])
            gap = (f"bio 缺约 {bg} 字" if bg else "") + ("；" if bg and pg else "") + (f"pmp 缺约 {pg} 字" if pg else "")
        if bio in SYSTEMATIC:
            choice, why = SYSTEMATIC[bio]
            evid = (evid + "；" if evid else "") + why
        rows.append([bio, base.split("/")[-1], t, ver, be, pe, ratio, choice, gap, evid])
    with open(ROOT / "reports/bio_vs_pmp_choice.tsv", "w", encoding="utf-8") as f:
        f.write("bio\tpalimyanmarpitaka\t典籍\t版本\tbio错\tpmp错\tbio错/pmp错\t建议取\t大段漏文（用另一方补）\t依据\n")
        for r in rows:
            f.write("\t".join(map(str, r)) + "\n")
    head = ["bio", "palimyanmarpitaka", "典籍（缅）", "bio 错", "pmp 错", "建议取", "大段漏文（用另一方补）", "依据"]
    out = ["| " + " | ".join(head) + " |", "|" + "|".join("-" for _ in head) + "|"]
    for r in rows:
        out.append("| " + " | ".join(str(c).replace("|", "/") for c in [r[0], r[1], r[2], r[4], r[5], f"**{r[7]}**" if r[7] == "bio" else r[7], r[8], r[9]]) + " |")
    (ROOT / "work/report_tables").mkdir(parents=True, exist_ok=True)
    (ROOT / "work/report_tables/choice.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    from collections import Counter
    print(Counter(r[7] for r in rows))


if __name__ == "__main__":
    main()
