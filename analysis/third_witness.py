"""bio vs palimyanmarpitaka 基础本：用同一版本的第三份独立录入（palimyanmarpitaka 版本本子）做“见证本”，
判断每处差异是哪一方录错。

对 bio 与基础本的每个差异块（analysis/bio_pmp_diff.py 的字符级 diff），
取 bio 写法 = 左上下文 + bio 字串 + 右上下文，pmp 写法同理（上下文各 CTX 字，取自各自文本），
在见证本（同版本 sheet 本，归一化后拼接）中查找：
  只找到 bio 写法 → 基础本（palimyanmarpitaka）错；只找到 pmp 写法 → bio 错；
  都找到 / 都找不到 → 不计（见证本自身也不同，或上下文里另有差异）。
差异分类：
  正字法   两边只差 ါ/ာ（旧写法 / 现代写法），不算错误，单独统计哪边与见证本一致
  编码     同字异序，或含 Zawgyi 转换残留（စျ/ဈ、ဎ္ဍ/ဍ္ဎ、U+1060–U+109F 等）
  其他     漏字、错字、多字等
大段（>200 字）一方独有：取其中间 40 字到见证本里查，查到则缺的一方算漏段。
输出：reports/bio_vs_pmp_witness.tsv（逐书统计）、work/witness_samples.txt（样例）
用法：python3 -I analysis/third_witness.py
"""
import collections
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from bio_pmp_diff import hunks, key, text_bio, text_pmp  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
CTX = 10
ZAW = re.compile(r"[ၠ-႟]|စျ|ဈ|ဎ္ဍ|ဍ္ဎ")


def category(x, y):
    if x.replace("ါ", "ာ") == y.replace("ါ", "ာ"):
        return "正字法"
    if (x and y and sorted(x) == sorted(y)) or ZAW.search(x) or ZAW.search(y):
        return "编码"
    return "其他"


def main():
    pairs = json.loads(pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else
                                    str(ROOT / "work/witness_pairs.json")).read_text(encoding="utf-8"))
    out = open(ROOT / "reports/bio_vs_pmp_witness.tsv", "w", encoding="utf-8")
    cols = ["其他_bio错", "其他_pmp错", "其他_不定", "编码_bio错", "编码_pmp错", "正字法_同bio", "正字法_同pmp",
            "大段_bio漏", "大段_pmp漏", "大段_不定"]
    out.write("bio\t基础本\t版本\t见证本\t差异块\t" + "\t".join(cols) + "\n")
    samples = open(ROOT / "work/witness_samples.txt", "w", encoding="utf-8")
    total = collections.Counter()
    for bio, base, ver, sheets in pairs:
        a, b = key(text_bio(bio)), key(text_pmp(base))
        w = "".join(key(text_pmp(s)) for s in sheets)
        c = collections.Counter()
        n = 0
        for a1, a2, b1, b2 in hunks(a, b):
            n += 1
            x, y = a[a1:a2], b[b1:b2]
            if len(x) > 200 or len(y) > 200:
                block, missing = (x, "pmp") if len(x) > len(y) else (y, "bio")
                mid = block[len(block) // 2 - 20: len(block) // 2 + 20]
                c["大段_" + (f"{missing}漏" if mid in w else "不定")] += 1
                continue
            vb = a[max(a1 - CTX, 0):a1] + x + a[a2:a2 + CTX]
            vp = b[max(b1 - CTX, 0):b1] + y + b[b2:b2 + CTX]
            fb, fp = vb in w, vp in w
            cat = category(x, y)
            if cat == "正字法":
                if fb != fp:
                    c["正字法_同" + ("bio" if fb else "pmp")] += 1
                continue
            if fb == fp:
                if cat == "其他":
                    c["其他_不定"] += 1
                continue
            who = "pmp错" if fb else "bio错"
            c[f"{cat}_{who}"] += 1
            if cat == "其他" and c[f"{cat}_{who}"] <= 3:
                samples.write(f"[{bio}/{base}] {who}：…{a[max(a1 - 15, 0):a1]}【bio:{x}｜pmp:{y}】{a[a2:a2 + 15]}…\n")
        total.update(c)
        out.write(f"{bio}\t{base}\t{ver}\t{' '.join(sheets)}\t{n}\t" + "\t".join(str(c[k]) for k in cols) + "\n")
        out.flush()
        print(bio, base, dict(c), file=sys.stderr)
    out.write("合计\t\t\t\t\t" + "\t".join(str(total[k]) for k in cols) + "\n")
    print(dict(total))


if __name__ == "__main__":
    main()
