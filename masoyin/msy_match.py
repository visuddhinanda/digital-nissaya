"""用 Masoyin（msy）扫描 PDF 前 3 页的 OCR 文本，给版本未定的 bio / palimyanmarpitaka 文本补版本名。

输入：masoyin/msy-ocr/<类别>/<名>_p1..3.txt（masoyin/msy_ocr.sh）、reports/msy_catalog.tsv（版本名）、
     reports/text_edition_final.tsv（当前版本结论）
方法：与 match_screenshots.py 相同——OCR 文本取 6 字片段，在每个语料文件里按约 2 页的局部窗口计分
     （命中片段数 / OCR 片段数）。对每个 PDF：
       top   = 它在全部语料上的最高得分
       相对得分 = 它在某文本上的得分 / top
     某文本版本未定（未知或“X?”）且有 PDF 对它：相对得分 ≥ REL 且绝对得分 ≥ ABS，
     则建议该文本的版本 = 该 PDF 在 msy 书目中的版本名。
     msy 书目里没写版本名的 PDF 只列出，不作建议。
输出：reports/msy_match.tsv（每个 PDF 的前 5 个匹配）、reports/msy_edition_suggest.tsv（补版本建议）
用法：python3 -I masoyin/msy_match.py
"""
import collections
import csv
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "analysis"))
from match_screenshots import ROOT, corpus_files, load_corpus_text, norm_chars, norm_with_pages, page_at  # noqa: E402

N = 6
BIN = 2500
MIN_HITS = 8
REL, ABS = 0.6, 0.12


def text_id(src, rel):
    """语料文件 → text_edition_final 中的键（基础本 id / bio:NNN），其他返回 None"""
    stem = pathlib.Path(rel).stem
    if src == "bio":
        return "bio:" + stem
    if src == "pmp":
        return stem
    return None


def main():
    cat = {r["文件名"][:-4]: r for r in csv.DictReader(open(ROOT / "reports/msy_catalog.tsv", encoding="utf-8"), delimiter="\t")}
    final = {x["文本"]: x["版本"] for x in csv.DictReader(open(ROOT / "reports/text_edition_final.tsv", encoding="utf-8"), delimiter="\t")}
    owner, total = collections.defaultdict(set), {}
    for k in cat:
        txt = "".join((ROOT / "masoyin/msy-ocr" / f"{k}_p{i}.txt").read_text(encoding="utf-8")
                      for i in (1, 2, 3) if (ROOT / "masoyin/msy-ocr" / f"{k}_p{i}.txt").exists())
        if not txt:
            continue
        s = norm_chars(txt)
        sh = {s[i:i + N] for i in range(len(s) - N + 1)}
        total[k] = len(sh)
        for g in sh:
            owner[g].add(k)
    if not total:
        print("masoyin/msy-ocr/ 下没有 OCR 结果：先运行 masoyin/msy_download.py 和 masoyin/msy_ocr.sh")
        return
    common = {g for g, o in owner.items() if len(o) > 15}
    for g in common:
        del owner[g]
    print(f"PDF {len(total)}，片段 {len(owner)}", file=sys.stderr)

    best = collections.defaultdict(list)
    for src, path in corpus_files():
        s, pages = norm_with_pages(load_corpus_text(path))
        bins = collections.defaultdict(lambda: collections.defaultdict(set))
        get = owner.get
        for i in range(len(s) - N + 1):
            o = get(s[i:i + N])
            if o:
                g = s[i:i + N]
                for k in o:
                    bins[k][i // BIN].add(g)
        rel = str(path.relative_to(ROOT))
        for k, bk in bins.items():
            n, b = max(((len(gs | bk.get(b + 1, set())), b) for b, gs in bk.items()), default=(0, 0))
            if n >= MIN_HITS:
                best[k].append((round(n / total[k], 3), src, rel, page_at(pages, b * BIN + BIN // 2)))
        print("done", rel, file=sys.stderr)

    with open(ROOT / "reports/msy_match.tsv", "w", encoding="utf-8") as f:
        f.write("msy文件\t书名\t版本名\t名次\t来源\t文件\t得分\t命中处页码\n")
        for k in sorted(total):
            for r, (sc, src, rel, pg) in enumerate(sorted(best[k], reverse=True)[:5], 1):
                f.write(f"{k}\t{cat[k]['书名']}\t{cat[k]['版本名']}\t{r}\t{src}\t{rel}\t{sc}\t{pg}\n")

    sug = []
    for k, lst in best.items():
        if not lst:
            continue
        top = max(sc for sc, *_ in lst)
        for sc, src, rel, pg in lst:
            tid = text_id(src, rel)
            if not tid or tid not in final:
                continue
            cur = final[tid]
            if cur != "未知" and not cur.endswith("?"):
                continue
            if sc >= ABS and sc / top >= REL:
                sug.append([tid, cur, cat[k]["版本名"] or "（msy 未标版本）", k, round(sc / top, 2), sc, pg])
    with open(ROOT / "reports/msy_edition_suggest.tsv", "w", encoding="utf-8") as f:
        f.write("文本\t当前版本\t建议版本\tmsy文件\t相对得分\t绝对得分\t命中处页码\n")
        for r in sorted(sug, key=lambda r: (r[0], -r[4])):
            f.write("\t".join(map(str, r)) + "\n")
    print(f"建议 {len(sug)} 条，涉及文本 {len({r[0] for r in sug})} 个")


if __name__ == "__main__":
    main()
