"""reports/palimyanmarpitaka_catalog.tsv：在“题名”“版本标签”后各加一列罗马化。

罗马化按巴利的缅文→拉丁转写惯例逐字转换（与 WikiPali channel 名同类：ဘုရားကြီး → bhurākrī，မိုးထိ → miuthi），
缅语词也照此机械转写，不按缅语读音：声调符号 ့ း 不写，် ္ 去掉固有元音 a，ံ → ṃ，
介音 ျ ြ ွ ှ → y r v h，ော/ေါ → o，ဲ → ai，ဿ → ss，ည → ññ（词首 ည、词末 ည် → ñ），缅文数字 → 阿拉伯数字。
可重复运行：已有的罗马化列会先去掉再重算。
用法：python3 -I analysis/catalog_roman.py
"""
import csv
import re
import pathlib
import unicodedata

ROOT = pathlib.Path(__file__).resolve().parent.parent
TSV = ROOT / "reports/palimyanmarpitaka_catalog.tsv"
COLS = {"题名": "题名罗马化", "版本标签": "版本标签罗马化"}

CONS = dict(zip("ကခဂဃငစဆဇဈဉညဋဌဍဎဏတထဒဓနပဖဗဘမယရလဝသဟဠအ",
                "k kh g gh ṅ c ch j jh ñ ñ ṭ ṭh ḍ ḍh ṇ t th d dh n p ph b bh m y r l v s h ḷ".split() + [""]))
CONS["ဿ"] = "ss"
CONS["ည"] = "ññ"     # 巴利缅文 ည = ñña（如 ပညာ paññā）
INDEP = {"ဣ": "i", "ဤ": "ī", "ဥ": "u", "ဦ": "ū", "ဧ": "e", "ဩ": "o", "ဪ": "o", "၎": "l"}
VOWEL = {"ာ": "ā", "ါ": "ā", "ိ": "i", "ီ": "ī", "ု": "u", "ူ": "ū", "ေ": "e", "ဲ": "ai"}
MEDIAL = {"ျ": "y", "ြ": "r", "ွ": "v", "ှ": "h"}
KILL = {"်", "္"}
SILENT = {"့", "း", "​", "‌", "‍"}
OTHER = {"၊": ",", "။": ".", "၌": "hnuik", "၍": "rva", "၏": "e"}
DIGIT = {chr(0x1040 + i): str(i) for i in range(10)}


def roman(s):
    s = unicodedata.normalize("NFC", s).replace("ော", "o").replace("ေါ", "o").replace("ဦ", "ū").replace("ည်", "ဉ်")   # 缅语词末 ည် 只写一个 ñ（巴利不会有 ည်）
    s = re.sub(r"(?<![\u1000-\u109F])ည", "ဉ", s)   # 词首 ည（缅语词，如 ညောင်）也只写一个 ñ
    out, pend = [], False          # pend：前一个辅音的固有元音 a 还没写出

    def flush():
        nonlocal pend
        if pend:
            out.append("a")
            pend = False

    for ch in s:
        if ch in CONS:
            flush()
            out.append(CONS[ch])
            pend = True
        elif ch in MEDIAL:
            out.append(MEDIAL[ch])
        elif ch == "o" or ch in VOWEL:
            out.append(VOWEL.get(ch, ch))
            pend = False
        elif ch in KILL:
            pend = False
        elif ch == "ံ":
            flush()
            out.append("ṃ")
        elif ch in SILENT:
            continue
        else:
            flush()
            out.append(INDEP.get(ch) or OTHER.get(ch) or DIGIT.get(ch) or ch)
    flush()
    return "".join(out)


def main():
    rows = list(csv.reader(open(TSV, encoding="utf-8"), delimiter="\t"))
    keep = [i for i, h in enumerate(rows[0]) if h not in COLS.values()]
    head = [rows[0][i] for i in keep]
    new = [[x for name in head for x in ([name, COLS[name]] if name in COLS else [name])]]
    for r in rows[1:]:
        out = []
        for name, v in zip(head, (r[i] for i in keep)):
            out.append(v)
            if name in COLS:
                out.append(roman(v))
        new.append(out)
    with open(TSV, "w", encoding="utf-8", newline="") as f:
        csv.writer(f, delimiter="\t", lineterminator="\n").writerows(new)
    print(f"{len(new) - 1} 行，加列：{'、'.join(COLS.values())}")


if __name__ == "__main__":
    main()
