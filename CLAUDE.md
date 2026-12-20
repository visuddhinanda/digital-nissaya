# CLAUDE.md

本仓库是 IAPT「数字 Nissaya 项目」的资料库：收集缅文 nissaya（巴利文献缅文逐词解释）的电子文本、扫描本元数据和书目，目标是把它们以 Unicode 与第六次结集巴利文本逐句对照、录入 WikiPali。项目背景见 `README.md`、`nissaya.md`、`项目计划书.md`。

## 目录与数据源

| 路径 | 内容 | 要点 |
|---|---|---|
| `bio/NsyData/*.txt` | 手工录入的 nissaya，**Zawgyi 编码**（字节是 UTF-8，但字形是 Zawgyi），未完成校对 | 125 个文件，编号 001–159 有缺号。**不要改动**，只作原始件 |
| `bio/NsyUni/*.txt` | 同上转成 Unicode 的版本，123 个（与 NsyData 一一对应，少两个 .sh） | 比对一律用这里 |
| `bio/NsyMd/*.md` | bio 转成 WikiPali nissaya 格式的 markdown（`analysis/bio_to_nissaya.py` 生成，**提交**），格式同 pmp 的 md | 转码修正：参照 NsyData 逐行修 NsyUni 的转换残留（ဉ 前多插的空格、ေ 写在 ဿ ဩ ဥ ဣ ဧ 之前、႖ ႍ ႋ 漏转、RLM 等），录入错字不改；`(နှာ-N)`、`ဝ၃၅+ဝ၃၆+` 类数字标记作页码保留；`+ဝN … _ဝN` 排版代码去掉（ဝ၄/ဝ၅ 标题行作 `##`）；`%` 行去掉 |
| `bio/NsyData/*.sh` | 编码检查/转换脚本（`iconv`，并非 Zawgyi→Unicode 转换器） | |
| `html-nissaya/` | 从 palimyanmarpitaka.blogspot.com 下载的 HTML 转成的 markdown | 律藏根本 5 本 + 义注 + 律复注（Vajirabuddhi、Vimativinodanī）+ 清净道论大复注 2 册；`ocr-toc.md` 是该站完整目录 |
| `nissaya-app/` | nissaya App 内 289 个扫描 PDF 的前两页截图（封面+版权页）与 `manifest.tsv` | `manifest.tsv` 给出 id、版本名（寺院/作者本）、所注典籍、总页数；详见 `nissaya-app/README.md` |
| `nissaya-app/mula.md` `attha.md` `tika.md` | nissaya-app 扫描本的书目表：按根本/义注/复注列出，含 pali-10101 式 ID、版本名（罗马转写）、页数、WikiPali 链接/channel | 原在根目录 |
| `book_info.md` | 项目书目 | |
| `masoyin/` | Masoyin 电子图书馆书目：`msy-elibrary-*.txt`（编号 + 转写书名 + 版本名）、`msy_editions.tsv`（序号、PDF 文件名、版本名称，取自 `reports/msy_catalog.tsv`） | |
| `paper-book.md` `leaved.md` | 已有纸质书 / 缺纸质书清单 | |
| `*.xlsx` `统计表.xlsx` `版本名词分类汇总.txt` | 早期统计表、版本名频次 | |

| `palimyanmarpitaka/` | palimyanmarpitaka 全量下载（2026-12-05）：`raw/<id>.html` 396 个原始文件 + `nissaya_downloads.json`（书目）+ `nissaya_editions.json`（版本标签、巴利页范围） | 来源 `https://sayadawtejinda.github.io/tipitaka/data/<id>.html`（博客页的下载按钮指向此处）。无版本后缀的 id 为基础本（标签 `မူလနိဿယ`），`_sheetNNN`/`_bhurakyi` 等为带版本名的本子 |

| `masoyin/msy-pdf/` | Masoyin e-library 扫描 PDF（334 个，MediaFire），**不提交**（.gitignore） | `masoyin/msy_download.py` 下载；本服务器 IP 被 MediaFire 的 Cloudflare 拦截，需在普通网络的电脑上下载 |
| `masoyin/msy-ocr/` | 上述 PDF 前 3 页的缅文 OCR（`masoyin/msy_ocr.sh`），**提交** | 书目与版本名见 `reports/msy_catalog.tsv`（`masoyin/msy_catalog.py` 从三个书目页抓取） |

## 数据来源要点

- palimyanmarpitaka 的带版本本子里有两种页码：`[စာမျက်နှာ-N]` = 巴利原文页，`(နိဿယစာအုပ် စာမျက်နှာ N)` = nissaya 纸本页。
- bio 绝大多数文件 ≈ palimyanmarpitaka 基础本（同一底本，包含度 0.85–0.98），见 `reports/bio_vs_pmp.tsv`。
- WikiPali 一级章节完成度：`GET https://next.wikipali.cc/api/v3/tipitaka-chapter-channels/{book}/{para}?per_page=200`，(book, para) 取自 `wikipali books`；筛 `channel.type=nissaya`、`lang=my`。不要用子章节进度拼接。`wikipali versions` 不含进度。
- **Bhāsāṭīkā（ဘာသာဋီကာ，马哈甘达勇本）的根本 nissaya 不逐句全注**：纸质原版只覆盖约 20–30% 的巴利句子；**义注的 Bhāsāṭīkā（ဘာဋီ）则是全注**，覆盖完整（均为用户提供的知识）。所以 Bhāsāṭīkā 根本在 WikiPali 上完成度 0.2–0.3 左右可能已是全本，不能据此判定“录入不全”；与其他版本比包含度、覆盖率时也要考虑这一点。
- WikiPali 正文只抽样提取（`wikipali get --channel`），不要全量拉取。
- 版本比对结论见 `reports/版本比对报告.md`（由 `analysis/report_template.md` + `analysis/build_report_tables.py` 生成）。要点：palimyanmarpitaka 带版本本子的标签与 nissaya-app 截图一致（112/114），可当版本证据；判同一版本用 **20 字片段**包含度（同版本 0.4–0.7，异版本 ≤0.1），8 字片段会被共用的巴利原文干扰。
- 判定两个 nissaya 是否同一版本，证据优先级：段落释文对照（`analysis/passage_check.py`，≥0.70 同版本，0.55–0.70 相近，<0.55 不同）> 截图 > 20 字片段。最终结论在 `reports/text_edition_final.tsv`。归并版本名时忽略册次和“မူ”，ဘာဋီ = ဘာသာဋီကာ。
- 用 msy PDF 补版本（脚本都在 `masoyin/`，见 `masoyin/README.md`）：`msy_download.py` → `msy_ocr.sh` → `masoyin/msy_match.py`（输出 `reports/msy_edition_suggest.tsv`）。待定版本的基础本（律藏 / 中部 / 相应部 / 增支 / 双论根本等）在 msy 书目中多有 palimyanmarpitaka 没有的 မိုးထိ 本，是首要候选。
- bio 与 palimyanmarpitaka 重复的书：默认以 palimyanmarpitaka 为底本，131、138、141、019 例外，取 bio（依据：同版本第三份录入作见证本投票，见报告 5.6 节和 `reports/bio_vs_pmp_choice.tsv`）。无论取哪一版，都用另一版补大段漏文。
- 115:3（本生义注第六册 ဒန့်တိုင်，bio 125 / pmp `attha_ku_zat_06_sheet151–157`）、109:3（所行藏义注，bio 119 / pmp sheet150）的质量评估见 `palimyanmarpitaka/质量评估.md`：pmp 照 nissaya-app 098–104 这套印本录入，但补全了原书只写词尾的简写、改了巴利读法和拼写；bio 更贴近原书，有漏录和错字。
- 文件版本表：`palimyanmarpitaka/edition_table.tsv`、`bio/edition_table.tsv`（序号、文件名、书名罗马化、版本名罗马化（去卷号）、版本依据：网站标签 / 截图确认 / 文本比对推测 / 相近未确认 / 未知），由 `analysis/file_edition_tables.py` 生成；这两个是原始目录里仅有的生成文件，版本结论变了要重跑。
- 上传计划：`analysis/edition_inventory.py` → `analysis/bio_pmp_union.py`（bio 被同章节 pmp 合起来的包含度，约 5 分钟）→ `analysis/pmp_pair_overlap.py`（同章节 pmp 两两包含度，约 5 分钟）→ `analysis/upload_plan.py` → `reports/上传计划.md`、`reports/upload_plan.tsv`、`bio/README.md`、`palimyanmarpitaka/README.md`（每个文件的版本、比对结果、上传顺序）。版本结论变了要重跑。
- **上传原则（用户决定，2026-12-19）**：
  - palimyanmarpitaka **全部**对齐后上传。顺序：① WikiPali 没有这本书 → ② 有这本书但没有这个版本 → ③ 有这个版本但完成度低 → ④ 其余。
  - bio **不全部**上传：与 WikiPali 现有文本或 palimyanmarpitaka 几乎相同的不传，其余上传，顺序与 palimyanmarpitaka 相同。质量优于 palimyanmarpitaka 的 bio（报告 5.6，`reports/bio_vs_pmp_choice.tsv` 建议取 bio：131、138、141、019）一律上传。
  - “几乎相同”：bio 被同章节全部 pmp 文件合起来包含 ≥ 0.90，或某个完成度 ≥ 50% 的 WikiPali channel 样本被该 bio 包含 ≥ 0.90（`upload_plan.py` 的 `NEAR_SAME`）。
  - palimyanmarpitaka 同一章节、同一版本有几个文件（如 214:2162 的 `mula_vi_02` 与 `mula_vi_02_bhurakyi`）：每批只传 md 较大的，与它重复的标“暂不上传”并注明原因（用户定，2026-12-19）。重复 = 8 字片段包含度任一方向 ≥ 0.35；两个都是带版本后缀的本子（多为分册）时要 ≥ 0.8。分册互不重复，都上传；版本未知 / 未确认的不合并。两两包含度见 `reports/pmp_pair_overlap.tsv`（`analysis/pmp_pair_overlap.py`）。
  - palimyanmarpitaka 基础本（无版本后缀）与带版本的本子分开上传（用户定，2026-12-20）：计划表来源记 `palimyanmarpitaka-base`，上传到用户建的 `pmp-base-` 前缀 channel；两者不互判同版本重复。同一章节有带版本的本子时 sheet 优先，基础本移到最后一批；只有基础本的章节，基础本按原批次；用户指定基础本优先的章节（`upload_plan.py` 的 `PREFER_BASE`，现为双论 78:3、79:3、80:3）反过来，基础本按原批次、sheet 本移到最后一批；同一批里几个 sheet 版本只留较大的（同版本分册合计），其余移到最后一批。依据：扫描本对照（根本）显示 sheet 本逐页照印本录入（纸本页码、换页位置与 PDF 一致，一个 sheet 编号 = 一册印本，含几部巴利书时按书拆成几个文件），基础本是展开省略、补全简写、删别解、改短释义的改编本。版本未知的基础本每本单独建 channel；bio 另建 `bio-` channel。
  - 纸本分册按段落切开，不会两册注同一句；`nissaya_align.py upload` 登记每个 channel 已写的句子（`work/align/uploaded/`），遇到别的文件已写过的句子默认拒绝（多半是对齐错误），人工确认后 `--merge` 合并再写。
  - 移到最后一批的行，备注写“原属第 N 批”。
  - 用户直接指定批次的文件写在 `upload_plan.py` 的 `FORCE_TIER`，最后施加、优先于自动规则。现为律藏根本：bhāsāṭīkā 本（`mula_vi_0*_bhasatika`）第 4 批，其余 sheet 本（pakhokku、bhurakyi、sheet006/007/009/010/012）第 1 批。
- palimyanmarpitaka → WikiPali nissaya 格式：`analysis/pmp_to_nissaya.py` 输出 `palimyanmarpitaka/NsyMd/<id>.md`（**提交**，约 1.2 GB）。格式与 WikiPali 现有 channel 相同：一行一个词条 `巴利= 释义။`，段号单独一行，段落间空一行；解说中的强调粗体写成 `**…**`，原文星号、反引号转义为 `\*`、`\``。页码（`[စာမျက်နှာ-N]`、`(နိဿယစာအုပ် စာမျက်နှာ N)`）默认原样保留，写成行内代码 `` `[စာမျက်နှာ-N]` ``：落在行内的（巴利词、释义、解说文字，包括词中间）一律原位嵌入，两边加空格；落在两行之间的单独一行；不插空行（原文被页码切开的满页正文段落直接相连，不补空格）（`--no-pages` 去掉）。不在 `<p>` 里的裸文本、漏写闭合标签的 `<h3>` 也已处理。`analysis/pmp_md_check.py` 核对 md 与 HTML：去掉 ၊（分隔符）后缅文字符逐字相同、页码个数与顺序相同、页码位置与原文完全相同（254,896 个全部同位）。释义为空的行（`ဘဂဝါ= `）约 18 万行，主要来自 Bhāsāṭīkā 根本（只注部分词）和发趣论的列表式本子（`mula_bi_07_*_sheet075`），推测是原书体例，未逐条核对。
- 对齐上传：`analysis/nissaya_align.py`（`chunk <文件>` 或 `chunk --tier N --source pmp` 只切块不调 LLM，结果 `work/chunks/<来源>/<文件>.tsv` **提交**，align 按它的块边界对齐；`queue` / `run -j 3` / `align <pmp:id|bio:n>` / `check` / `show --chunk N` / `upload --channel X [--yes]`）。巴利原文按章取自 WikiPali（缓存 `work/align/pali/`，不提交），每块约 5000 个巴利字符，`claude -p` 只输出每句的起始行号（Sonnet，第 3 次重试起 Opus），脚本核对单调、md 非空行恰好覆盖一次、与稀有词锚点吻合 ≥ 0.7；中间结果在 `work/align/<来源>/<文件>/`（`chunks/` 每次调用的回答与提示词，`state.json`、`result.json`、`upload.json`、`qa.tsv`）。队列先 pmp 后 bio，按上传计划四级，同级 book 倒序（律藏在前）。`upload` 默认只 `--dry-run`。测试成本约 $0.18/块（约 500 行 md）。对齐模型：比较后用 Opus（`--model opus`，切分更准，约 $0.24/块），每次调用记录实际模型 ID（`chunks/*.json` 的 `models`），上传署名要用同一模型身份。锚点词须在巴利原文与 md 两边都罕见（≤ 3 次，重复套语里的词不作锚点）；对齐区间按首末锚点外的 md 行数向前后推算；`next` 定义为本块末句释义之后的第一行（下一句可能被省略）。`review <文件> -n 60 --model opus`：覆盖度统计 + 抽样请 LLM 复核切分 → `review.md`。
  - 已上传的文件：对齐目录 `work/align/<来源>/<文件>/`（除 `upload_merged.json`）与 channel 登记 `work/align/uploaded/` **提交**，作为上传记录；未上传的、测试用的（`_cmp_*`）不提交。
  - 上传进度：217:3 附随 `mula_vi_05_sheet012` → sacchim（f243a5dc），3637 句，claude-opus-5-5，2026-12-20（抽样复核 60 句 9 句有问题，用户同意照传）。
- 上传用的 channel（用户指定，按版本一一对应，陆续补充）：`reports/upload_channels.tsv`（版本、罗马化、channel 名、channel_uid）。目前有 မိုးထိ、ဘာသာဋီကာ、ဗားကရာ、အရှင်နန္ဒမေဓာ、ရှေး、ဘုရားကြီး、ပခုက္ကူ、ဝေယံဘုံသာ、စံကျောင်း、သစ်ဆိမ့် 十个，都是 pmp 用。没有列出的版本还没有 channel，不要自己建或挑。
- 基础本版本复核（2026-12-20）：`analysis/base_vs_sheet.py`（基础本与同章节带标签本子逐词条对照，两边各出现一次的巴利词作锚点，比释义相同率 → `reports/base_vs_sheet.tsv`）→ `analysis/base_edition_llm.py`（抽 6 处并排给 Sonnet 判 same/different/unsure → `reports/base_edition_llm.tsv`，约 $3）。校准：同版本释义相同率根本 0.40–0.51、义注 0.5–0.85，不同版本 ≤ 0.25；pmp sheet 本录入时有补全简写、换同义词等修订，不能因零星措辞差异判为不同版本。结论尚未写回 `text_edition_final.tsv` / 上传计划。
- WikiPali 部分 channel 名与文本不符（如增支根本 `sāsanāre` 实为 ဦးပညိဿရမူ），引用 channel 名前先查报告第 4.2 节。

## 文本格式差异（比对时必须先归一化）

- **巴利/缅文分隔符**：bio 用 `~`（`အရဟတော~ ပူဇော်...၊`），html-nissaya 用 `=`（`အရဟတော= ...။`），且 html 每个词条独占一行。
- **词条结束标点**：bio 多用 `၊`，html 多用 `။`。
- **页码标记**：bio 为 `(နှာ-၁)`；html 为 `[စာမျက်နှာ-၁](...#M1.0001)` 链接。页码是确定纸本版本的关键证据。
- bio 中有录入用的排版标记，如 `+ဝ၅ ... _ဝ၅`（标题）、`ဝဝ၁+`、`၁၈၆++`，比对前需剔除。
- html 有 blogger 的作者行、链接等噪声；文件中可能混有非本站内容（如 `parajika/[a-006]...pārājikabhāsāṭīkā(2).txt`、`tika/ဝဇိရဗုဒ္ဓိဋီကာနိဿယ*.txt/html`），使用前先确认来源。
- 缅文 Unicode 规范化：比较前做 NFC，并注意 Zawgyi 转换残留（如 `ဉ္စ` 被拆成 `ဉ ္စ`、`ပ ဉှာ` 之类空格）。

## 版本（edition）概念

同一部巴利典籍常有多个 nissaya「版本」，以寺院或作者命名：如 ဘုရားကြီးမူ (bhurākrī)、ပခုက္ကူမူ、မိုးထိမူ (miuthi)、ဘာသာဋီကာ (bhāṭī, 马哈甘达勇西亚多)、သာသနာရေးမူ 等。判断一个电子文本属于哪个版本，依据：书首/书尾题记、页码范围与 `nissaya-app/manifest.tsv` 的「总页数」、封面截图上的书名与出版信息、msy-elibrary 书目。

## 工作约定

- 原始资料（`bio/`、`html-nissaya/`、`nissaya-app/`、`palimyanmarpitaka/`）只读（例外：`bio/NsyMd/`、`bio/README.md`、`palimyanmarpitaka/NsyMd/`、`palimyanmarpitaka/README.md`、两个 `edition_table.tsv` 等生成文件）；脚本放 `analysis/`，中间结果放 `work/`（OCR、API 缓存），产出清单和报告放 `reports/`。
- 判断版本时把 WikiPali 完成度也作为指标：WikiPali 某书完成度过低可能是录入不全，若 bio / palimyanmarpitaka 有同版本的 nissaya，可考虑用来补全。
- Python 处理缅文时始终 `encoding="utf-8"`，并做 `unicodedata.normalize("NFC", …)`。
- 查询 WikiPali 现有资源用本机 `wikipali` CLI（`books`、`versions`、`toc`、`channels` 等子命令），只读，不写入。
- 报告用中文；书名同时给缅文与巴利转写。
