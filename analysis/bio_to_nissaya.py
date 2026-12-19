"""bio/NsyUni/*.txt → WikiPali nissaya 格式的 markdown（与 analysis/pmp_to_nissaya.py 的输出格式相同）。

格式：一行一个词条 `巴利= 释义။`，段号单独一行，段落之间空一行；页码写成行内代码，
落在行内的（含词中间）原位嵌入、两边各一个空格，落在两行之间的单独一行；原文 * ` 转义为 \\* \\`。

一、转码修正（NsyUni 是旧转换器从 NsyData 的 Zawgyi 转来的，留有系统性错误）。
   NsyData 与 NsyUni 逐行对应，两边的 ဉ/ဥ/ဦ、ဿ、ဩ、ဣ、ဧ 逐个对应（172,784 行全部对得上），据此：
  - 删去转换器插在 ဉ 前的空格（Zawgyi ၪ 被转成“空格+ဉ”：ပ ဉ္စ → ပဉ္စ）；Zawgyi 原文这里本来有空格的保留；
  - 原文 ေ 写在 ဿ ဩ ဥ ဣ ဧ 之前的（Zawgyi 视觉顺序），转换器没有调序：တိေဿာ → တိဿော、ဒေဿတုံ → ဒဿေတုံ、
    ေဩာ် → ဩော်；原文 ေ 属于前一个辅音的（ေဝႆ → ဝေဿ，如 ဝေဿန္တရ）不动；
  不依赖对照的：
  - ႖（Zawgyi 的 ္တွ，转换器漏转）→ ္တွ；ႍ（Zawgyi 的 kinzi+ံ）→ င်္…ံ；ႋ（kinzi+ိ）→ င်္…ိ，已转过的重复 ႋ 删去；
  - 删 RLM（U+200F），不换行空格、制表符换成空格；် ့ 的顺序统一为 ့်；
  - 数字里误打的 ဝ（၁ဝဝ）→ ၀，只改段号、页码、数字标记里的。
  错字、重复符号等录入错误不改。

二、录入标记
  - (နှာ-N)：巴利页码，保留；
  - ဝ၃၅+ဝ၃၆+、၁ဝဝ+၁ဝ၁+、ဝ၇၅= 之类数字标记：录入底本的换页处（常把一个词切成两行），保留原样作页码；
  - +ဝN … _ဝN：排版代码，去掉；ဝ၄、ဝ၅ 所在、不含词条的行作 ## 标题；
  - % 单独一行：分隔记号，去掉；
  - 行尾停在词中间（以缅文字母结尾、行内有词条）的行，与下一行直接相连，不补空格。

三、词条
  - 分隔符：~（多数文件）；有的文件或段落用“巴利- 释义”，按段统计：“- ”多于 ~ 的段以“- ”为分隔符
    （ဝါ- “或”除外），段内的 ~ 当作 ၊；“=”也认（数字标记里的除外）；
  - 巴利词 = 分隔符前、上一个 ၊ / ။ 之后的文字；没有 ၊ 时段首取整段，否则取最后一个空格之后；
  - “巴利词”带缅文才有的符号（း ့，或不属于 kinzi 的 ်）的，是录入时把 ~ 当 ၊ 用了（မဟာသမုဒ္ဒရာသို့~），改作 ၊；
  - 释义末尾的 ၊（含 ၊၊）写成 ။；段首段号 ၁၊ 写成 ၁။ 单独一行；
  - 不含 ၊ / ။、以 ~ 结尾的行是偈颂（~ 为句读），~ 换成 ၊，末尾换成 ။，作普通文字行；
  - 巴利词为空的 ~（如 အတ္ထကား၊ ~ မဟေသိနော~）去掉。

输出：bio/NsyMd/<编号>.md
用法：python3 -I analysis/bio_to_nissaya.py [编号 ...] [--check] [-j 并行数]
     --check：核对 md 与修正后的文本：缅文字符（不计 ၊ ။ 空白）逐字相同，页码个数与顺序相同。
"""
import argparse
import multiprocessing
import pathlib
import re
import unicodedata

ROOT = pathlib.Path(__file__).resolve().parent.parent
UNI = ROOT / "bio/NsyUni"
ZAW = ROOT / "bio/NsyData"
OUT = ROOT / "bio/NsyMd"

LETTER = "က-ဿ၌-႟"                 # 缅文字母、符号（不含数字和 ၊ ။）
UK = {"ဉ": "N", "ဥ": "N", "ဦ": "N", "ဿ": "S", "ဩ": "O", "ဪ": "O", "ဣ": "I", "ဧ": "E"}
ZK = {"ဉ": "N", "ၪ": "N", "ဥ": "N", "ႆ": "S", "ဩ": "O", "ဣ": "I", "ဧ": "E"}
INDEP = "ဿဩဥဣဧ"
CONS = "က-အဿ"
MED = "ျ-ှ"

SENT = ""                                       # 页码占位符
DIG = "[ဝ၀-၉]*[၀-၉][ဝ၀-၉]*"
NUMMARK = re.compile(rf"(?<![{LETTER}])[+_]*(?:{DIG}[+=×]+ ?)+(?:{DIG}(?![{LETTER}]))?(?:\+*)")
PAGE = re.compile(r"\(နှာ-[ဝ၀-၉]+\)")
CODE = re.compile(r"[+_][ဝ၀][၀-၉ဝ](?![၀-၉]*\+)")
HEADCODE = re.compile(r"[+_][ဝ၀][၄၅](?![၀-၉]*\+)")
PARA_NO = re.compile(r"^\s*([ဝ၀-၉]*[၀-၉][ဝ၀-၉]*)\s*[၊။](?![၊။])\s*")
MYC = re.compile(rf"[^{LETTER}၀-၉]")                  # 核对时比较的字符


# ---------- 一、转码修正 ----------

def fix_aligned(u, z):
    """按 Zawgyi 原文修正一行：ဉ 前多插的空格、写在独立字母前的 ေ"""
    zi = [(i, ZK[c]) for i, c in enumerate(z) if c in ZK]
    ui = [(i, UK[c]) for i, c in enumerate(u) if c in UK]
    if [k for _, k in zi] != [k for _, k in ui]:
        return u
    out, last = [], 0
    for (p, _), (q, _) in zip(ui, zi):
        zprev = z[q - 1] if q else ""
        seg = u[last:p]
        if seg.endswith(" ") and zprev and not zprev.isspace():          # 转换器多插的空格
            seg = seg.rstrip(" ")
        ch = u[p]
        if zprev == "ေ" and ch in INDEP and seg.endswith("ေ"):   # ေ 应在独立字母之后
            out.append(seg[:-1] + ch + "ေ")
        else:
            out.append(seg + ch)
        last = p + 1
    out.append(u[last:])
    return "".join(out)


def fix_line(u):
    u = u.replace("‏", "").replace("\xa0", " ").replace("\t", " ")
    u = u.replace("႖", "္တွ")                       # ႖ = ္တွ
    u = re.sub(rf"([{CONS}])([{MED}]*)ႍ", "င်္\\1\\2ံ", u)          # ႍ = kinzi + ံ
    u = re.sub(r"(င်္[က-အ][ျ-ှ]*ိ)ႋ", r"\1", u)  # 已转过的重复 ႋ
    u = re.sub(rf"([{CONS}])([{MED}]*)ႋ", "င်္\\1\\2ိ", u)          # ႋ = kinzi + ိ
    u = u.replace("့်", "့်")
    return u


def digits(s):
    return s.replace("ဝ", "၀")


def fixed_lines(n):
    U = (UNI / f"{n}.txt").read_text(encoding="utf-8").split("\n")
    Z = (ZAW / f"{n}.txt").read_text(encoding="utf-8").split("\n")
    if len(U) == len(Z):
        U = [fix_aligned(u, z) for u, z in zip(U, Z)]
    return [unicodedata.normalize("NFC", fix_line(u)) for u in U]


# ---------- 二、标记、段落 ----------

DASH = re.compile(rf"(?<=[{LETTER}{SENT}])\s*-\s+")          # “巴利- 释义”式分隔符（ဝါ- “或”除外，见 entries）
HAS_SEP = re.compile(rf"~|[{LETTER}]\s*[-=] ")


def take_marks(ln, pages):
    """页码、数字标记 → 占位符（原文记入 pages）；排版代码去掉"""
    def page(m):
        pages.append(digits(m.group(0)).strip())
        return SENT
    ln = PAGE.sub(page, ln)
    ln = NUMMARK.sub(lambda m: page(m) if re.search("[+=×]", m.group(0)) else m.group(0), ln)
    return ln


def paragraphs(lines):
    """→ [(kind, text, pages)]，kind ∈ head / para"""
    out = []
    cur, cur_pages, cur_join = None, [], False

    def flush():
        nonlocal cur, cur_pages
        if cur is not None and (cur.replace(SENT, "").strip() or cur_pages):
            out.append(("para", cur, cur_pages))
        cur, cur_pages = None, []

    for raw in lines:
        if raw.strip() == "%" or not raw.strip():
            if not raw.strip():
                flush()
            continue
        pages = []
        ln = take_marks(raw, pages)
        head = HEADCODE.search(ln) and not HAS_SEP.search(ln.replace(SENT, ""))
        ln = CODE.sub(" ", ln)
        ln = re.sub(r" {2,}", " ", ln)
        body = ln.replace(SENT, "").strip()
        if head and body:
            flush()
            out.append(("head", body, pages))
            continue
        if cur is not None and cur_join and not PARA_NO.match(body):
            word = cur_join == "word" and not ln[:1].isspace()
            cur += ("" if word else " ") + ln.strip(" ")     # 上一行停在词中间：直接相连；停在分隔符后：补空格
            cur_pages += pages
        else:
            flush()
            cur, cur_pages = ln.strip(" "), pages
        t = cur.replace(SENT, "").rstrip()
        cur_join = HAS_SEP.search(t) and ("word" if re.search(rf"[{LETTER}]$", t) else
                                          "sep" if re.search(r"[~=-]$", t) else False)
    flush()
    return out


# ---------- 三、词条 ----------

BURMESE = re.compile("[\u1037\u1038]|\u103A(?!\u1039)")       # 缅文才有的符号（kinzi 的 ် 除外）：带这些的不是巴利词


def _dashes(t):
    return [m for m in DASH.finditer(t) if not re.search(r"(^|[\s၊။,])ဝါ$", t[:m.start()])]


def pali_of(seg, first):
    """分隔符前的巴利词：上一个 ၊ / ။ 之后；没有时，段首取整段，否则取最后一个空格之后"""
    k = max(seg.rfind("၊"), seg.rfind("။"))
    if k >= 0:
        return seg[k + 1:]
    if first:
        return seg
    return seg.rstrip()[seg.rstrip().rfind(" ") + 1:]


def entries(text):
    """一段文字（含占位符）→ 若干行"""
    lines = []
    t = text
    pre = re.match(rf"^[\s{SENT}]*", t).group(0)                       # 段号前可能有页码
    rest = t[len(pre):]
    m = PARA_NO.match(rest)
    if m and not re.match(r"\s*[-–]", rest[m.end():]):
        lines.append(pre.strip())
        lines.append(digits(m.group(1)) + "။")
        t = rest[m.end():]
    dash_mode = len(_dashes(t)) > t.count("~")
    if dash_mode:                                  # 本段以“-”为分隔符；~ 当作词条结束（同 ၊）
        t = re.sub(r"\s*~\s*", "၊ ", t)
    elif "~" in t and not re.search("[၊။]", t.replace(SENT, "")):   # 偈颂：~ 是句读
        v = re.sub(r"\s*~\s*$", "။", t.strip())
        lines.append(re.sub(r"\s*~\s*", "၊ ", v))
        return [x for x in lines if x.strip()]
    for _ in range(20):                            # 去掉巴利词为空的分隔符；“巴利词”是缅文的，是录入时把 ~ 当 ၊ 用了
        seps = _dashes(t) if dash_mode else list(re.finditer(r"\s*~\s*", t))
        seps = sorted(seps + list(re.finditer(rf"(?<=[{LETTER}{SENT}])\s*=\s+", t)), key=lambda m: m.start())
        keep, fake, prev_end = [], [], 0
        for m in seps:
            if m.start() < prev_end:
                continue
            cand = pali_of(t[prev_end:m.start()], prev_end == 0)
            if not cand.replace(SENT, "").strip():
                fake.append((m, " "))
            elif BURMESE.search(cand.replace(SENT, "")):
                fake.append((m, "၊ "))
            else:
                keep.append(m)
                prev_end = m.end()
        if not fake:
            break
        for m, r in reversed(fake):
            t = t[:m.start()] + r + t[m.end():]
    if not keep:
        lines.append(t.strip())
        return [x for x in lines if x.strip()]
    starts = []
    prev_end = 0
    for m in keep:
        seg = t[prev_end:m.start()]
        k = max(seg.rfind("၊"), seg.rfind("။"))
        if k >= 0:
            b = prev_end + k + 1
        elif prev_end == 0:
            b = 0
        else:
            sp = seg.rstrip().rfind(" ")
            b = prev_end + sp + 1 if sp >= 0 else prev_end
        starts.append(b)
        prev_end = m.end()
    head = t[:starts[0]].strip()
    if head:
        lines.append(head)
    for i, m in enumerate(keep):
        pali = t[starts[i]:m.start()].strip()
        end = starts[i + 1] if i + 1 < len(keep) else len(t)
        gloss = t[m.end():end].strip()
        gloss = re.sub(r"\s*၊၊$|\s*၊$", "။", gloss)
        lines.append(f"{pali}= {gloss}".rstrip())
    return [x for x in lines if x.strip()]


def code(pg):
    return f"`{pg}`"


def render(ln, pages, k):
    """把行内占位符换成页码：行首、行尾的单独成行，行内的原位嵌入两边加空格"""
    n = ln.count(SENT)
    pg = [code(p) for p in pages[k:k + n]]
    m1 = re.match(rf"^[\s{SENT}]*", ln)
    m2 = re.search(rf"[\s{SENT}]*$", ln)
    a, b = m1.group(0).count(SENT), m2.group(0).count(SENT)
    if not ln.replace(SENT, "").strip():
        return pg, k + n
    parts = ln[m1.end():m2.start()].split(SENT)
    s = parts[0]
    for p, x in zip(pg[a:n - b], parts[1:]):
        s = s.rstrip() + " " + p + " " + x.lstrip()
    return pg[:a] + [s] + pg[n - b:], k + n


def esc(s):
    return s.replace("*", "\\*").replace("`", "\\`")


def convert(n):
    lines = fixed_lines(n)
    lines = [esc(x) for x in lines]
    text = "\n".join(lines)
    paras = []
    for kind, t, pages in paragraphs(lines):
        if kind == "page":
            paras.append(code(t))
            continue
        if kind == "head":
            pre = [code(p) for p in pages]
            paras.append("\n".join(pre + ["## " + t.replace(SENT, "").strip()]))
            continue
        t = re.sub(r"\s*" + SENT + r"\s*", SENT, t)
        t = re.sub(rf"({SENT}+)(\s*[~=]\s*)", r"\2\1", t)              # 分隔符前的页码挪到分隔符之后（“巴利= `页码` 释义”）
        out, k = [], 0
        for ln in entries(t):
            r, k = render(ln, pages, k)
            out += r
        out += [code(p) for p in pages[k:]]
        if out:
            paras.append("\n".join(out))
    return "\n\n".join(paras) + "\n", lines


def check(n, md, lines):
    """缅文字符（不计 ၊ ။ 空白）逐字相同、页码个数与顺序相同"""
    src_pages = []
    src = []
    for ln in lines:
        if ln.strip() == "%":
            continue
        ln = take_marks(ln, src_pages)
        ln = CODE.sub(" ", ln)
        src.append(ln.replace(SENT, ""))
    a = MYC.sub("", "".join(src)).replace("၀", "ဝ")
    pg = re.findall(r"`([^`]+)`", md.replace("\\`", ""))
    b = MYC.sub("", re.sub(r"`[^`]+`", "", md.replace("\\`", ""))).replace("၀", "ဝ")
    ok = a == b and pg == src_pages
    if not ok and a != b:
        i = next((i for i, (x, y) in enumerate(zip(a, b)) if x != y), min(len(a), len(b)))
        return False, f"字符不同 @{i}: 原 {a[i-20:i+20]!r} / md {b[i-20:i+20]!r}"
    if not ok:
        return False, f"页码不同：原 {len(src_pages)} / md {len(pg)}"
    return True, f"页码 {len(pg)}"


def work(a):
    n, do_check = a
    md, lines = convert(n)
    (OUT / f"{n}.md").write_text(md, encoding="utf-8")
    ls = [x for x in md.splitlines() if x.strip() and not re.fullmatch(r"`[^`]+`", x.strip())]
    eq = sum("= " in x for x in ls)
    res = check(n, md, lines) if do_check else (True, "")
    return n, len(ls), eq, res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ids", nargs="*")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("-j", type=int, default=4)
    a = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    ids = a.ids or sorted(p.stem for p in UNI.glob("*.txt"))
    with multiprocessing.Pool(a.j) as pool:
        res = pool.map(work, [(i, a.check) for i in ids])
    tot = sum(r[1] for r in res)
    eq = sum(r[2] for r in res)
    bad = [r for r in res if not r[3][0]]
    for n, ls, e, (ok, msg) in res:
        if not ok:
            print(f"核对不符 {n}：{msg}")
        elif ls and e / ls < 0.8:
            print(f"注意 {n}：{ls} 行中词条行只有 {e}（{e / ls:.0%}）")
    print(f"转换 {len(res)} 个文件 → {OUT}；共 {tot} 行，词条行 {eq}（{eq / max(tot, 1):.1%}）"
          + (f"；核对一致 {len(res) - len(bad)} 个" if a.check else ""))


if __name__ == "__main__":
    main()
