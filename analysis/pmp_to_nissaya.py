"""palimyanmarpitaka 原始 HTML → WikiPali nissaya 格式的 markdown（一行一个词条，段落之间空一行）。

WikiPali nissaya 格式（取自 WikiPali 现有 channel，如 213:20 bhurākrī）：
    ၁၄။
    သော အဟံ= ထိုငါဘုရားသည်။
    ဧဝံ= ဤသို့။
即“巴利= 缅文释义”，段号单独一行。

输入词条：<b>巴利</b>၊ 释义။（绝大多数文件）；少数文件分隔符为 “=” 或 “–”（按文件统计自动识别）。
处理：
  - <h2>/<h3>/<h4> → markdown 标题（## / ### / ####），单独成段；
  - 每个 <p> 为一段；被 nissaya 纸本页码（(နိဿယစာအုပ် စာမျက်နှာ N)）或巴利页码（[စာမျက်နှာ-N]）
    从中间切开的段落（前段不以 ။ 结尾、后段不以段号开头）接回去；页码默认去掉，--pages 时以单独一行 <!-- … --> 保留；
  - 段首段号（၁။、[၁၃၅]）单独一行；
  - 粗体后不跟分隔符、紧接着又是粗体的（如 <b>ဝါ</b>-<b>အဿောသိ ခေါ</b>၊），合并为一个巴利词条；
  - 粗体后跟的是普通文字（解说中的强调）时，不拆词条，写成 **强调文字** 并入上一行；段末孤立粗体也写成 **…**；
  - 释义第一个 ။ 之后、下一个粗体之前的文字：含 ။ / ၊ 或是括号说明的并入上一行释义，
    否则（如未加粗的 သော、引号）作为下一个巴利词条的前缀；
  - 原文自带的星号（脚注记号）写成 \\*；
  - 编者按语 <p class="tp-nsy-note">（မှာထားချက်）保留为普通文字段，其中粗体写成 **…**；按语被页码切开、后半在普通段里的，接成一段按普通段处理。
输出：work/pmp-nissaya/<id>.md（不提交）
用法：python3 -I analysis/pmp_to_nissaya.py [id ...] [--pages] [--out 目录] [-j 并行数]
     不给 id 时转换 palimyanmarpitaka/raw/ 下全部文件。
"""
import argparse
import collections
import html
import multiprocessing
import pathlib
import re
import unicodedata

ROOT = pathlib.Path(__file__).resolve().parent.parent
RAW = ROOT / "palimyanmarpitaka/raw"

NSY_PAGE = re.compile(r"\(နိဿယစာအုပ် စာမျက်နှာ\s*[၀-၉0-9]+\)")
PALI_PAGE = re.compile(r"\[စာမျက်နှာ-[၀-၉0-9]+\]")
BLOCK = re.compile(r"<(h[1-6]|p)\b([^>]*)>(.*?)</\1>|\[စာမျက်နှာ-[၀-၉0-9]+\]", re.S)
BOLD = re.compile(r"<b>(.*?)</b>", re.S)
PARA_NO = re.compile(r"^\s*((?:[၀-၉]+(?:[-–][၀-၉]+)?\s*။)|\[[၀-၉0-9]+\])\s*")
OPENERS = re.compile(r"[\s(“‘\[«]+$")
CLOSERS = re.compile(r"^[\s)”’\]»၊။,]+")


def clean(s):
    """去掉标签、书签符、多余空白"""
    s = re.sub(r"<span[^>]*>🔖</span>|🔖", "", s)
    s = re.sub(r"<br\s*/?>", " ", s)
    s = html.unescape(re.sub(r"<[^>]+>|<[A-Za-z/][^>]*$", "", s))   # 调用前已按 <b> 切分；剩下的是不成对的 <b>、残缺标签
    s = s.replace("*", "\\*")    # 原文的星号（脚注记号）转义，免得与 **粗体** 混淆
    return re.sub(r"\s+", " ", unicodedata.normalize("NFC", s.replace("\xa0", " ")))


def emph(b):
    """粗体 → markdown **…**（星号贴字，空白放外面）"""
    b = b.strip()
    return f"**{b}**" if b else ""


def emph_keep(inner):
    """<b> 内部 → **…**，内部首尾空白移到星号外"""
    m = re.match(r"(\s*)(.*?)(\s*)$", inner, re.S)
    return m.group(1) + emph(m.group(2)) + m.group(3)


def separators(raw):
    """本文件的词条分隔符：၊ 和 = 总是认；– 只在它是主要分隔符时认"""
    c = collections.Counter(m.group(1) for m in re.finditer(r"</b>\s?([၊=–])", raw))
    seps = "၊="
    if c["–"] > c["၊"]:
        seps += "–"
    return seps


def blocks(raw, keep_pages):
    """→ [(kind, text)]，kind ∈ head2..6 / para / note / page"""
    body = raw[raw.find("<body"):] if "<body" in raw else raw
    out = []
    for m in BLOCK.finditer(body):
        if m.group(1) is None:
            out.append(("page", m.group(0)))
            continue
        tag, attrs, inner = m.group(1), m.group(2), m.group(3)
        if tag.startswith("h"):
            t = clean(re.sub(r"</?b>", "", inner)).strip()
            if t:
                out.append((f"head{tag[1]}", t))
            continue
        if NSY_PAGE.fullmatch(clean(re.sub(r"</?b>", "", inner)).strip()):
            out.append(("page", NSY_PAGE.search(inner).group(0)))
            continue
        # 段内的巴利页码
        parts = PALI_PAGE.split(inner)
        marks = PALI_PAGE.findall(inner)
        kind = "note" if "tp-nsy-note" in attrs else "para"
        for i, part in enumerate(parts):
            if i:
                out.append(("page", marks[i - 1]))
            if clean(part).strip():
                out.append((kind, part))
    # 接回被页码切开的段落
    merged = []
    for kind, t in out:
        if kind == "para" and merged:
            j = len(merged) - 1
            while j >= 0 and merged[j][0] == "page":
                j -= 1
            prev = merged[j] if j >= 0 else None
            if prev and prev[0] in ("para", "note") and j < len(merged) - 1 \
                    and not re.search(r"။[\s)”’]*$", clean(prev[1]).strip()) \
                    and not PARA_NO.match(clean(t)):          # 后段以段号开头 = 新段，不接
                pages = [p for _, p in merged[j + 1:]]
                joint = "" if prev[1].rstrip().endswith("</b>") and t.lstrip().startswith("<b>") else " "
                text = prev[1].rstrip() + joint + t.lstrip()
                if joint == "":
                    text = prev[1].rstrip()[:-4] + t.lstrip()[3:]   # </b><b> → 连成一个粗体
                merged[j] = ("para", text)
                del merged[j + 1:]
                if keep_pages:
                    merged.extend(("page", p) for p in pages)   # 页码放在合并段之后
                continue
        merged.append((kind, t))
    return [(k, t) for k, t in merged if keep_pages or k != "page"]


def entries(inner, seps):
    """一段 HTML → 若干行"""
    inner = re.sub(r"</b>(\s*)<b>", r"\1", inner)
    pieces = BOLD.split(inner)          # [文字, 粗体, 文字, 粗体, 文字 …]
    texts = [clean(x) for x in pieces[0::2]]
    bolds = [clean(x).strip() for x in pieces[1::2]]
    lines, prefix = [], ""

    def add_plain(s):
        s = s.strip()
        if not s:
            return
        m = PARA_NO.match(s)
        if m:
            lines.append(m.group(1).strip())
            s = s[m.end():].strip()
        if s:
            return s
        return ""

    def attach(s):
        """把文字并入上一行；没有上一行时单独成行"""
        s = s.strip()
        if not s:
            return
        if lines and not PARA_NO.fullmatch(lines[-1]):
            lines[-1] = (lines[-1] + ("" if CLOSERS.match(s) else " ") + s).strip()
        else:
            lines.append(s)

    lead = add_plain(texts[0])
    if lead:
        if "။" in lead:
            lines.append(lead)
        else:
            prefix = lead if OPENERS.fullmatch(lead) else lead + " "
    for i, b in enumerate(bolds):
        t = texts[i + 1]
        st = t.lstrip()
        if st and st[0] in seps:
            gloss = st[1:].strip()
            k = gloss.find("။")
            rest = ""
            if k >= 0:
                gloss, rest = gloss[:k + 1], gloss[k + 1:]
            m = OPENERS.search(gloss)
            carry = ""
            if m and m.group(0).strip():
                carry, gloss = m.group(0).strip(), gloss[:m.start()]
            lines.append(f"{(prefix + b).strip()}= {gloss.strip()}")
            prefix = ""
            rest = rest.strip()
            if rest:
                m = PARA_NO.match(rest)
                if m and not rest[m.end():].strip():
                    lines.append(m.group(1).strip())
                elif "။" in rest or "၊" in rest or CLOSERS.match(rest) or re.fullmatch(r"\(.*\)", rest):
                    m2 = OPENERS.search(rest)
                    if m2 and m2.group(0).strip():
                        carry = m2.group(0).strip() + carry
                        rest = rest[:m2.start()]
                    attach(rest)
                elif OPENERS.fullmatch(rest):
                    prefix = rest                         # 只剩开括号 / 开引号
                else:
                    prefix = rest + " "
            if carry:
                prefix = carry + prefix
        elif not st.strip(" -–") and i + 1 < len(bolds):
            prefix += b + st.strip()              # ဝါ-<b>…</b>：与下一个粗体合并
        elif i + 1 == len(bolds) and not st.strip():
            lines.append((prefix + emph(b)).strip())   # 段末孤立粗体（标题等）
            prefix = ""
        else:
            attach(prefix + emph(b) + t)           # 解说中的强调：不拆词条，保留粗体
            prefix = ""
    if prefix.strip():
        attach(prefix)
    return [ln for ln in lines if ln.strip()]


def convert(fid, keep_pages=False):
    raw = (RAW / f"{fid}.html").read_text(encoding="utf-8")
    seps = separators(raw)
    paras = []
    for kind, t in blocks(raw, keep_pages):
        if kind.startswith("head"):
            paras.append("#" * int(kind[4]) + " " + t)
        elif kind == "page":
            paras.append(f"<!-- {t} -->")
        elif kind == "note":
            paras.append(clean(BOLD.sub(lambda m: emph_keep(m.group(1)), t)).strip())
        else:
            ls = entries(t, seps)
            if ls:
                paras.append("\n".join(ls))
    return "\n\n".join(p for p in paras if p.strip()) + "\n"


def work(a):
    fid, keep_pages, out = a
    md = convert(fid, keep_pages)
    (out / f"{fid}.md").write_text(md, encoding="utf-8")
    lines = [ln for ln in md.splitlines() if ln.strip()]
    eq = sum("= " in ln for ln in lines)
    return fid, len(lines), eq


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ids", nargs="*")
    ap.add_argument("--pages", action="store_true", help="保留页码（单独一行 <!-- … -->）")
    ap.add_argument("--out", default=str(ROOT / "work/pmp-nissaya"))
    ap.add_argument("-j", type=int, default=4)
    a = ap.parse_args()
    out = pathlib.Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    ids = a.ids or sorted(p.stem for p in RAW.glob("*.html"))
    with multiprocessing.Pool(a.j) as pool:
        res = pool.map(work, [(i, a.pages, out) for i in ids])
    tot = sum(n for _, n, _ in res)
    eq = sum(e for _, _, e in res)
    for fid, n, e in res:
        if n and e / n < 0.8:
            print(f"注意 {fid}：{n} 行中词条行只有 {e}（{e / n:.0%}）")
    print(f"转换 {len(res)} 个文件 → {out}；共 {tot} 行，其中词条行（巴利= 释义）{eq}（{eq / max(tot, 1):.1%}）")


if __name__ == "__main__":
    main()
