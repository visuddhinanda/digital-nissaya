"""palimyanmarpitaka 基础本（无版本后缀）与同章节带版本标签的本子逐词条对照，确认基础本的版本。

方法：两边都用 NsyMd 的词条行 `巴利= 释义`。取在两边各只出现一次的巴利词（≥ 4 字），按位置取最长单调对应，
对这些词条比较释义（归一化，取前 80 字）：
  释义相同率 = 释义完全相同的比例；
  释义相似度 = difflib 相似度的平均。
同一版本的两份录入，释义大多逐字相同；不同版本即使注同一句巴利，释义措辞也多不同。

两个维度（用户定，2026-12-20）：
  1. 巴利字符一致率：在两边共有的区间把被解释词（巴利，连同补词、位置调整）连成字符串按字符对齐，
     相同字符的比例；大段只一边有的（漏录、重复、省略套语）单独计为缺漏。几乎完全相同 → 同一底本。
  2. 释义：只在巴利词对上的词条上比较释义（相同率、相似度）。词序相同而释义有差别 → 可能是修订本。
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
            out.append((p, g, unicodedata.normalize("NFC", CODE.sub(" ", m.group(1)))))
    return out


def match(a, b):
    """对上的词条位置 [(A 的序号, B 的序号)]：巴利词在两边各只出现一次，且位置单调（最长递增子序列）"""
    ca = collections.Counter(e[0] for e in a)
    cb = collections.Counter(e[0] for e in b)
    pos_b = {e[0]: i for i, e in enumerate(b) if cb[e[0]] == 1}
    pairs = [(i, pos_b[p]) for i, (p, *_) in enumerate(a) if ca[p] == 1 and p in pos_b and len(p) >= 4]
    return lis(pairs)


def lis(pairs):
    """按第二个坐标的最长递增子序列"""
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


SEG_MAX = 4_000_000      # 锚点间一段太长（两侧字符数之积超过此值）就不对齐，不计入
GAP = 30                 # 只一边有、连续 ≥ GAP 个巴利字符的算缺漏（漏录、重复录入、省略套语），不算不一致


def words(es):
    """词条 → 巴利单词序列 [(词, 词条序号)]（按空格切开，分组方式不同不影响）"""
    out = []
    for k, (p, _, raw) in enumerate(es):
        for w in raw.split():
            w = NONMY.sub("", w.replace("၀", "ဝ"))
            if w:
                out.append((w, k))
    return out


def two_dim(a, b):
    """两个维度。→ dict
    巴利：共有区间内（两边各出现一次的词作锚点分段）把被解释词连成字符串，段内按字符对齐（分组、虚词粘连不影响）。
      一致率 = 相同字符 /（相同 + 不同）；只一边有的连续 ≥ GAP 字算缺漏，单独计。
    释义：巴利完全相同（含分组）且两边都对上的词条上，比释义相同率、相似度。"""
    wa, wb = words(a), words(b)
    ca, cb = collections.Counter(w for w, _ in wa), collections.Counter(w for w, _ in wb)
    pos_b = {w: i for i, (w, _) in enumerate(wb) if cb[w] == 1}
    pairs = [(i, pos_b[w]) for i, (w, _) in enumerate(wa) if ca[w] == 1 and w in pos_b and len(w) >= 4]
    m = lis(pairs)
    if len(m) < 2:
        return None
    eq = diff = gap_a = gap_b = na = nb = 0
    ent_pairs = set()
    for (i0, j0), (i1, j1) in zip(m, m[1:]):
        pa, pb = [w for w, _ in wa[i0:i1]], [w for w, _ in wb[j0:j1]]
        sa, sb = "".join(pa), "".join(pb)
        if len(sa) * len(sb) > SEG_MAX:
            continue
        na += len(sa)
        nb += len(sb)
        for tag, x0, x1, y0, y1 in difflib.SequenceMatcher(None, sa, sb, autojunk=False).get_opcodes():
            if tag == "equal":
                eq += x1 - x0
            elif tag == "delete" and x1 - x0 >= GAP:
                gap_a += x1 - x0
            elif tag == "insert" and y1 - y0 >= GAP:
                gap_b += y1 - y0
            else:
                diff += max(x1 - x0, y1 - y0)
        for tag, x0, x1, y0, y1 in difflib.SequenceMatcher(None, pa, pb, autojunk=False).get_opcodes():
            if tag == "equal":
                for k in range(x1 - x0):
                    ent_pairs.add((wa[i0 + x0 + k][1], wb[j0 + y0 + k][1]))
    gs = gn = 0
    gsim = 0.0
    for i, j in ent_pairs:
        if a[i][0] != b[j][0]:
            continue                                   # 分组不同的词条不比释义
        g, h = a[i][1][:80], b[j][1][:80]
        if not g or not h:
            continue
        gn += 1
        if g == h:
            gs += 1
            gsim += 1
        else:
            gsim += difflib.SequenceMatcher(None, g, h, autojunk=False).ratio()
    if not na or not nb:
        return None
    return dict(na=na, nb=nb, pali=eq / max(eq + diff, 1), gap_a=gap_a / na, gap_b=gap_b / nb, gloss_n=gn, gloss_same=gs / gn if gn else 0, gloss_sim=gsim / gn if gn else 0)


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
        out.write("基础本\t现有版本\t现有依据\t对照本子\t对照标签\t基础本词条\t对上词条\t对上比例\t释义相同率\t释义相似度\t反向相同率\t8字包含度(基础本⊂对照/对照⊂基础本)\t"
                  "共有区间巴利字符(基础本/对照)\t巴利字符一致率\t缺漏(只基础本有)\t缺漏(只对照有)\t"
                  "比释义的词条\t释义相同率(巴利对上)\t释义相似度(巴利对上)\n")
        for a in bases:
            cache.clear()                                    # 只有约 3 GB 内存：每个基础本处理完就清缓存
            sheets = sorted(b for b in part[a] if "edition_of" in books.get(b, {}))
            for b in sheets:
                na, n, same, sim = compare(E(a), E(b))
                _, _, same2, _ = compare(E(b), E(a))
                x, y = part[a][b]
                t = two_dim(E(a), E(b))
                td = (f"{t['na']}/{t['nb']}\t{t['pali']:.3f}\t{t['gap_a']:.3f}\t{t['gap_b']:.3f}\t"
                      f"{t['gloss_n']}\t{t['gloss_same']:.3f}\t{t['gloss_sim']:.3f}" if t else "\t" * 6)
                out.write(f"{a}\t{et[a]['版本名称（罗马）']}\t{et[a]['版本依据']}\t{b}\t{label.get(b, '')}\t{na}\t{n}\t{n / max(na, 1):.3f}\t"
                          f"{same:.3f}\t{sim:.3f}\t{same2:.3f}\t{x:.2f}/{y:.2f}\t{td}\n")
                out.flush()
                print(a, b, label.get(b, ""), f"{n / max(na, 1):.2f} {same:.2f} {sim:.2f} {same2:.2f}", file=sys.stderr)


if __name__ == "__main__":
    main()
