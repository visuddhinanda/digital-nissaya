"""核对 work/pmp-nissaya/<id>.md 与 palimyanmarpitaka/raw/<id>.html 内容是否一致。

比较两边的缅文字符序列（U+1000–U+109F，含缅文数字，不含 ၊；页码标记单独比）：
HTML 取 <body> 内全部文字（去标签，unescape，NFC；粗体后的词条分隔符 ၊ / = / – 去掉，md 里换成了“= ”），md 取全文。页码标记单独比（个数、顺序）；去掉页码后两边序列完全相同 = 无丢字、无增字、顺序不变。
页码位置：md 里的页码不拆词，可能比原文晚，最多晚到它前面那个词的开头（容许落后 = 前一个词的字数）。
不同的文件列出第一处差异的上下文。
用法：python3 -I analysis/pmp_md_check.py [id ...]
"""
import multiprocessing
import html
import pathlib
import re
import sys
import unicodedata

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from pmp_to_nissaya import NSY_PAGE, PALI_PAGE, separators  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
MY = re.compile(r"[^\u1000-\u1049\u104B-\u109F]")   # 不比 ၊（U+104A）：词条分隔符在 md 里换成了“= ”；原文标签有错时无法分辨哪个 ၊ 是分隔符
PAGE = re.compile(NSY_PAGE.pattern + "|" + PALI_PAGE.pattern)   # 两种页码标记


def html_seq(p):
    raw = p.read_text(encoding="utf-8")
    body = raw[raw.find("<body"):] if "<body" in raw else raw
    body = re.sub(r"<(script|style)\b.*?</\1>", "", body, flags=re.S)
    seps = separators(raw)
    body = re.sub(r"</b>(\s*)<b>", r"\1", body)
    body = re.sub(r"(</b>\s*)[" + re.escape(seps) + "]", r"\1", body)   # 词条分隔符 → md 的“= ”
    return split_pages(html.unescape(re.sub(r"<[^>]+>", " ", body)))


def md_seq(p):
    return split_pages(p.read_text(encoding="utf-8"), lines=True)


def split_pages(t, lines=False):
    """→ (页码列表, 各页码前的字数, 去掉页码后的缅文字符序列[, 各页码可容许的落后字数])
    lines=True（md）：可容许落后 = 页码前那个词的字数（页码落在词中间时移到了词尾）。"""
    t = unicodedata.normalize("NFC", re.sub(r"[ \xa0]+", " ", t))
    pages, offs, slack, seq, pos, last = [], [], [], [], 0, 0
    for m in PAGE.finditer(t):
        seg = MY.sub("", t[last:m.start()])
        seq.append(seg)
        pos += len(seg)
        pages.append(m.group(0))
        offs.append(pos)
        if lines:                               # 页码前最近一个词（跳过其他页码）
            prev = PAGE.sub(" ", t[max(0, m.start() - 3000):m.start()]).replace("`", " ").split()
            slack.append(len(MY.sub("", prev[-1])) if prev else 0)
        last = m.end()
    seq.append(MY.sub("", t[last:]))
    return pages, offs, "".join(seq), slack


def check(fid):
    pa, oa, a, _ = html_seq(ROOT / f"palimyanmarpitaka/raw/{fid}.html")
    pb, ob, b, sl = md_seq(ROOT / f"work/pmp-nissaya/{fid}.md")
    msg = []
    if pa != pb:
        msg.append(f"页码不一致：html {len(pa)} 个 / md {len(pb)} 个")
    elif a == b:
        bad_pos = [(pg, x, y, z) for pg, x, y, z in zip(pa, oa, ob, sl) if not 0 <= y - x <= z]
        if bad_pos:
            pg, x, y, z = bad_pos[0]
            msg.append(f"页码位置不对 {len(bad_pos)} 处，如 {pg}：原文前 {x} 字，md 前 {y} 字（容许落后 {z}）")
    if a != b:
        i = next((k for k in range(min(len(a), len(b))) if a[k] != b[k]), min(len(a), len(b)))
        msg.append(f"正文不一致：html {len(a)} 字 / md {len(b)} 字，首处不同位置 {i}：html {a[max(0, i - 30):i + 30]!r} / md {b[max(0, i - 30):i + 30]!r}")
    ok = pa == pb and a == b
    lag = max((y - x for x, y in zip(oa, ob)), default=0) if ok else None
    exact = sum(x == y for x, y in zip(oa, ob)) if ok else 0
    far = [(pg, y - x) for pg, x, y in zip(pa, oa, ob) if y - x > 100] if ok else []
    return fid, msg, len(pa), lag, exact, far


def main():
    ids = sys.argv[1:] or sorted(p.stem for p in (ROOT / "palimyanmarpitaka/raw").glob("*.html"))
    with multiprocessing.Pool(8) as pool:
        res = pool.map(check, ids)
    bad = [r for r in res if r[1]]
    for fid, msg, *_ in bad:
        print(fid, *msg, sep="\t")
    lags = [r[3] for r in res if r[3] is not None]
    tot, exact = sum(r[2] for r in res), sum(r[4] for r in res)
    far = sorted(((r[0],) + x for r in res for x in r[5]), key=lambda z: -z[2])
    print(f"核对 {len(ids)} 个文件：完全一致 {len(ids) - len(bad)} 个，有问题 {len(bad)} 个；页码共 {tot} 个，"
          f"位置与原文完全相同 {exact} 个（{exact / max(tot, 1):.2%}），其余后移到所在词的末尾；"
          f"落后超过 100 字的 {len(far)} 个，最多 {max(lags, default=0)} 字")
    for f, pg, d in far[:10]:
        print(f"  落后 {d} 字：{f} {pg}")


if __name__ == "__main__":
    main()
