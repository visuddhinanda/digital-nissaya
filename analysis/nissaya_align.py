"""nissaya md（palimyanmarpitaka/NsyMd、bio/NsyMd）与 WikiPali 巴利原文逐句对齐，生成上传用的句子文件。

流程（每个 md 文件 × 它对应的 WikiPali 一级章节，章节取自 reports/upload_plan.tsv）：
  1. 取巴利原文：wikipali get 按段批量取全章句子（_System_Pali_VRI_），缓存在 work/align/pali/<book>-<para>.json。
  2. 粗对齐：md 词条的巴利词（缅文字母 → 罗马字母，去附加符号）与原文词对照，取在原文中少见的词作锚点，
     最长单调链去掉错配，得到 md 行 ↔ 原文句的大致对应。
  3. 切块：从当前位置起取约 CHUNK_CHARS 个巴利字符的句子，按粗对齐估出 md 行的范围并留余量。
  4. LLM 对齐（claude -p，无工具，JSON schema 约束输出）：只回答每句的 nissaya 从第几行开始、下一句从第几行开始，
     不抄文本。提示里附上锚点（第几行 ↔ 第几句）供参考。默认 sonnet，重试第 3 次起改用 opus。
  5. 脚本核对：起始行严格递增、都在本块范围内、块首衔接上一块；与锚点的吻合率（锚点行所属句与锚点句相差 ≤ 1 句）≥ AGREE。
     不合格带着错误说明重试；只是吻合率不够、但最好的一次 ≥ AGREE_MIN 的，采用并记入 state.json 的 warnings；否则停下。
     标题、段号算在哪一句由 LLM 判断（提示里要求算进其后的句子），脚本只把落在空行上的起始行挪到下一个非空行。
  6. 汇总：每句 = 从它的起始行到下一个有 nissaya 的句子之前的全部非空行，md 每个非空行恰好归入一句；
     没有 nissaya 的句子不写。生成 upload.json（wikipali write 的输入）和 qa.tsv（每句巴利词在其 nissaya 中的覆盖率）。
中间结果：work/align/<来源>/<文件>/
  state.json      进度（下一块从哪一句、哪一行开始；已定的各句起始行）
  chunks/NNN.json 每块的输入范围、LLM 原始回答、解析结果、核对结论
  result.json     每句的 md 行范围；upload.json；qa.tsv
用法：
  python3 -I analysis/nissaya_align.py queue  [--source pmp|bio]          # 待对齐列表（按上传计划顺序，同一顺序内 book 倒序）
  python3 -I analysis/nissaya_align.py run    [--source pmp|bio] [-j 3] [--limit N]   # 按队列顺序批量对齐（文件间并行）
  python3 -I analysis/nissaya_align.py align  <文件> [--max-chunks N] [--model sonnet]
  python3 -I analysis/nissaya_align.py check  <文件>                       # 核对 + 汇总，生成 upload.json、qa.tsv
  python3 -I analysis/nissaya_align.py upload <文件> --channel <uid或名字> [--yes]   # 默认 --dry-run
  <文件> 写成 pmp:mula_vi_05 或 bio:125。
"""
import argparse
import bisect
import collections
import csv
import html
import json
import pathlib
import re
import subprocess
import sys
import unicodedata

ROOT = pathlib.Path(__file__).resolve().parent.parent
WORK = ROOT / "work/align"
PMP_SRC = ["palimyanmarpitaka", "palimyanmarpitaka-base"]   # 上传计划的“来源”：带版本的本子 / 基础本（另传 pmp-base-* channel）
CHUNKS = ROOT / "work/chunks"          # 切块结果（提交 git）：<来源>/<文件>.tsv
PALI_CHANNEL = "00b577c0-13b9-11ee-a05a-b7307efd9ee6"
CHUNK_CHARS = 5000
LOOKAHEAD = 2
AGREE = 0.7              # LLM 切分与锚点的吻合率低于此值要重答
STRONG = "opus"          # 重试第 3 次起改用的模型
AGREE_MIN = 0.6          # 重答几次仍不够 AGREE 时，最好的一次不低于此值就采用并记警告，否则停下
RARE = 3                 # 原文中出现不超过几次的词才当锚点
MIN_TOK = 5              # 锚点词最短长度（去附加符号后）
SRC_DIR = {"pmp": ROOT / "palimyanmarpitaka/NsyMd", "bio": ROOT / "bio/NsyMd"}
PAGE = re.compile(r"^`[^`]+`$")
STRUCT = re.compile(r"^(`[^`]+`|#+ .*|[၀-၉]+(?:[-–][၀-၉]+)?\s*။|\[[0-9၀-၉]+\])$")


# ---------- 缅文字母巴利 → 罗马字母 ----------

CONS = dict(zip("ကခဂဃငစဆဇဈဉညဋဌဍဎဏတထဒဓနပဖဗဘမယရလဝသဟဠအ",
                ["k", "kh", "g", "gh", "ṅ", "c", "ch", "j", "jh", "ñ", "ñ", "ṭ", "ṭh", "ḍ", "ḍh", "ṇ", "t", "th", "d", "dh",
                 "n", "p", "ph", "b", "bh", "m", "y", "r", "l", "v", "s", "h", "ḷ", ""]))
INDEP = {"ဣ": "i", "ဤ": "ī", "ဥ": "u", "ဦ": "ū", "ဧ": "e", "ဩ": "o", "ဪ": "o", "ဿ": "ss"}
VSIGN = {"ာ": "ā", "ါ": "ā", "ိ": "i", "ီ": "ī", "ု": "u", "ူ": "ū", "ေ": "e"}
MED = {"ျ": "y", "ြ": "r", "ွ": "v", "ှ": "h"}


def my2roman(s):
    out, pend = [], False                       # pend：前一个辅音还欠一个固有元音 a
    i = 0
    while i < len(s):
        c = s[i]
        if c in CONS:
            if pend:
                out.append("a")
            out.append(CONS[c])
            pend = True
        elif c in MED:
            out.append(MED[c])
        elif c in ("္", "်"):
            pend = False
        elif c == "ေ" and i + 1 < len(s) and s[i + 1] in "ာါ":
            out.append("o")
            pend = False
            i += 1
        elif c in VSIGN:
            out.append(VSIGN[c])
            pend = False
        elif c in INDEP:
            if pend:
                out.append("a")
            out.append(INDEP[c])
            pend = INDEP[c] == "ss"
        elif c == "ံ":
            if pend:
                out.append("a")
            out.append("ṃ")
            pend = False
        else:
            if pend:
                out.append("a")
            pend = False
            out.append(c)
        i += 1
    if pend:
        out.append("a")
    return "".join(out)


def skel(word):
    """去附加符号、只留字母：比较用"""
    w = unicodedata.normalize("NFD", word.lower())
    return re.sub(r"[^a-z]", "", w)


def toks(text):
    return [t for t in (skel(x) for x in re.split(r"[\s,.;:!?‘’“”'\"()\[\]–—\-=…]+", text)) if t]


# ---------- 巴利原文 ----------

def wp(*args):
    r = subprocess.run(["wikipali", *args], capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(f"wikipali {' '.join(args[:3])} … 失败：{r.stderr.strip()[-500:]}")
    return r.stdout


def chapter_range(ent):
    out = wp("chapter", ent)
    m = re.search(r"范围\s*:\s*(\d+):(\d+)\s*–\s*\d+:(\d+)", out)
    if not m:
        raise SystemExit(f"{ent}：取不到章节范围\n{out}")
    return int(m.group(1)), int(m.group(2)), int(m.group(3))


def plain(h):
    t = html.unescape(re.sub(r"<[^>]+>", "", h))
    t = re.sub(r"(?:[MVPT]\d+\.\d+)+", "", t)            # 粘在词尾的各版本页码，如 BuddhaṃM0.1V0.1P0.1T0.1
    return re.sub(r"\s+", " ", t).strip()


def pali_sentences(ent):
    """一级章节的全部巴利句子：[{id, book, para, ws, we, text}]，按 (段, 起始词) 排序"""
    cache = WORK / "pali" / f"{ent.replace(':', '-')}.json"
    if cache.exists():
        rows = json.loads(cache.read_text(encoding="utf-8"))
        for r in rows:
            r["text"] = plain(r["text"])
        return rows
    book, start, end = chapter_range(ent)
    rows = []
    for a in range(start, end + 1, 300):
        coords = [f"{book}:{p}" for p in range(a, min(a + 300, end + 1))]
        data = json.loads(wp("get", *coords, "--json", "--limit", "100000", "--channel", PALI_CHANNEL))
        for x in data:
            t = plain(x.get("content") or "")
            if t:
                rows.append(dict(id=f"{x['book']}-{x['paragraph']}-{x['word_start']}-{x['word_end']}", book=x["book"],
                                 para=x["paragraph"], ws=x["word_start"], we=x["word_end"], text=t))
        print(f"  取原文 {ent}：{min(a + 299, end)}/{end} 段", file=sys.stderr)
    rows.sort(key=lambda r: (r["para"], r["ws"]))
    cache.parent.mkdir(parents=True, exist_ok=True)
    cache.write_text(json.dumps(rows, ensure_ascii=False), encoding="utf-8")
    return rows


# ---------- md ----------

def md_lines(src, fid):
    return (SRC_DIR[src] / f"{fid}.md").read_text(encoding="utf-8").split("\n")


def headword(ln):
    """词条行的巴利词（缅文）；不是词条行返回 None"""
    m = re.match(r"^(.+?)=(?: |$)", ln)
    if not m or PAGE.match(ln.strip()):
        return None
    return re.sub(r"`[^`]*`", " ", m.group(1)).strip()


def show_line(n, ln):
    """给 LLM 看的一行：行号 + 巴利词（罗马字母）+ 释义开头"""
    s = ln.strip()
    if PAGE.match(s):
        return f"{n}: [page]"
    hw = headword(s)
    if hw is not None:
        gloss = re.sub(r"`[^`]*`", "", s[s.find("=") + 1:]).strip()
        return f"{n}: {my2roman(hw)} = {gloss[:12]}"
    if STRUCT.match(s):
        return f"{n}: [{my2roman(s)[:40]}]"
    return f"{n}: (text) {s[:30]}"


# ---------- 粗对齐 ----------

def anchors(lines, sents):
    """→ [(md 行号, 句序号)]，单调不减"""
    count, where = {}, {}
    for j, s in enumerate(sents):
        for t in set(toks(s["text"])):
            if len(t) >= MIN_TOK:
                count[t] = count.get(t, 0) + 1
                where.setdefault(t, []).append(j)
    pairs, mdtok = [], []
    mdcount = collections.Counter()
    for i, ln in enumerate(lines):
        hw = headword(ln.strip())
        if not hw:
            continue
        ts = set(toks(my2roman(hw)))
        mdtok.append((i, ts))
        mdcount.update(ts)
    for i, ts in mdtok:                               # 两边都罕见：巴利原文 ≤ RARE 句、md ≤ RARE 行（重复套语里的词不作锚点）
        for t in ts:
            if len(t) >= MIN_TOK and count.get(t, 0) and count[t] <= RARE and mdcount[t] <= RARE:
                pairs += [(i, j) for j in where[t]]
    pairs.sort(key=lambda p: (p[0], -p[1]))
    # 最长非降子序列（j），同一行的多个候选按 j 降序排，最多取一个
    tails, idx, prev = [], [], [None] * len(pairs)
    for k, (_, j) in enumerate(pairs):
        pos = bisect.bisect_right(tails, j)
        if pos == len(tails):
            tails.append(j)
            idx.append(k)
        else:
            tails[pos] = j
            idx[pos] = k
        prev[k] = idx[pos - 1] if pos else None
    out, k = [], idx[-1] if idx else None
    while k is not None:
        out.append(pairs[k])
        k = prev[k]
    return out[::-1]


def line_of(anc, j, nlines):
    """句 j 对应的大致 md 行号（锚点间线性插值）"""
    if not anc:
        return 0
    js = [a[1] for a in anc]
    k = bisect.bisect_left(js, j)
    if k == 0:
        return anc[0][0]
    if k == len(anc):
        return min(nlines, anc[-1][0] + 1)
    (i0, j0), (i1, j1) = anc[k - 1], anc[k]
    return i0 if j1 == j0 else int(i0 + (i1 - i0) * (j - j0) / (j1 - j0))


# ---------- LLM ----------

PROMPT = """You align a Burmese nissaya with its Pāli source text.

The nissaya is a word-by-word gloss: each entry line is `pāli word(s) = Burmese gloss` (the Pāli is shown here romanized, the gloss truncated).
It follows the Pāli source in order, but inside a sentence it reorders words, it may add commentary lines `(text)`, headings and paragraph numbers `[...]`, page markers `[page]`, and it may skip or merge sentences.

Pāli sentences, in order:
{sents}

Lookahead (the sentence after the last one above; do not assign lines to it, only locate its start):
{look}

Nissaya lines (line numbers are file line numbers; blank lines omitted):
{lines}

Hints — automatic exact matches of rare Pāli words (usually right, occasionally wrong):
{hints}

Task: for each sentence S1..S{n} give the line number where its nissaya begins, as {{"s": k, "line": L}} for Sk (all n sentences, in order).
Rules:
- A sentence owns the lines from its start up to the line before the next non-null start. Every line must belong to some sentence, so choose starts at the real boundaries.
- A sentence starts at the heading or paragraph number `[...]` that introduces it, if there is one (e.g. `[၄။]` before "4. Yaṃ tena ..."); otherwise at the first line that glosses a word of it. Page markers `[page]` do not start a sentence.
- Starts must strictly increase.{first_rule}
- Use null for a sentence the nissaya does not gloss at all, or whose words are glossed inside a neighbouring sentence's lines so that no separate block exists.
- "next": the first line after the end of S{n}'s gloss, i.e. where the gloss of any later sentence begins (the lookahead sentences may themselves be skipped by the nissaya, e.g. abbreviated with `ပ`).{next_rule}
Return only the JSON; do not copy any text."""

SCHEMA = {"type": "object", "properties": {
    "starts": {"type": "array", "items": {"type": "object", "properties": {
        "s": {"type": "integer"}, "line": {"type": ["integer", "null"]}}, "required": ["s", "line"], "additionalProperties": False}},
    "next": {"type": ["integer", "null"]}}, "required": ["starts", "next"], "additionalProperties": False}


def ask(prompt, model):
    cmd = ["claude", "-p", "--model", model, "--tools", "", "--output-format", "json", "--no-session-persistence",
           "--setting-sources", "", "--strict-mcp-config", "--json-schema", json.dumps(SCHEMA),
           "--system-prompt", "You are a careful aligner of Pāli texts and their Burmese nissaya. Answer with JSON only."]
    r = subprocess.run(cmd, input=prompt, capture_output=True, text=True, timeout=900)
    if r.returncode:
        raise RuntimeError(f"claude 失败：{r.stderr.strip()[-400:]}")
    env = json.loads(r.stdout)
    env["models"] = sorted((env.get("modelUsage") or {}).keys())    # 实际使用的模型 ID（上传署名要与之一致）
    ans = env.get("structured_output")
    if ans is None:
        txt = env.get("result") or ""
        m = re.search(r"\{.*\}", txt, re.S)
        ans = json.loads(m.group(0)) if m else None
    return ans, env


# ---------- 对齐 ----------

def fdir(src, fid):
    return WORK / src / fid


def plan_rows():
    return list(csv.DictReader(open(ROOT / "reports/upload_plan.tsv", encoding="utf-8"), delimiter="\t"))


def chapters_of(src, fid):
    want = "palimyanmarpitaka" if src == "pmp" else "bio"
    name = fid if src == "pmp" else f"bio {fid}"
    ents = sorted({r["book:para"] for r in plan_rows() if r["来源"] in (want, want + "-base") and r["文件"] == name},
                  key=lambda e: tuple(map(int, e.split(":"))))
    if not ents:
        raise SystemExit(f"上传计划里没有 {src}:{fid}")
    return ents


def load_all(src, fid):
    ents = chapters_of(src, fid)
    sents = [s for e in ents for s in pali_sentences(e)]
    return ents, sents, md_lines(src, fid)


def anchor_check(starts, nxt, j0, j1, a, hi, anc):
    """LLM 的切分与锚点是否吻合：锚点行所属的句子与锚点句相差不超过 1 句。→ (吻合率, 锚点数, 冲突例子)"""
    marks = [(x, j0 + k) for k, x in enumerate(starts) if x is not None]
    end = nxt if nxt is not None else hi + 1
    ok, tot, bad = 0, 0, []
    for i, j in anc:
        if not (a <= i <= hi):
            continue
        if i < end:                                      # 本块占用的行：锚点句不管多远都要核对
            owner = max((jj for x, jj in marks if x <= i), default=j0 - 1)
        elif j >= j1 - 1:                                # 留给下一块的行，锚点句也在后面：吻合
            owner = j
        else:                                            # 留给下一块的行，锚点却在本块
            owner = j1
        tot += 1
        if abs(owner - j) <= 1:
            ok += 1
        else:
            bad.append((i, j, owner))
    return (ok / tot if tot else 1.0), tot, bad


def validate(ans, n, lo, hi, final):
    """→ 错误说明（空 = 通过）"""
    st = ans.get("starts") if isinstance(ans, dict) else None
    if not isinstance(st, list) or len(st) != n:
        return f"starts must list S1..S{n} exactly once each, in order"
    vals = [x for x in st if x is not None]
    if any(not isinstance(x, int) or x < lo or x > hi for x in vals):
        return f"starts must be line numbers between {lo + 1} and {hi + 1}"
    if any(b <= a for a, b in zip(vals, vals[1:])):
        return "starts must strictly increase"
    nx = ans.get("next")
    if not final:
        if nx is None:
            return "next is null: the window seems too short"
        if not isinstance(nx, int) or nx > hi + 1 or (vals and nx <= vals[-1]) or nx < lo:
            return f"next must be greater than the last start and at most {hi + 2}"
    return ""


def init_state(src, fid, ents, sents, lines):
    nonblank = [i for i, ln in enumerate(lines) if ln.strip()]
    anc = anchors(lines, sents)
    if len(anc) < 3:
        raise SystemExit(f"{src}:{fid} 与 {ents} 的原文找不到足够锚点（{len(anc)}），对应关系可能不对")
    chars = sum(len(s["text"]) for s in sents[anc[0][1]:anc[-1][1] + 1])
    ratio = (anc[-1][0] - anc[0][0]) / max(chars, 1)             # md 行 / 巴利字符
    # 第一个锚点之前、最后一个锚点之后还有多少 md 行，就往前、往后包含相应的巴利句（按比例估，放宽一倍，至少 10 / 30 句）
    def extend(j, step, nlines, floor):
        need, acc, k = 2 * nlines / max(ratio, 1e-6) + 300, 0, 0
        while 0 <= j + step < len(sents) and (acc < need or k < floor):
            j += step
            acc += len(sents[j]["text"])
            k += 1
        return j
    first_j = extend(anc[0][1], -1, anc[0][0] - nonblank[0], 10)
    last_j = extend(anc[-1][1], 1, nonblank[-1] - anc[-1][0], 30)
    return dict(ents=ents, anchors=anc, cur_sent=first_j, cur_line=nonblank[0], first_line=nonblank[0], first_sent=first_j,
                ratio=ratio, chars_done=0, stop_sent=last_j + 1, starts={}, chunk=0, done=False)


def cut(sents, j0, stop):
    """从句 j0 起取约 CHUNK_CHARS 个巴利字符 → 块尾（不含）"""
    j1, chars = j0, 0
    while j1 < stop and (chars < CHUNK_CHARS or j1 == j0):
        chars += len(sents[j1]["text"])
        j1 += 1
    return j1, chars


def chunk(src, fid):
    """第 1 步：切块。巴利句子按约 CHUNK_CHARS 字符分块，用锚点估出每块对应的 md 行区间 → work/chunks/<来源>/<文件>.tsv"""
    ents, sents, lines = load_all(src, fid)
    st = init_state(src, fid, ents, sents, lines)
    anc = [tuple(a) for a in st["anchors"]]
    out = CHUNKS / src / f"{fid}.tsv"
    out.parent.mkdir(parents=True, exist_ok=True)
    j0, k, rows = st["first_sent"], 0, []
    while j0 < st["stop_sent"]:
        j1, chars = cut(sents, j0, st["stop_sent"])
        l0 = st["first_line"] if k == 0 else line_of(anc, j0, len(lines))
        l1 = len(lines) if j1 >= st["stop_sent"] else line_of(anc, j1, len(lines))
        na = sum(1 for i, j in anc if j0 <= j < j1)
        rows.append((k, sents[j0]["id"], sents[j1 - 1]["id"], j1 - j0, chars, l0 + 1, max(l0 + 1, l1), na))
        j0, k = j1, k + 1
    with open(out, "w", encoding="utf-8") as f:
        f.write(f"# {src}:{fid}  章节 {' '.join(ents)}  巴利句 {len(sents)}（对齐区间 {st['first_sent']}–{st['stop_sent'] - 1}）"
                f"  md 行 {len(lines)}  锚点 {len(anc)}\n")
        f.write("块\t起句\t止句\t句数\t巴利字符\t估计md起行\t估计md止行\t锚点数\n")
        for r in rows:
            f.write("\t".join(map(str, r)) + "\n")
    print(f"{src}:{fid} → {len(rows)} 块（{' '.join(ents)}）")
    return rows


def planned_cuts(src, fid):
    """切块结果里每块的起句序号（用于 align 按切好的块对齐）；没有切块文件返回 None"""
    p = CHUNKS / src / f"{fid}.tsv"
    if not p.exists():
        return None
    return [r["起句"] for r in csv.DictReader((ln for ln in open(p, encoding="utf-8") if not ln.startswith("#")), delimiter="\t")]


def align(src, fid, max_chunks, model):
    ents, sents, lines = load_all(src, fid)
    d = fdir(src, fid)
    (d / "chunks").mkdir(parents=True, exist_ok=True)
    stf = d / "state.json"
    nonblank = [i for i, ln in enumerate(lines) if ln.strip()]
    if stf.exists():
        st = json.loads(stf.read_text(encoding="utf-8"))
    else:
        st = init_state(src, fid, ents, sents, lines)
    anc = [tuple(a) for a in st["anchors"]]
    pos = {s["id"]: j for j, s in enumerate(sents)}
    cuts = planned_cuts(src, fid)                     # 有切块结果就按它的块边界
    cuts = sorted(pos[c] for c in cuts if c in pos) if cuts else None
    done_now = 0
    while not st["done"] and done_now < max_chunks:
        j0, a = st["cur_sent"], st["cur_line"]
        nxt = [c for c in cuts if c > j0] if cuts else None
        if nxt is not None:
            j1 = min(nxt[0], st["stop_sent"]) if nxt else st["stop_sent"]
            chars = sum(len(s["text"]) for s in sents[j0:j1])
        else:
            j1, chars = cut(sents, j0, st["stop_sent"])
        final = j1 >= st["stop_sent"]
        # 本块 md 行数的估计：锚点插值、全书平均（行/巴利字符）、已对齐部分的实际比例，取最大，再留 35% 余量
        local = (a - st["first_line"]) / st["chars_done"] if st["chars_done"] > 2 * CHUNK_CHARS else 0
        span = max(line_of(anc, j1, len(lines)) - a, int(chars * max(st["ratio"], local)), 20)
        hi = len(lines) - 1 if final else min(len(lines) - 1, a + int(span * 1.35) + 40)
        err, ans, tries, best = "", None, 0, None
        while tries < 4:
            tries += 1
            win = [i for i in nonblank if a <= i <= hi]
            look = sents[j1:j1 + LOOKAHEAD] if not final else []
            def lab(j):
                return (f"S{j - j0 + 1}" if j0 <= j < j1 else f"L{j - j1 + 1}" if j1 <= j < j1 + LOOKAHEAD
                        else "a later sentence (after the lookahead)" if j >= j1 else "an earlier sentence (before S1)")
            hint = [(i, j) for i, j in anc if a <= i <= hi]
            hint = hint[::max(1, len(hint) // 30)]
            hints = "\n".join(f"line {i + 1} ↔ {lab(j)}" for i, j in hint) or "(none)"
            prompt = PROMPT.format(hints=hints,
                sents="\n".join(f"S{k + 1}: {s['text']}" for k, s in enumerate(sents[j0:j1])),
                look="\n".join(f"L{k + 1}: {s['text']}" for k, s in enumerate(look)) or "(none: this is the end of the text)",
                lines="\n".join(show_line(i + 1, lines[i]) for i in win),
                n=j1 - j0,
                first_rule=f"\n- Line {a + 1} is where this block begins: it continues right after the previous block, so S1 normally starts there."
                if st["starts"] else "\n- The first lines may be a title or preface before S1; S1 starts where its gloss (or its heading) begins.",
                next_rule=" If the lines run out before it, give null." if not final
                else " This is the end of the text: give null; all remaining lines belong to the last sentence.")
            if err:
                prompt += f"\n\nYour previous answer was rejected: {err}. Answer again."
            use = model if tries <= 2 else STRONG          # 前两次用默认模型，仍不合格换更强的模型
            ans, env = ask(prompt, use)
            ans1 = None
            if ans is not None:
                items = ans.get("starts") or []
                ok = [x.get("s") for x in items] == list(range(1, j1 - j0 + 1))
                ans1 = dict(starts=[None if x.get("line") is None else x["line"] - 1 for x in items] if ok else None,
                            next=None if ans.get("next") is None else ans["next"] - 1)
            err = "no JSON" if ans is None else validate(ans1, j1 - j0, a, hi, final)
            agree = None
            if not err:
                agree, ntot, bad = anchor_check(ans1["starts"], ans1["next"], j0, j1, a, hi, anc)
                if ntot >= 5 and agree < AGREE:
                    bad.sort(key=lambda b: -abs(b[1] - b[2]))
                    err = (f"your boundaries disagree with {len(bad)} of {ntot} exact word matches, e.g. "
                           + "; ".join(f"line {i + 1} glosses a word of {lab(j)} but you gave it to {lab(o)}" for i, j, o in bad[:6])
                           + ". Lines that gloss later sentences must be left for later (end this block before them).")
                    best = max(best, (agree, tries, ans1), key=lambda b: b[0]) if best else (agree, tries, ans1)
            rec = dict(chunk=st["chunk"], sents=[j0, j1], lines=[a, hi], final=final, try_=tries, model=use, answer=ans, error=err, agree=agree,
                       cost=env.get("total_cost_usd"), models=env.get("models"), prompt=prompt)
            (d / "chunks" / f"{st['chunk']:03d}-{tries}.json").write_text(json.dumps(rec, ensure_ascii=False, indent=1), encoding="utf-8")
            if err.startswith("next is null") and hi < len(lines) - 1:
                hi = min(len(lines) - 1, hi + max(80, span))       # 窗口不够：放宽再问
                continue
            if not err:
                break
        if err and err.startswith("your boundaries disagree") and best and best[0] >= AGREE_MIN:
            ans1 = best[2]                                           # 只是与锚点吻合率略低：取吻合率最高的一次，记警告
            st.setdefault("warnings", []).append(dict(chunk=st["chunk"], sents=[j0, j1], agree=round(best[0], 2)))
            print(f"  ⚠ 第 {st['chunk']} 块与锚点吻合率 {best[0]:.2f}，取吻合率最高的回答（第 {best[1]} 次）", file=sys.stderr)
            err = ""
        if err:
            stf.write_text(json.dumps(st, ensure_ascii=False), encoding="utf-8")
            raise SystemExit(f"第 {st['chunk']} 块（句 {j0}–{j1}，行 {a + 1}–{hi + 1}）对齐失败：{err}；见 {d / 'chunks'}")
        for k, x in enumerate(ans1["starts"]):
            if x is not None:
                st["starts"][str(j0 + k)] = x
        st["cur_sent"], st["chunk"], st["chars_done"] = j1, st["chunk"] + 1, st["chars_done"] + chars
        if final:
            st["done"] = True
        else:
            st["cur_line"] = ans1["next"]
        stf.write_text(json.dumps(st, ensure_ascii=False), encoding="utf-8")
        print(f"块 {st['chunk'] - 1}：句 {j0}–{j1 - 1}，行 {a + 1}–{(ans1['next'] or len(lines))}，"
              f"有 nissaya {sum(x is not None for x in ans1['starts'])}/{j1 - j0}，重试 {tries - 1}", file=sys.stderr)
        done_now += 1
    return st


# ---------- 核对、汇总 ----------

def is_struct(ln):
    return bool(STRUCT.match(ln.strip()))


def check(src, fid):
    ents, sents, lines = load_all(src, fid)
    d = fdir(src, fid)
    st = json.loads((d / "state.json").read_text(encoding="utf-8"))
    starts = sorted((int(j), x) for j, x in st["starts"].items())
    errs = []
    if any(b[1] <= a[1] for a, b in zip(starts, starts[1:])):
        errs.append("起始行不是严格递增")
    nonblank = [i for i, ln in enumerate(lines) if ln.strip()]
    end = len(lines) if st["done"] else st["cur_line"]
    adj = []
    for j, x in starts:                     # 起始行落在空行上的，挪到下一个非空行
        while not lines[x].strip() and x + 1 < end:
            x += 1
        adj.append((j, x))
    if adj:
        adj[0] = (adj[0][0], min(adj[0][1], nonblank[0]))        # 第一句之前的行（书名等）归第一句
    res, covered = [], []
    for k, (j, x) in enumerate(adj):
        y = adj[k + 1][1] if k + 1 < len(adj) else end
        ls = [i for i in range(x, y) if lines[i].strip()]
        covered += ls
        s = sents[j]
        content = "\n".join(lines[i].strip() for i in ls)
        res.append(dict(id=s["id"], book=s["book"], para=s["para"], ws=s["ws"], we=s["we"], lines=[x + 1, y], content=content))
    want = [i for i in nonblank if i < end]
    if covered != want:
        miss = sorted(set(want) - set(covered))
        dup = len(covered) - len(set(covered))
        errs.append(f"md 非空行没有恰好覆盖一次：漏 {len(miss)}（如 {[m + 1 for m in miss[:5]]}），重复 {dup}")
    ids = [r["id"] for r in res]
    order = {s["id"]: k for k, s in enumerate(sents)}
    if any(order[b] <= order[a] for a, b in zip(ids, ids[1:])):
        errs.append("句子顺序不是递增")
    # 质量：每句巴利词在其 nissaya 巴利词中的覆盖率（前 5 个字母相同即算）
    qa = []
    for r in res:
        p = {t[:5] for t in toks(sents[order[r["id"]]]["text"]) if len(t) >= 3}
        m = set()
        for ln in r["content"].split("\n"):
            hw = headword(ln)
            if hw or is_struct(ln) or ln.startswith("**"):
                m |= {t[:5] for t in toks(my2roman(hw or ln)) if len(t) >= 3}
        r["cover"] = round(len(p & m) / len(p), 2) if p else None
        qa.append(r)
    (d / "result.json").write_text(json.dumps(dict(ents=ents, done=st["done"], errors=errs, sentences=res), ensure_ascii=False, indent=0),
                                   encoding="utf-8")
    (d / "upload.json").write_text(json.dumps([dict(book_id=r["book"], paragraph=r["para"], word_start=r["ws"], word_end=r["we"],
                                                     content=r["content"], content_type="markdown") for r in res],
                                              ensure_ascii=False, indent=0), encoding="utf-8")
    with open(d / "qa.tsv", "w", encoding="utf-8") as f:
        f.write("句子\tmd行\t覆盖率\t巴利原文\tnissaya 开头\n")
        for r in qa:
            f.write(f"{r['id']}\t{r['lines'][0]}–{r['lines'][1]}\t{r['cover']}\t{sents[order[r['id']]]['text'][:80]}\t"
                    f"{r['content'][:60].replace(chr(10), ' / ')}\n")
    j_lo, j_hi = (starts[0][0], starts[-1][0]) if starts else (0, -1)
    in_range = j_hi - j_lo + 1
    low = [r for r in qa if r["cover"] is not None and r["cover"] < 0.3]
    print(f"{src}:{fid} → {ents}：句子 {len(res)}（所在区间 {in_range} 句，无 nissaya {in_range - len(res)}），"
          f"md 非空行 {len(covered)}/{len(want)}{'' if st['done'] else '（未完）'}；覆盖率 < 0.3 的句子 {len(low)}")
    for e in errs:
        print("  ✗", e)
    return not errs


def show(src, fid, chunk, try_, out):
    """把某一块某一次的 LLM 回答还原成“巴利句 ↔ md 行”的对照（markdown）"""
    ents, sents, lines = load_all(src, fid)
    d = fdir(src, fid)
    fs = sorted((d / "chunks").glob(f"{chunk:03d}-*.json"))
    if not fs:
        raise SystemExit(f"没有第 {chunk} 块")
    ok = [x for x in fs if not json.loads(x.read_text(encoding="utf-8"))["error"]]
    f = (ok or fs)[-1] if try_ is None else d / "chunks" / f"{chunk:03d}-{try_}.json"     # 默认显示被采用的那次
    rec = json.loads(f.read_text(encoding="utf-8"))
    j0, j1 = rec["sents"]
    a, hi = rec["lines"]
    ans = rec["answer"] or {}
    w = []
    w.append(f"# {src}:{fid} 第 {chunk} 块，第 {rec['try_']} 次（{rec.get('model', '?')}）\n")
    w.append(f"- 句子 S1–S{j1 - j0}（全书第 {j0}–{j1 - 1} 句：{sents[j0]['id']} … {sents[j1 - 1]['id']}），md 窗口 {a + 1}–{hi + 1} 行")
    w.append(f"- 与锚点吻合率 {rec.get('agree')}，费用 ${rec.get('cost')}，" + (f"**被拒：{rec['error']}**" if rec["error"] else "通过"))
    w.append(f"- 文件 `{f.relative_to(ROOT)}`\n")
    w.append("## LLM 原始回答\n\n```json\n" + json.dumps(ans, ensure_ascii=False) + "\n```\n")
    w.append("## 还原的对照\n")
    items = ans.get("starts") or []
    marks = [(k, x["line"]) for k, x in enumerate(items) if x.get("line") is not None]
    nxt = ans.get("next") or hi + 2
    for k, x in enumerate(items):
        s = sents[j0 + k] if j0 + k < len(sents) else None
        w.append(f"### S{k + 1}　{s['id'] if s else '?'}　→ " + (f"第 {x['line']} 行起" if x.get("line") else "**null（无 nissaya）**"))
        if s:
            w.append(f"\n> {s['text']}\n")
        if x.get("line"):
            later = [y for kk, y in marks if kk > k]
            end = later[0] if later else nxt
            w.append("```")
            w += [f"{i:>6}  {lines[i - 1]}" for i in range(x["line"], end) if i - 1 < len(lines) and lines[i - 1].strip()]
            w.append("```")
        w.append("")
    if "prompt" in rec:
        w.append("## 发给 LLM 的提示词\n\n```\n" + rec["prompt"] + "\n```")
    pathlib.Path(out).write_text("\n".join(w) + "\n", encoding="utf-8")
    print("→", out)


REVIEW_PROMPT = """You check an automatic alignment between Pāli sentences and a Burmese nissaya (word-by-word gloss, lines `Pāli= Burmese`).
Each item shows one Pāli sentence (with its neighbours) and the nissaya lines assigned to it, with a few lines of context before and after,
marked `>` for assigned lines and ` ` for context (context lines belong to the neighbouring sentences).
A heading or paragraph number belongs to the sentence it introduces; explanatory notes belong to the sentence they comment on.
For items marked "NO NISSAYA", nothing was assigned: say whether that is right (the nissaya really skips this sentence or glosses it inside a neighbour's lines).

{items}

For each item give a verdict:
ok — the assigned lines are exactly this sentence's gloss (small doubtful cases at the edges are still ok);
start_early / start_late — the first assigned line belongs to the previous sentence / some of this sentence's gloss is in the context before;
end_early / end_late — some of this sentence's gloss is in the context after / the last assigned lines belong to the next sentence;
wrong — the lines gloss a different sentence;
null_ok / null_wrong — for NO NISSAYA items.
Add a short note for anything other than ok / null_ok."""

REVIEW_SCHEMA = {"type": "object", "properties": {"items": {"type": "array", "items": {"type": "object", "properties": {
    "id": {"type": "string"}, "verdict": {"type": "string", "enum": ["ok", "start_early", "start_late", "end_early", "end_late", "wrong",
                                                                    "null_ok", "null_wrong"]},
    "note": {"type": "string"}}, "required": ["id", "verdict", "note"], "additionalProperties": False}}},
    "required": ["items"], "additionalProperties": False}


def review(src, fid, n, model, seed=1):
    """第 4 步前的质检：覆盖度统计 + 抽样请 LLM 复核切分 → review.json、review.md"""
    import random
    ents, sents, lines = load_all(src, fid)
    d = fdir(src, fid)
    res = json.loads((d / "result.json").read_text(encoding="utf-8"))
    st = json.loads((d / "state.json").read_text(encoding="utf-8"))
    order = {x["id"]: k for k, x in enumerate(sents)}
    have = {order[r["id"]]: r for r in res["sentences"]}
    lo, hi = st["first_sent"], st["stop_sent"] - 1
    span = range(lo, hi + 1)
    nulls = [j for j in span if j not in have]
    runs, cur = [], []
    for j in span:
        if j in have:
            if len(cur) >= 15:
                runs.append((cur[0], cur[-1]))
            cur = []
        else:
            cur.append(j)
    if len(cur) >= 15:
        runs.append((cur[0], cur[-1]))
    covs = [r["cover"] for r in res["sentences"] if r.get("cover") is not None]
    stat = dict(句子=len(span), 有释义=len(have), 无释义=len(nulls), 连续15句以上无释义=[(sents[a]["id"], sents[b]["id"], b - a + 1) for a, b in runs],
                md非空行=sum(len([1 for x in r["content"].split("\n") if x.strip()]) for r in res["sentences"]),
                巴利词覆盖率均值=round(sum(covs) / max(len(covs), 1), 3), 覆盖率低于03=sum(1 for c in covs if c < 0.3), 核对错误=res["errors"])
    rnd = random.Random(seed)
    withn = sorted(have)
    low = sorted(withn, key=lambda j: have[j].get("cover") or 0)[:max(2, n // 5)]
    pick = set(low) | set(rnd.sample(withn, min(len(withn), n - len(low) - n // 5))) | set(rnd.sample(nulls, min(len(nulls), n // 5)))
    items = []
    for j in sorted(pick):
        r = have.get(j)
        head = (f"[{sents[j]['id']}] PREV: {sents[j - 1]['text'][:150] if j else '-'}\nTHIS: {sents[j]['text']}\n"
                f"NEXT: {sents[j + 1]['text'][:150] if j + 1 < len(sents) else '-'}")
        if r:
            a, b = r["lines"][0] - 1, r["lines"][1]
            ctx = [("  " if i < a or i >= b else "> ") + f"{i + 1}: " + lines[i].strip()[:160]
                   for i in range(max(0, a - 4), min(len(lines), b + 4)) if lines[i].strip()]
        else:
            prev = max((k for k in have if k < j), default=None)
            nxt = min((k for k in have if k > j), default=None)
            a = have[prev]["lines"][1] - 4 if prev is not None else 0
            b = have[nxt]["lines"][0] + 3 if nxt is not None else len(lines)
            ctx = ["NO NISSAYA assigned. Lines around (previous sentence's end / next sentence's start):"] + \
                  [f"  {i + 1}: " + lines[i].strip()[:160] for i in range(max(0, a), min(len(lines), b)) if lines[i].strip()][:20]
        items.append((sents[j]["id"], head + "\n" + "\n".join(ctx)))
    verdicts, cost = [], 0.0
    for k in range(0, len(items), 10):
        batch = items[k:k + 10]
        prompt = REVIEW_PROMPT.format(items="\n\n".join(f"=== item {i}\n{t}" for i, t in batch))
        cmd = ["claude", "-p", "--model", model, "--tools", "", "--output-format", "json", "--no-session-persistence",
               "--setting-sources", "", "--strict-mcp-config", "--json-schema", json.dumps(REVIEW_SCHEMA),
               "--system-prompt", "You are a careful reviewer of Pāli–nissaya alignments. Answer with JSON only."]
        r = subprocess.run(cmd, input=prompt, capture_output=True, text=True, timeout=900)
        env = json.loads(r.stdout)
        cost += env.get("total_cost_usd") or 0
        verdicts += (env.get("structured_output") or {}).get("items", [])
    vmap = {v["id"]: v for v in verdicts}
    out = dict(stat=stat, cost=round(cost, 3), items=[dict(id=i, verdict=vmap.get(i, {}).get("verdict"), note=vmap.get(i, {}).get("note"), text=t)
                                                      for i, t in items])
    (d / "review.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    cnt = collections.Counter(x["verdict"] for x in out["items"])
    md = [f"# {src}:{fid} 对齐复核", "", "## 覆盖度", ""] + [f"- {k}：{v}" for k, v in stat.items()] + \
         ["", f"## 抽样复核（{len(items)} 句，{model}，${cost:.2f}）", "", "、".join(f"{k} {v}" for k, v in cnt.most_common()), ""]
    for x in out["items"]:
        if x["verdict"] not in ("ok", "null_ok"):
            md += [f"### {x['id']}：{x['verdict']}", "", x["note"] or "", "", "```", x["text"], "```", ""]
    (d / "review.md").write_text("\n".join(md), encoding="utf-8")
    print(json.dumps(stat, ensure_ascii=False), dict(cnt), f"${cost:.2f}")
    return out


def queue_files(source):
    rows = [r for r in plan_rows() if r["来源"] in ({"pmp": PMP_SRC, "bio": ["bio"]}[source] if source else
                                                      PMP_SRC + ["bio"])]
    rows.sort(key=lambda r: (r["来源"] not in PMP_SRC, int(r["顺序"]), -int(r["book:para"].split(":")[0]),
                             int(r["book:para"].split(":")[1])))
    out = []
    for r in rows:
        key = ("pmp:" if r["来源"] in PMP_SRC else "bio:") + r["文件"].replace("bio ", "")
        if key not in [k for k, _ in out]:
            out.append((key, r))
    return out


def run(source, jobs, limit, model):
    """按队列顺序对齐未完成的文件，jobs 个文件并行；某个文件失败不影响其他文件"""
    import concurrent.futures as cf
    todo = []
    for key, _ in queue_files(source):
        stf = WORK / key.split(":")[0] / key.split(":")[1] / "state.json"
        if not (stf.exists() and json.loads(stf.read_text(encoding="utf-8"))["done"]):
            todo.append(key)
    todo = todo[:limit]

    def one(key):
        r = subprocess.run([sys.executable, "-I", __file__, "align", key, "--model", model], capture_output=True, text=True)
        return key, r.returncode, (r.stdout + r.stderr).strip().splitlines()[-1:] or [""]

    with cf.ThreadPoolExecutor(jobs) as ex:
        for key, rc, last in ex.map(one, todo):
            print(f"{'✓' if rc == 0 else '✗'} {key}：{last[0]}")


def queue(source):
    rows = [r for r in plan_rows() if r["来源"] in ({"pmp": PMP_SRC, "bio": ["bio"]}[source] if source else
                                                      PMP_SRC + ["bio"])]
    rows.sort(key=lambda r: (r["来源"] not in PMP_SRC, int(r["顺序"]), -int(r["book:para"].split(":")[0]),
                             int(r["book:para"].split(":")[1])))
    seen = set()
    for r in rows:
        key = ("pmp:" if r["来源"] in PMP_SRC else "bio:") + r["文件"].replace("bio ", "")
        if key in seen:
            continue
        seen.add(key)
        stf = WORK / key.split(":")[0] / key.split(":")[1] / "state.json"
        state = "未开始"
        if stf.exists():
            st = json.loads(stf.read_text(encoding="utf-8"))
            state = "完成" if st["done"] else f"进行中（第 {st['chunk']} 块）"
        print(f"{r['顺序']}\t{key}\t{r['book:para']}\t{r['书名']}\t{state}")


def upload(src, fid, channel, yes, merge=False):
    d = fdir(src, fid)
    if not check(src, fid):
        raise SystemExit("核对未通过，不上传")
    res = json.loads((d / "result.json").read_text(encoding="utf-8"))
    if not res["done"]:
        raise SystemExit("对齐未完成，不上传")
    # 同一 channel 里别的文件已写过的句子：后写会覆盖先写。纸本分册按段落切开，不会两册注同一句，
    # 出现同句多半是对齐错误，默认拒绝并列出；人工确认后用 --merge 合并两边内容再写
    reg_f = WORK / "uploaded" / f"{re.sub(r'[^0-9A-Za-z_-]', '_', channel)}.json"
    reg = json.loads(reg_f.read_text(encoding="utf-8")) if reg_f.exists() else {}
    me = f"{src}:{fid}"
    rows = json.loads((d / "upload.json").read_text(encoding="utf-8"))
    out, merged = [], []
    for r in rows:
        k = f"{r['book_id']}-{r['paragraph']}-{r['word_start']}-{r['word_end']}"
        parts = [x for x in reg.get(k, []) if x[0] != me] + [[me, r["content"]]]
        if len(parts) > 1:
            merged.append((k, [x[0] for x in parts]))
        out.append(dict(r, content="\n\n".join(x[1] for x in parts)))
    if merged:
        print(f"⚠ 与本 channel 已上传的其他文件同句 {len(merged)} 处（多半是对齐错误），如：", file=sys.stderr)
        for k, fs in merged[:10]:
            print(f"   {k}：{' + '.join(fs)}", file=sys.stderr)
        if not merge:
            raise SystemExit("未上传：请检查这些句子的对齐；确认无误后加 --merge 合并两边内容再写")
    tmp = d / "upload_merged.json"
    tmp.write_text(json.dumps(out, ensure_ascii=False, indent=0), encoding="utf-8")
    cmd = ["wikipali", "write", str(tmp), "--channel", channel] + (["-y"] if yes else ["--dry-run"])
    subprocess.run(cmd, check=True)
    if yes:                                           # 真写成功后登记
        for r in rows:
            k = f"{r['book_id']}-{r['paragraph']}-{r['word_start']}-{r['word_end']}"
            reg[k] = [x for x in reg.get(k, []) if x[0] != me] + [[me, r["content"]]]
        reg_f.parent.mkdir(parents=True, exist_ok=True)
        reg_f.write_text(json.dumps(reg, ensure_ascii=False), encoding="utf-8")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["queue", "run", "align", "check", "upload", "show", "chunk", "review"])
    ap.add_argument("-n", type=int, default=40, help="review：抽样句数")
    ap.add_argument("--tier", type=int, help="chunk：切某一批的全部文件（按上传计划）")
    ap.add_argument("--chunk", type=int, default=0, help="show：第几块")
    ap.add_argument("--try", dest="try_", type=int, help="show：第几次（默认最后一次）")
    ap.add_argument("-o", "--out", help="show：输出的 md 文件")
    ap.add_argument("-j", "--jobs", type=int, default=3)
    ap.add_argument("--limit", type=int, default=10 ** 9, help="run：最多对齐几个文件")
    ap.add_argument("file", nargs="?")
    ap.add_argument("--source", choices=["pmp", "bio"])
    ap.add_argument("--max-chunks", type=int, default=10 ** 9)
    ap.add_argument("--model", default="sonnet")
    ap.add_argument("--channel")
    ap.add_argument("--yes", action="store_true", help="真写（默认只 --dry-run）")
    ap.add_argument("--merge", action="store_true", help="upload：与本 channel 已上传文件同句时合并内容再写（默认拒绝）")
    a = ap.parse_args()
    if a.cmd == "queue":
        return queue(a.source)
    if a.cmd == "run":
        return run(a.source, a.jobs, a.limit, a.model)
    if a.cmd == "chunk" and a.tier:
        keys = [k for k, r in queue_files(a.source) if int(r["顺序"]) == a.tier]
        for k in keys:
            chunk(*k.split(":", 1))
        return print(f"第 {a.tier} 批 {len(keys)} 个文件切块完成 → {CHUNKS.relative_to(ROOT)}/")
    src, fid = a.file.split(":", 1)
    if a.cmd == "chunk":
        chunk(src, fid)
    elif a.cmd == "align":
        align(src, fid, a.max_chunks, a.model)
        check(src, fid)
    elif a.cmd == "review":
        review(src, fid, a.n, a.model)
    elif a.cmd == "show":
        show(src, fid, a.chunk, a.try_, a.out or f"{fdir(src, fid)}/show-{a.chunk:03d}.md")
    elif a.cmd == "check":
        sys.exit(0 if check(src, fid) else 1)
    elif a.cmd == "upload":
        if not a.channel:
            raise SystemExit("要指定 --channel")
        upload(src, fid, a.channel, a.yes, a.merge)


if __name__ == "__main__":
    main()
