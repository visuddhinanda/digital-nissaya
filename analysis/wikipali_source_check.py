"""WikiPali 缅文 nissaya 与 palimyanmarpitaka 带版本本子是否同源（同一次录入），还是同一版本的不同录入。

思路：同一印本的两次独立录入，逐字会有零散差异；同一次录入的复制，逐字几乎一致。
     所以对 WikiPali 每段样本，在候选文件里找到对应位置，算逐字一致率（与 bio_pmp_diff 同类的轻度归一化，
     保留声调、元音符号，只统一 ါ/ာ、去掉页码标记、数字和标点），再比较：
       WikiPali vs 带版本本子（录入 B）  与  WikiPali vs 同版本的基础本 / bio（录入 A）。
     一致率接近 1 且明显高于另一份录入的，判为与该文件同源。
样本：work/wikipali/progress_chapters.json 的子章节 summary（约 250 字），按 (channel, 一级章节) 归组；
     候选文件：work/edition_state.json 中该章节的全部 bio / palimyanmarpitaka 文件。
输出：reports/wikipali_source_check.tsv（每组 × 每个文件：样本段数、一致率中位数、≥0.98 的段落比例）
用法：python3 -I analysis/edition_inventory.py && python3 -I analysis/wikipali_source_check.py
"""
import bisect
import collections
import difflib
import json
import pathlib
import re
import statistics
import sys
import unicodedata

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from match_screenshots import PAGE_RES, ROOT, load_corpus_text  # noqa: E402

MIN_LEN = 120          # 样本段归一化后最短长度
ANCHOR = 12
MIN_PROGRESS = 0.02
ZERO_AS_WA = re.compile(r"(?<![၀-၉])၀(?![၀-၉])")
KEEP = re.compile(r"[^က-ဿၐ-႟]")


def norm(t):
    t = unicodedata.normalize("NFC", re.sub(r"<[^>]+>", " ", t))
    for _, rx in PAGE_RES:   # 页码标记不是正文
        t = rx.sub(" ", t)
    t = ZERO_AS_WA.sub("ဝ", t).replace("ါ", "ာ")
    return KEEP.sub("", re.sub(r"[၀-၉]", "", t))


def identity(s, text):
    """s 在 text 中对应位置的逐字一致率（匹配字数 / len(s)）；找不到返回 None"""
    best = None
    for off in range(0, len(s) - ANCHOR, max((len(s) - ANCHOR) // 6, 1)):
        p = text.find(s[off:off + ANCHOR])
        if p < 0:
            continue
        w = text[max(0, p - off - 60): p - off + len(s) + 60]
        m = sum(b.size for b in difflib.SequenceMatcher(None, s, w, autojunk=False).get_matching_blocks())
        r = m / len(s)
        best = r if best is None else max(best, r)
        if best > 0.995:
            break
    return best


def main():
    st = json.loads((ROOT / "work/edition_state.json").read_text(encoding="utf-8"))
    prog = {(c, e): (n, p) for c, e, n, p in st["prog"]}
    label = {(c, e): v for c, e, v in st["chan_label"]}
    books = json.loads((ROOT / "work/wikipali/books.json").read_text(encoding="utf-8"))
    tops = collections.defaultdict(list)
    for b in books:
        tops[b["book"]].append(b["paragraph"])
    for v in tops.values():
        v.sort()
    groups = collections.defaultdict(list)
    for x in json.loads((ROOT / "work/wikipali/progress_chapters.json").read_text(encoding="utf-8")):
        t = tops.get(x["book"])
        if not t or not x["summary"]:
            continue
        ent = f"{x['book']}:{t[max(bisect.bisect_right(t, x['para']) - 1, 0)]}"
        s = norm(x["summary"])
        if len(s) >= MIN_LEN and (x["channel_id"], ent) in prog and prog[(x["channel_id"], ent)][1] >= MIN_PROGRESS:
            groups[(x["channel_id"], ent)].append(s)
    cache = {}
    out = []
    for (c, ent), samples in sorted(groups.items(), key=lambda kv: tuple(map(int, kv[0][1].split(":")))):
        for f, (v, _) in st["cand"].get(ent, {}).items():
            if f not in cache:
                cache[f] = norm(load_corpus_text(ROOT / f))
            ids = [r for r in (identity(s, cache[f]) for s in samples) if r is not None]
            if len(ids) < 3:
                continue
            out.append([ent, prog[(c, ent)][0], round(prog[(c, ent)][1], 2), label.get((c, ent), ""), f.split("/")[-1], v,
                        len(samples), len(ids), round(statistics.median(ids), 3), round(sum(r >= 0.98 for r in ids) / len(ids), 2)])
        print("done", ent, prog[(c, ent)][0], file=sys.stderr)
    with open(ROOT / "reports/wikipali_source_check.tsv", "w", encoding="utf-8") as f:
        f.write("book:para\tchannel名\t完成度\tchannel推断版本\t文件\t文件版本\t样本段数\t找到对应段数\t一致率中位数\t一致率≥0.98比例\n")
        for r in out:
            f.write("\t".join(map(str, r)) + "\n")


if __name__ == "__main__":
    main()
