"""同一 WikiPali 章节下每对 palimyanmarpitaka 文件的文本包含度，供 upload_plan.py 判断“同章节同版本的重复录入”。

同章节：work/edition_state.json 的 cand 中同一一级章节的 palimyanmarpitaka 文件（不分版本，版本由 upload_plan.py 判断）。
包含度：analysis/doc_overlap.py 的 sig（8-gram 抽样）；A⊂B = |A∩B| / |A|。
输出：reports/pmp_pair_overlap.tsv（文件A、文件B、A⊂B、B⊂A，A < B；同一对只出现一次）
用法：python3 -I analysis/pmp_pair_overlap.py（约 5–10 分钟）
"""
import itertools
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from doc_overlap import sig  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent


def main():
    st = json.loads((ROOT / "work/edition_state.json").read_text(encoding="utf-8"))
    pairs = set()
    for fs in st["cand"].values():
        pm = sorted(f for f in fs if f.startswith("palimyanmarpitaka/"))
        pairs |= set(itertools.combinations(pm, 2))
    cache = {}

    def s(f):
        if f not in cache:
            cache[f] = sig(ROOT / f)[0]
        return cache[f]

    with open(ROOT / "reports/pmp_pair_overlap.tsv", "w", encoding="utf-8") as out:
        out.write("文件A\t文件B\tA⊂B\tB⊂A\n")
        for a, b in sorted(pairs):
            x, y = s(a), s(b)
            i = len(x & y)
            out.write(f"{pathlib.Path(a).stem}\t{pathlib.Path(b).stem}\t{i / max(len(x), 1):.3f}\t{i / max(len(y), 1):.3f}\n")
    print("→ reports/pmp_pair_overlap.tsv", len(pairs))


if __name__ == "__main__":
    main()
