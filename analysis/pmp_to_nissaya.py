"""palimyanmarpitaka 原始 HTML → WikiPali nissaya 格式的 markdown（一行一个词条，段落之间空一行）。

WikiPali nissaya 格式（取自 WikiPali 现有 channel，如 213:20 bhurākrī）：
    ၁၄။
    သော အဟံ= ထိုငါဘုရားသည်။
    ဧဝံ= ဤသို့။
即“巴利= 缅文释义”，段号单独一行。

输入词条：<b>巴利</b>၊ 释义။（绝大多数文件）；少数文件分隔符为 “=” 或 “–”（按文件统计自动识别）。
处理：
  - <h2>/<h3>/<h4> → markdown 标题（## / ### / ####），单独成段；
  - 每个 <p> 为一段；不在 <p> 里、夹在标签之间的裸文本也当作一段（原文有些段落没有 <p>）；被 nissaya 纸本页码（(နိဿယစာအုပ် စာမျက်နှာ N)）或巴利页码（[စာမျက်နှာ-N]）
    从中间切开的段落（前段不以 ။ 结尾、后段不以段号开头）接回去；
  - 页码默认原样保留，写成行内代码 `[စာမျက်နှာ-N]`，不插空行、不切断段落：落在词条行（巴利= 释义）里的原位嵌入该行（前后各一个空格）；
    落在解说文字里的原位断行、单独一行；落在两行之间的单独一行；都不拆词，落在词中间的后移到该词末尾；
    两段之间的页码单独成段；--no-pages 时去掉；
  - 段首段号（၁။、[၁၃၅]）单独一行；
  - 粗体后不跟分隔符、紧接着又是粗体的（如 <b>ဝါ</b>-<b>အဿောသိ ခေါ</b>၊），合并为一个巴利词条；
  - 粗体后跟的是普通文字（解说中的强调）时，不拆词条，写成 **强调文字** 并入上一行；段末孤立粗体也写成 **…**；
  - 释义第一个 ။ 之后、下一个粗体之前的文字：含 ။ / ၊ 或是括号说明的并入上一行释义，
    否则（如未加粗的 သော、引号）作为下一个巴利词条的前缀；
  - 原文自带的星号（脚注记号）写成 \\*；
  - 编者按语 <p class="tp-nsy-note">（မှာထားချက်）保留为普通文字段，其中粗体写成 **…**；按语被页码切开、后半在普通段里的，接成一段按普通段处理。
输出：work/pmp-nissaya/<id>.md（不提交）
用法：python3 -I analysis/pmp_to_nissaya.py [id ...] [--no-pages] [--out 目录] [-j 并行数]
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
# 标题 / 段落到闭合标签为止；原文有漏写闭合标签的（如 attha_ku_06 的 <h3>），遇到下一个 <p> / <h…> 也结束
BLOCK = re.compile(r"<(h[1-6]|p)\b([^>]*)>(.*?)(?:</\1>|(?=<(?:p|h[1-6])\b[^>]*>))|\[စာမျက်နှာ-[၀-၉0-9]+\]", re.S)
BOLD = re.compile(r"<b>(.*?)</b>", re.S)
PAGE_LINE = re.compile(NSY_PAGE.pattern + "|" + PALI_PAGE.pattern)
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


SENT = "\ue000"        # 段内页码占位符（私用区字符，原文不会出现）
MY = re.compile(r"[^\u1000-\u109F]")
MYC = re.compile(r"[^\u1000-\u1049\u104B-\u109F]")   # 定位页码时计数的字符：缅文，不含 ၊（分隔符 ၊ 在输出里换成了“= ”）


def blocks(raw, keep_pages):
    """→ [(kind, text, pages)]，kind ∈ head2..6 / para / note / page。
    para / note 的 text 里每个 SENT 对应 pages 中的一个页码（按出现顺序）。"""
    body = raw[raw.find("<body"):] if "<body" in raw else raw
    out = []
    items, last = [], 0
    for m in BLOCK.finditer(body):                       # 标签之间的裸文本（不在 <p> 里）也是正文，当作一段
        gap = body[last:m.start()]
        if clean(re.sub(r"<(script|style)\b.*?</\1>", "", gap, flags=re.S)).strip():
            items.append(("gap", gap))
        items.append(("m", m))
        last = m.end()
    tail = re.sub(r"<(script|style)\b.*?</\1>", "", body[last:], flags=re.S)
    if clean(tail).strip():
        items.append(("gap", tail))
    for typ, m in items:
        if typ == "gap":
            text = re.sub(r"</?(?:div|span|section|article|main|body|html|center|font)\b[^>]*>", " ", m)
            text = re.sub(r"<(script|style)\b.*?</\1>", "", text, flags=re.S)
            marks = PALI_PAGE.findall(text)
            text = PALI_PAGE.sub(SENT, text)
            if clean(text.replace(SENT, "")).strip():
                out.append(("para", text, marks))
            else:
                out.extend(("page", mk, []) for mk in marks)
            continue
        if m.group(1) is None:
            out.append(("page", m.group(0), []))
            continue
        tag, attrs, inner = m.group(1), m.group(2), m.group(3)
        if tag.startswith("h"):
            t = clean(re.sub(r"</?b>", "", inner)).strip()
            if t:
                out.append((f"head{tag[1]}", t, []))
            continue
        if NSY_PAGE.fullmatch(clean(re.sub(r"</?b>", "", inner)).strip()):
            out.append(("page", NSY_PAGE.search(inner).group(0), []))
            continue
        kind = "note" if "tp-nsy-note" in attrs else "para"
        marks = PALI_PAGE.findall(inner)                  # 段内的巴利页码：原位留占位符
        text = PALI_PAGE.sub(SENT, inner)
        if clean(text.replace(SENT, "")).strip():
            out.append((kind, text, marks))
        else:
            out.extend(("page", mk, []) for mk in marks)
    # 接回被页码切开的段落：中间的页码以占位符留在原位
    merged = []
    for kind, t, pg in out:
        if kind == "para" and merged:
            j = len(merged) - 1
            while j >= 0 and merged[j][0] == "page":
                j -= 1
            prev = merged[j] if j >= 0 else None
            if prev and prev[0] in ("para", "note") and j < len(merged) - 1 \
                    and not re.search(r"။[\s)”’]*$", clean(prev[1].replace(SENT, "")).strip()) \
                    and not PARA_NO.match(clean(t.replace(SENT, ""))):          # 后段以段号开头 = 新段，不接
                between = [x[1] for x in merged[j + 1:]]
                a, b = prev[1].rstrip(), t.lstrip()
                if a.endswith("</b>") and b.startswith("<b>"):
                    text = a[:-4] + SENT * len(between) + b[3:]           # </b><b> → 连成一个粗体
                else:                                                     # 原文两边无空白、都是缅文字、前段是满页正文（≥80 字，不是短标题）：词被页码切开，直接相连
                    word = a == prev[1] and b == t and len(MYC.sub("", a.split(SENT)[-1])) >= 80 \
                        and re.match(r"[\u1000-\u1049\u104C-\u109F]", a[-1:] or " ") \
                        and re.match(r"[\u1000-\u1049\u104C-\u109F]", b[:1] or " ")
                    text = a + SENT * len(between) + ("" if word else " ") + b
                merged[j] = ("para", text, prev[2] + between + pg)
                del merged[j + 1:]
                continue
        merged.append((kind, t, pg))
    if not keep_pages:
        merged = [(k, t.replace(SENT, ""), []) for k, t, _ in merged if k != "page"]
    return merged


def place_pages(lines, text, pages, seps):
    """把段内页码插回段内各行：按缅文字符数（不计 ၊）定位。
    词条行（巴利= 释义）里的页码原位嵌入该行，前后各一个空格；解说行里的页码在原位断行、单独一行。
    都不拆开一个词：落在词中间的页码后移到该词末尾（下一个空白处）；移到行尾的放在该行之后、单独一行。"""
    if not pages:
        return lines
    offs, pos = [], 0
    text = re.sub(r"</b>(\s*)<b>", r"\1", text)
    text = re.sub(r"(</b>\s*)[" + re.escape(seps) + "]", r"\1", text)   # 分隔符在输出里换成了“= ”，不计数
    for part in text.split(SENT)[:-1]:
        pos += len(MYC.sub("", clean(part)))
        offs.append(pos)
    out, k, cum = [], 0, 0
    while k < len(pages) and offs[k] == 0:
        out.append(pages[k])
        k += 1
    for ln in lines:
        n = len(MYC.sub("", ln))
        inside = []                                  # (行内下标, 页码)
        i, c = 0, cum
        while k < len(pages) and offs[k] < cum + n:
            while c < offs[k]:
                c += not MYC.match(ln[i])
                i += 1
            j = i
            while j < len(ln) and not ln[j].isspace() and not (j > 0 and ln[j - 1].isspace()):
                j += 1                               # 不拆词：移到词尾
            inside.append((j, pages[k]))
            k += 1
        tail = [pg for j, pg in inside if not ln[j:].strip()]
        inside = [(j, pg) for j, pg in inside if ln[j:].strip()]
        if "= " in ln:                               # 词条行：嵌入行内
            for j, pg in reversed(inside):
                ln = ln[:j].rstrip() + " " + pg + " " + ln[j:].lstrip()
            out.append(ln)
        else:                                        # 解说行：原位断行
            last = 0
            for j, pg in inside:
                if ln[last:j].strip():
                    out.append(ln[last:j].strip())
                out.append(pg)
                last = j
            out.append(ln[last:].strip())
        out.extend(tail)
        cum += n
        while k < len(pages) and offs[k] <= cum:
            out.append(pages[k])
            k += 1
    out.extend(pages[k:])
    return out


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


def code(pg):
    """页码写成 markdown 行内代码 `…`"""
    return f"`{pg}`"


def convert(fid, keep_pages=True):
    raw = (RAW / f"{fid}.html").read_text(encoding="utf-8")
    seps = separators(raw)
    paras = []
    for kind, t, pages in blocks(raw, keep_pages):
        if kind.startswith("head"):
            paras.append("#" * int(kind[4]) + " " + t)
        elif kind == "page":
            paras.append(code(t))
        elif kind == "note":
            parts = [clean(BOLD.sub(lambda m: emph_keep(m.group(1)), x)) for x in t.split(SENT)]
            for i in range(1, len(parts)):          # 不拆词：页码落在词中间时，把词的后半移到页码前
                if parts[i - 1][-1:].strip() and parts[i][:1].strip():
                    m = re.match(r"\S+", parts[i])
                    parts[i - 1] += m.group(0)
                    parts[i] = parts[i][m.end():]
            parts = [x.strip() for x in parts]
            ls = [parts[0]]
            for pg, x in zip(pages, parts[1:]):
                ls += [code(pg), x]
            paras.append("\n".join(x for x in ls if x))
        else:
            ls = place_pages(entries(t.replace(SENT, ""), seps), t, [code(x) for x in pages], seps)
            if ls:
                paras.append("\n".join(ls))
    return "\n\n".join(p for p in paras if p.strip()) + "\n"


def work(a):
    fid, keep_pages, out = a
    md = convert(fid, keep_pages)
    (out / f"{fid}.md").write_text(md, encoding="utf-8")
    lines = [ln for ln in md.splitlines() if ln.strip() and not PAGE_LINE.fullmatch(ln.strip().strip("`"))]   # 不计单独成行的页码
    eq = sum("= " in ln for ln in lines)
    return fid, len(lines), eq


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ids", nargs="*")
    ap.add_argument("--no-pages", dest="pages", action="store_false", help="去掉页码（默认保留）")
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
