"""每个 bio 文件被同章节全部 palimyanmarpitaka 文件（合起来）包含的程度，供 upload_plan.py 判断 bio 是否“与 pmp 几乎相同”。

同章节：work/edition_state.json 的 cand 中，与该 bio 文件在同一 WikiPali 一级章节的全部 palimyanmarpitaka 文件（不分版本）。
包含度：bio 的 8-gram 抽样（analysis/doc_overlap.py 的 sig）落在这些文件 8-gram 并集中的比例。
输出：reports/bio_vs_pmp_union.tsv（bio、同章节 pmp 文件数、包含度、文件列表）
用法：python3 -I analysis/bio_pmp_union.py（约 5 分钟）
"""
import collections
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from doc_overlap import sig  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent


def main():
    st = json.loads((ROOT / "work/edition_state.json").read_text(encoding="utf-8"))
    need = collections.defaultdict(set)
    for fs in st["cand"].values():
        pm = {f for f in fs if f.startswith("palimyanmarpitaka/")}
        for f in fs:
            if f.startswith("bio/"):
                need[f] |= pm
    cache = {}

    def s(f):
        if f not in cache:
            cache[f] = sig(ROOT / f)[0]
        return cache[f]

    with open(ROOT / "reports/bio_vs_pmp_union.tsv", "w", encoding="utf-8") as out:
        out.write("bio\tpmp文件数\tbio⊂pmp并集\tpmp文件\n")
        for b in sorted(need):
            a = s(b)
            u = set().union(*(s(p) for p in need[b])) if need[b] else set()
            v = len(a & u) / max(len(a), 1)
            names = "、".join(sorted(pathlib.Path(p).stem for p in need[b]))
            out.write(f"{pathlib.Path(b).stem}\t{len(need[b])}\t{v:.3f}\t{names}\n")
    print("→ reports/bio_vs_pmp_union.tsv", len(need))


if __name__ == "__main__":
    main()
