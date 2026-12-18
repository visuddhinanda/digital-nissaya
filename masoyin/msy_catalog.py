"""抓取 Masoyin e-library（msy-elibrary.blogspot.com）三个 nissaya 书目页，整理成清单。

每页的正文是一串 MediaFire 链接，链接文字为“书名 (版本名)”或“书名 版本名”（版本名在书名之后）。
输出 reports/msy_catalog.tsv：类别、序号、链接文字、书名、版本名、MediaFire 链接、quick_key、建议文件名；
     masoyin/msy_editions.tsv：序号、文件名、版本名称（简表）
用法：python3 -I masoyin/msy_catalog.py
"""
import html
import pathlib
import re
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGES = {
    "mula": "https://msy-elibrary.blogspot.com/2020/06/blog-post.html",
    "attha": "https://msy-elibrary.blogspot.com/2020/12/blog-post.html",
    "tika": "https://msy-elibrary.blogspot.com/2020/12/blog-post_27.html",
}
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"
MY2AR = str.maketrans("၀၁၂၃၄၅၆၇၈၉", "0123456789")

# 括号里只是册次/编号、不是版本名的写法
VOLUME_ONLY = re.compile(r"^(ပ|ဒု|တ|စ|ပဉ္စ|ဆ|သတ္တ|[၀-၉0-9]+|ပထမ|ဒုတိယ|တတိယ|စတုတ္ထ)(တွဲ)?$")


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read().decode("utf-8", errors="replace")


def split_title(t):
    """返回 (书名, 版本名)。
    规则：最后一个括号里若不是纯册次即为版本名（去掉“-၁”“-ပ”之类册次后缀）；否则括号后剩余的词为版本名；
    书名中含“ဘာသာဋီကာ”而无其他版本名的，版本名记为 ဘာသာဋီကာ。书名中去掉版本名部分。"""
    t = re.sub(r"\s+", " ", t).strip()
    groups = list(re.finditer(r"\(([^()]*)\)", t))
    ed, span = "", None
    for g in reversed(groups):
        inner = g.group(1).strip()
        inner_ed = re.sub(r"\s*[-–]\s*([၀-၉0-9]+|ပ|ဒု|တ|စ)$", "", inner).strip()
        if inner_ed and not VOLUME_ONLY.match(inner_ed.replace(" ", "")):
            ed, span = inner_ed, (g.start(), g.end())
            vol = inner[len(inner_ed):].strip(" -–")
            break
    tail = t[groups[-1].end():].strip() if groups else ""
    if not ed and tail:
        ed, span, vol = tail, (groups[-1].end(), len(t)), ""
    if not ed and not groups:
        m = re.match(r"^(.*?(?:နိသျ|နိဿယ)\S*)\s+(.+)$", t)
        if m and not re.search(r"တွဲ|အုပ်", m.group(2)):
            return m.group(1).strip(), m.group(2).strip()
    if span:
        title = (t[:span[0]] + (f" ({vol})" if vol else "") + t[span[1]:]).strip()
    else:
        title = t
    if not ed and "ဘာသာဋီကာ" in t:
        ed = "ဘာသာဋီကာ"
    return re.sub(r"\s+", " ", title), ed


def main():
    rows = []
    for cat, url in PAGES.items():
        s = fetch(url)
        i = s.find("id='post-body")
        j = s.find("post-footer", i)
        body = s[i:j]
        n = 0
        for m in re.finditer(r'<a[^>]*href="(https?://www\.mediafire\.com/[^"]+)"[^>]*>(.*?)</a>', body, re.S):
            link = html.unescape(m.group(1))
            text = html.unescape(re.sub(r"<[^>]+>", "", m.group(2))).replace("\xa0", " ").strip()
            if not text:
                continue
            n += 1
            # 序号：链接前最近的“၀၀၁။”/“၀၀၁-”，没有则按顺序编号
            before = re.sub(r"<[^>]+>", "", body[max(0, m.start() - 300):m.start()])
            nums = re.findall(r"([၀-၉]{3})\s*[။-]", html.unescape(before))
            num = nums[-1].translate(MY2AR) if nums else f"{n:03d}"
            qk = re.search(r"/file/([^/]+)", link)
            title, ed = split_title(text)
            fname = f"{cat}/{num}-{re.sub(r'[\\\\/:*?\"<>|]', '_', text)}.pdf"
            rows.append([cat, num, text, title, ed, link, qk.group(1) if qk else "", fname])
    with open(ROOT / "reports/msy_catalog.tsv", "w", encoding="utf-8") as f:
        f.write("类别\t序号\t链接文字\t书名\t版本名\tmediafire\tquick_key\t文件名\n")
        for r in rows:
            f.write("\t".join(r) + "\n")
    with open(ROOT / "masoyin/msy_editions.tsv", "w", encoding="utf-8") as f:   # 简表：序号、PDF 文件名、版本名称
        f.write("序号\t文件名\t版本名称\n")
        for i, r in enumerate(rows, 1):
            f.write(f"{i}\t{r[7]}\t{r[4]}\n")
    from collections import Counter
    print(Counter(r[0] for r in rows), "无版本名:", sum(1 for r in rows if not r[4]))


if __name__ == "__main__":
    main()
