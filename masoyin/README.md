# Masoyin e-library nissaya 扫描本

[Masoyin e-library](https://msy-elibrary.blogspot.com/) 的三个书目页列出了 334 本 nissaya 扫描 PDF（存放在 MediaFire）：

| 类别 | 书目页 | 本数 |
|---|---|---|
| mula（根本） | https://msy-elibrary.blogspot.com/2020/06/blog-post.html | 147 |
| attha（义注） | https://msy-elibrary.blogspot.com/2020/12/blog-post.html | 152 |
| tika（复注） | https://msy-elibrary.blogspot.com/2020/12/blog-post_27.html | 35 |

这些扫描本的用途：用每本 PDF 的前 3 页（封面、版权页，常有版本名）做 OCR，拿去和 bio / palimyanmarpitaka 的电子文本比对，给**版本未定**的电子文本补上版本名。

## 目录内容

| 文件 | 内容 |
|---|---|
| `msy-elibrary-*.txt` | 早期整理的书目（编号 + 书名 + 版本名），`-my` 为缅文，其余为罗马转写 |
| `msy_editions.tsv` | 简表：序号、PDF 文件名、版本名称（33 本书目里没写版本名，留空） |
| `msy_catalog.py` | 抓三个书目页 → `reports/msy_catalog.tsv`（类别、序号、链接文字、书名、版本名、MediaFire 链接、文件名）和 `msy_editions.tsv` |
| `msy_download.py` | 按书目下载 PDF → `msy-pdf/<类别>/<序号>-<书名>.pdf` |
| `msy_ocr.sh` | 每本 PDF 前 3 页导出图片并做缅文 OCR → `msy-ocr/<类别>/<序号>-<书名>_p1..3.txt` |
| `msy_match.py` | OCR 文本与电子文本比对，给版本未定的文本提建议 → `reports/msy_match.tsv`、`reports/msy_edition_suggest.tsv` |

数据目录也在本目录下：

- `msy-pdf/`：下载的 PDF，**不提交**（已在 `.gitignore`）。
- `msy-ocr/`：OCR 文本，**提交**。

这两个目录原来在仓库根目录。已经在根目录下载过 PDF 的机器，`git pull` 后执行一次 `mv msy-pdf msy-ocr masoyin/`（没有的目录忽略报错）即可，已下载的文件不会重下。根目录的 `msy-pdf/` 仍留在 `.gitignore` 里，防止迁移前误提交。

## 流程

在仓库根目录运行：

```bash
python3 -I masoyin/msy_catalog.py     # 1. 抓书目（已抓过，书目页没变就不用重跑）
python3 masoyin/msy_download.py       # 2. 下载 PDF
masoyin/msy_ocr.sh 4                  # 3. PDF 前 3 页 → 图片 → OCR（参数为并行数，默认 2）
git add masoyin/msy-ocr && git commit        #    提交 OCR 结果
python3 -I masoyin/msy_match.py       # 4. 比对，生成补版本建议
```

之后把 `reports/msy_edition_suggest.tsv` 中确认的版本补进 `reports/text_edition_final.tsv`，再重跑 `analysis/edition_inventory.py` 和 `analysis/upload_plan.py` 更新上传计划。

### 2. 下载

```bash
python3 masoyin/msy_download.py --list          # 只列出将要下载的文件
python3 masoyin/msy_download.py --limit 5       # 试下前 5 个
python3 masoyin/msy_download.py --only tika     # 只下一类（mula / attha / tika）
python3 masoyin/msy_download.py                 # 全部
```

- MediaFire 有 Cloudflare 防护，服务器 / 机房 IP 常被拦。**请在普通家用网络的电脑上运行**；被拦时脚本会提示并跳过。
- 已下载完整的文件会跳过；中断的 `.part` 文件会续传；失败的记入 `msy-pdf/_failed.tsv`，重跑即可补下。
- 只用 Python 标准库，不需要安装别的包。

### 3. 导出图片并 OCR

需要：

```bash
sudo apt install poppler-utils tesseract-ocr tesseract-ocr-mya     # Debian / Ubuntu
brew install poppler tesseract tesseract-lang                     # macOS
```

- 用 `pdftoppm` 把每本 PDF 的第 1–3 页渲染成 300 dpi 灰度 PNG，再用 `tesseract -l mya` 识别。
- 页图只放在临时目录，识别完即删除，不保留。
- 已有 OCR 结果的 PDF 会跳过，可以中断后重跑；不足 3 页的 PDF 记为已完成。

### 4. 比对

`msy_match.py` 把 OCR 文本切成 6 字片段，在 bio / palimyanmarpitaka 每个文件中按约 2 页的局部窗口计分（命中片段数 / OCR 片段数）。某个版本未定的文本，如果某本 PDF 对它的得分达到该 PDF 最高得分的 60% 以上、且绝对得分 ≥ 0.12，就建议它的版本 = 该 PDF 在书目中的版本名。书目里没写版本名的 PDF 只列出匹配结果，不提建议。
