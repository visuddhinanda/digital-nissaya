"""批量下载 Masoyin e-library 的 nissaya 扫描 PDF（MediaFire）。

清单：reports/msy_catalog.tsv（masoyin/msy_catalog.py 生成）
保存：masoyin/msy-pdf/<类别>/<序号>-<链接文字>.pdf    （masoyin/msy-pdf/ 已加入 .gitignore，不提交）
做法：打开 MediaFire 文件页 → 取下载按钮直链（href 或 data-scrambled-url）→ 下载；
     已存在且完整的文件跳过；中断的 .part 文件按 Range 续传；失败的记入 masoyin/msy-pdf/_failed.tsv。
注意：MediaFire 有 Cloudflare 防护，服务器 / 机房 IP 常被拦（返回 403 或空页面）。
     请在普通家用网络的电脑上运行；被拦时脚本会提示并跳过，不会反复重试。

用法：python3 masoyin/msy_download.py                 全部
     python3 masoyin/msy_download.py --only tika     只下某一类（mula / attha / tika）
     python3 masoyin/msy_download.py --limit 5       试下前 5 个
     python3 masoyin/msy_download.py --list          只列出将要下载的文件
"""
import argparse
import base64
import csv
import html
import http.cookiejar
import pathlib
import re
import sys
import time
import urllib.error
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "masoyin/msy-pdf"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
HEADERS = {"User-Agent": UA, "Accept": "text/html,application/xhtml+xml,*/*;q=0.8", "Accept-Language": "en-US,en;q=0.9"}

jar = http.cookiejar.CookieJar()
opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(jar))


def get(url, headers=None, timeout=60):
    req = urllib.request.Request(url, headers={**HEADERS, **(headers or {})})
    return opener.open(req, timeout=timeout)


def direct_link(page_url):
    with get(page_url) as r:
        s = r.read().decode("utf-8", errors="replace")
    if not s.strip():
        raise RuntimeError("MediaFire 返回空页面（多半被 Cloudflare 拦截）")
    m = re.search(r'id="downloadButton"[^>]*?(?:href="(https?://download[^"]+)"|data-scrambled-url="([^"]+)")', s) \
        or re.search(r'(?:href="(https?://download\d*\.mediafire\.com/[^"]+)"|data-scrambled-url="([^"]+)")', s)
    if not m:
        if "File Removed" in s or "file you requested could not be found" in s.lower():
            raise RuntimeError("MediaFire 上文件已删除")
        raise RuntimeError("页面中找不到下载按钮")
    if m.group(1):
        return html.unescape(m.group(1))
    return base64.b64decode(m.group(2)).decode("utf-8")


def download(url, dest):
    part = dest.with_suffix(dest.suffix + ".part")
    done = part.stat().st_size if part.exists() else 0
    hdr = {"Range": f"bytes={done}-"} if done else {}
    with get(url, hdr, timeout=120) as r:
        ctype = r.headers.get("Content-Type", "")
        if "html" in ctype:
            raise RuntimeError(f"直链返回的是网页（{ctype}），不是 PDF")
        mode = "ab" if done and r.status == 206 else "wb"
        with open(part, mode) as f:
            while True:
                chunk = r.read(1 << 20)
                if not chunk:
                    break
                f.write(chunk)
    with open(part, "rb") as f:
        if f.read(5) != b"%PDF-":
            raise RuntimeError("下载内容不是 PDF")
    part.rename(dest)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", choices=["mula", "attha", "tika"])
    ap.add_argument("--limit", type=int)
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--sleep", type=float, default=3.0, help="每个文件之间暂停秒数")
    a = ap.parse_args()
    rows = list(csv.DictReader(open(ROOT / "reports/msy_catalog.tsv", encoding="utf-8"), delimiter="\t"))
    if a.only:
        rows = [r for r in rows if r["类别"] == a.only]
    if a.limit:
        rows = rows[:a.limit]
    OUT.mkdir(exist_ok=True)
    failed = []
    blocked = 0
    for i, r in enumerate(rows, 1):
        dest = OUT / r["文件名"]
        if a.list:
            print(dest.relative_to(ROOT), r["mediafire"])
            continue
        if dest.exists() and dest.stat().st_size > 0:
            continue
        dest.parent.mkdir(parents=True, exist_ok=True)
        print(f"[{i}/{len(rows)}] {r['文件名']}", flush=True)
        try:
            link = direct_link(r["mediafire"])
            download(link, dest)
            print(f"    ok  {dest.stat().st_size / 1e6:.1f} MB", flush=True)
            blocked = 0
        except (urllib.error.HTTPError, urllib.error.URLError, RuntimeError, TimeoutError, OSError) as e:
            msg = f"{getattr(e, 'code', '')} {e}".strip()
            print(f"    失败：{msg}", flush=True)
            failed.append((r["文件名"], r["mediafire"], msg))
            if "403" in msg or "空页面" in msg:
                blocked += 1
                if blocked >= 3:
                    print("连续 3 次被拦截（403 / 空页面）：本机网络被 MediaFire 拦截，请换一台普通网络下的电脑运行。", file=sys.stderr)
                    break
        time.sleep(a.sleep)
    if failed:
        with open(OUT / "_failed.tsv", "w", encoding="utf-8") as f:
            f.write("文件名\tmediafire\t原因\n")
            for x in failed:
                f.write("\t".join(x) + "\n")
        print(f"失败 {len(failed)} 个，见 masoyin/msy-pdf/_failed.tsv；重新运行会续传 / 重试。")


if __name__ == "__main__":
    main()
