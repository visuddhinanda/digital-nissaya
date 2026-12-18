"""palimyanmarpitaka/、bio/ 各生成一张文件清单：序号、文件名、书名（罗马）、版本名称（罗马）、版本依据、依据说明。

版本名称：去掉卷号（(ပ)、(ဒု)、(ဒု-ဒု) 等），罗马化用 analysis/catalog_roman.py。
版本依据（版本名是怎么来的）：
  网站标签          palimyanmarpitaka 带版本的本子，网站给的版本标签（与 nissaya-app 截图核对 112/114 一致）
  截图确认          与 nissaya-app 扫描本封面截图的文字匹配上
  文本比对推测      与已知版本的本子做全文 / 释文 / 20 字片段比对推测
  文本比对推测（相近，未确认）  比对结果与某版本相近，但不足以判为同一版本，版本名后加“?”
  未知              没有找到版本证据
bio 的文件没有版本标签，版本都是先经文本比对认定与 palimyanmarpitaka 某基础本同文（包含度约 0.95），
再沿用该基础本的版本结论；依据说明中写明“同基础本 X”。
书名：palimyanmarpitaka 用网站题名（去掉版本名，保留册次）；bio 依次用：同文基础本的题名 >
     包含度 ≥ NEAR_TITLE 的最相近 palimyanmarpitaka 本子的题名 > 文件开头的题记行 > 文件首行（后两者原样罗马化，未校）。
输入：reports/palimyanmarpitaka_catalog.tsv、reports/text_edition_final.tsv、reports/bio_vs_pmp.tsv、reports/edition_map.tsv
输出：palimyanmarpitaka/edition_table.tsv、bio/edition_table.tsv
用法：python3 -I analysis/file_edition_tables.py
"""
import csv
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from catalog_roman import roman  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
VOL = re.compile(r"\s*\((?:ပ|ဒု|တ|စ|စတု|ပဉ္စ|ဆ|သတ္တ|မ|ပထမတွဲ|ဒုတိယတွဲ)(?:-(?:ပ|ဒု|တ|စ))?\)")
NEAR_TITLE = 0.4      # bio 与最相近 palimyanmarpitaka 本子的包含度达到此值才借用其题名
TITLE_WORD = re.compile(r"နိဿယ|နိသျ|အဋ္ဌကထာ|ဋီကာ|ပါဠိ|ဇာတ်|ဇာတက|နိပါတ်")
HEAD = ["序号", "文件名", "书名（罗马）", "版本名称（罗马）", "版本依据", "依据说明"]


def tsv(p):
    return list(csv.DictReader(open(ROOT / p, encoding="utf-8"), delimiter="\t"))


def ed_name(v):
    """版本名去卷号后罗马化；“?”保留在末尾"""
    q = v.endswith("?")
    v = VOL.sub("", v.rstrip("?")).strip()
    return roman(v) + ("?" if q else "")


def basis_kind(ver, why):
    if ver == "未知" or not ver:
        return "未知"
    if ver.endswith("?"):
        return "文本比对推测（相近，未确认）"
    if "截图确认" in why:
        return "截图确认"
    return "文本比对推测"


def heading(p):
    """bio 文件开头 15 行里第一条像书名的题记（去掉录入标记、页码、礼敬文）"""
    for ln in p.read_text(encoding="utf-8").splitlines()[:15]:
        ln = re.sub(r"[+_]?ဝ[၀-၉]\+*|_ဝ[၀-၉]|[၀-၉]+\+\+|\(နှာ-[၀-၉]+\)|နှာ-[၀-၉]+", " ", ln)
        ln = re.sub(r"\s+", " ", ln).strip(" ၊။")
        if ln and TITLE_WORD.search(ln) and len(ln) <= 60 and not ln.startswith("နမော"):
            return ln
    return ""


def write(path, rows):
    with open(ROOT / path, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(HEAD)
        for i, r in enumerate(rows, 1):
            w.writerow([i] + r)
    kinds = {}
    for r in rows:
        kinds[r[3]] = kinds.get(r[3], 0) + 1
    print(path, len(rows), kinds)


def main():
    cat = {r["id"]: r for r in tsv("reports/palimyanmarpitaka_catalog.tsv")}
    final = {r["文本"]: r for r in tsv("reports/text_edition_final.tsv")}

    def title(fid):
        r = cat[fid]
        t = r["题名"]
        lab = r["版本标签"]
        if lab and t.endswith(f"({lab})"):
            t = t[:-len(lab) - 2].strip()
        return roman(t)

    # palimyanmarpitaka
    rows = []
    for fid, r in cat.items():                         # 与 palimyanmarpitaka_catalog.tsv 同序
        lab, f = r["版本标签"], final.get(fid)
        if lab not in ("", "မူလနိဿယ"):
            note = lab + (f"；文本比对结论 {f['版本']}（{f['依据']}）" if f and f["版本"] != lab else "")
            rows.append([f"raw/{fid}.html", title(fid), ed_name(lab), "网站标签", note])
        elif f:
            rows.append([f"raw/{fid}.html", title(fid), ed_name(f["版本"]) if f["版本"] != "未知" else "未知",
                         basis_kind(f["版本"], f["依据"]), f"基础本（网站未标版本）；{f['依据']}"])
        else:
            rows.append([f"raw/{fid}.html", title(fid), "未知", "未知", "网站未标版本，无版本结论"])
    write("palimyanmarpitaka/edition_table.tsv", rows)

    # bio
    best = {}
    for x in tsv("reports/bio_vs_pmp.tsv"):
        if x["名次"] == "1" and x["目标"].startswith("pmp/"):
            best[x["bio"]] = (x["目标"][4:], min(float(x["bio⊂目标"]), float(x["目标⊂bio"])))
    first_line = {r["id"]: r["题名"].strip() for r in tsv("reports/edition_map.tsv") if r["来源"] == "bio"}
    rows = []
    for p in sorted((ROOT / "bio/NsyUni").glob("*.txt")):
        n = p.stem
        f = final.get(f"bio:{n}", {"版本": "", "依据": ""})
        m = re.search(r"同基础本 (\S+?)：", f["依据"])
        base = m.group(1) if m else None
        if base and base in cat:
            t = title(base)
        elif n in best and best[n][0] in cat and best[n][1] >= NEAR_TITLE:
            t = title(best[n][0]) + f"（最相近 {best[n][0]}，包含度 {best[n][1]:.2f}）"
        else:
            h = heading(p)
            t = roman(h) + "（文件题记）" if h else roman(first_line.get(n, "")) + "（文件首行）"
        ver = f["版本"]
        rows.append([f"NsyUni/{n}.txt", t, ed_name(ver) if ver and ver != "未知" else "未知",
                     basis_kind(ver, f["依据"]), f["依据"] or "无版本结论"])
    write("bio/edition_table.tsv", rows)


if __name__ == "__main__":
    main()
