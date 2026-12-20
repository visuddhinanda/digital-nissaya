"""palimyanmarpitaka 基础本（无版本后缀）与同章节带版本标签的本子逐词条对照，确认基础本的版本。

方法：两边都用 NsyMd 的词条行 `巴利= 释义`。取在两边各只出现一次的巴利词（≥ 4 字），按位置取最长单调对应，
对这些词条比较释义（归一化，取前 80 字）：
  释义相同率 = 释义完全相同的比例；
  释义相似度 = difflib 相似度的平均。
同一版本的两份录入，释义大多逐字相同；不同版本即使注同一句巴利，释义措辞也多不同。
阈值用已有确证的基础本（截图确认、网站标签）校准，见 reports/base_vs_sheet.md。
输入：palimyanmarpitaka/NsyMd/*.md、nissaya_downloads.json、nissaya_editions.json、edition_table.tsv、reports/pmp_pair_overlap.tsv
输出：reports/base_vs_sheet.tsv（每对一行）
用法：python3 -I analysis/base_vs_sheet.py
"""
import bisect
import collections
import csv
import difflib
import json
import pathlib
import re
import sys
import unicodedata

ROOT = pathlib.Path(__file__).resolve().parent.parent
MD = ROOT / "palimyanmarpitaka/NsyMd"
CODE = re.compile(r"`[^`]*`")
NONMY = re.compile(r"[^က-႟]")


def norm(s):
    s = unicodedata.normalize("NFC", CODE.sub("", s)).replace("၀", "ဝ")
    return NONMY.sub("", s).rstrip("။၊")


def entries(fid):
    out = []
    for ln in (MD / f"{fid}.md").read_text(encoding="utf-8").split("\n"):
        m = re.match(r"^(.+?)=(?: (.*)|$)", ln.strip())
        if not m:
            continue
        p, g = norm(m.group(1)), norm(m.group(2) or "")
        if p:
            out.append((p, g))
    return out


def match(a, b):
    """对上的词条位置 [(A 的序号, B 的序号)]：巴利词在两边各只出现一次，且位置单调（最长递增子序列）"""
    ca = collections.Counter(p for p, _ in a)
    cb = collections.Counter(p for p, _ in b)
    pos_b = {p: i for i, (p, _) in enumerate(b) if cb[p] == 1}
    pairs = [(i, pos_b[p]) for i, (p, _) in enumerate(a) if ca[p] == 1 and p in pos_b and len(p) >= 4]
    tails, idx, prev = [], [], [None] * len(pairs)
    for k, (_, j) in enumerate(pairs):
        q = bisect.bisect_left(tails, j)
        if q == len(tails):
            tails.append(j)
            idx.append(k)
        else:
            tails[q] = j
            idx[q] = k
        prev[k] = idx[q - 1] if q else None
    keep, k = [], idx[-1] if idx else None
    while k is not None:
        keep.append(pairs[k])
        k = prev[k]
    return keep[::-1]


def compare(a, b):
    """→ (A 的词条数, 对上的词条数, 释义相同率, 释义相似度)"""
    same, sim, n = 0, 0.0, 0
    for i, j in match(a, b):
        g, h = a[i][1][:80], b[j][1][:80]
        if not g or not h:
            continue
        n += 1
        if g == h:
            same += 1
            sim += 1
        else:
            sim += difflib.SequenceMatcher(None, g, h, autojunk=False).ratio()
    return len(a), n, (same / n if n else 0), (sim / n if n else 0)


def main():
    books = {x["id"]: x for x in json.loads((ROOT / "palimyanmarpitaka/nissaya_downloads.json").read_text(encoding="utf-8"))["books"]}
    ed = json.loads((ROOT / "palimyanmarpitaka/nissaya_editions.json").read_text(encoding="utf-8"))
    label = {e["file"]: e.get("label", "") for v in ed.values() for e in v}
    et = {r["文件名"][4:-5]: r for r in csv.DictReader(open(ROOT / "palimyanmarpitaka/edition_table.tsv", encoding="utf-8"), delimiter="\t")}
    part = collections.defaultdict(dict)
    for r in csv.DictReader(open(ROOT / "reports/pmp_pair_overlap.tsv", encoding="utf-8"), delimiter="\t"):
        a, b = r["文件A"], r["文件B"]
        part[a][b] = (float(r["A⊂B"]), float(r["B⊂A"]))
        part[b][a] = (float(r["B⊂A"]), float(r["A⊂B"]))
    bases = sorted(i for i in books if "edition_of" not in books[i])
    cache = {}

    def E(f):
        if f not in cache:
            cache[f] = entries(f)
        return cache[f]

    with open(ROOT / "reports/base_vs_sheet.tsv", "w", encoding="utf-8") as out:
        out.write("基础本\t现有版本\t现有依据\t对照本子\t对照标签\t基础本词条\t对上词条\t对上比例\t释义相同率\t释义相似度\t反向相同率\t8字包含度(基础本⊂对照/对照⊂基础本)\n")
        for a in bases:
            cache.clear()                                    # 只有约 3 GB 内存：每个基础本处理完就清缓存
            sheets = sorted(b for b in part[a] if "edition_of" in books.get(b, {}))
            for b in sheets:
                na, n, same, sim = compare(E(a), E(b))
                _, _, same2, _ = compare(E(b), E(a))
                x, y = part[a][b]
                out.write(f"{a}\t{et[a]['版本名称（罗马）']}\t{et[a]['版本依据']}\t{b}\t{label.get(b, '')}\t{na}\t{n}\t{n / max(na, 1):.3f}\t"
                          f"{same:.3f}\t{sim:.3f}\t{same2:.3f}\t{x:.2f}/{y:.2f}\n")
                out.flush()
                print(a, b, label.get(b, ""), f"{n / max(na, 1):.2f} {same:.2f} {sim:.2f} {same2:.2f}", file=sys.stderr)


if __name__ == "__main__":
    main()
