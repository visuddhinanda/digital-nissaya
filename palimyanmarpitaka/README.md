# palimyanmarpitaka：palimyanmarpitaka.blogspot.com 的缅文 nissaya

本文件由 `analysis/upload_plan.py` 生成，版本结论或比对结果变了要重跑（见 `reports/上传计划.md`）。

## 目录

| 路径 | 内容 |
|-|-|
| `raw/<id>.html` | 全量下载的原始 HTML（2026-12-05，来源 `https://sayadawtejinda.github.io/tipitaka/data/<id>.html`），只读 |
| `NsyMd/<id>.md` | WikiPali nissaya 格式（`analysis/pmp_to_nissaya.py`，`analysis/pmp_md_check.py` 核对） |
| `nissaya_downloads.json` `nissaya_editions.json` | 书目；版本标签、巴利页范围 |
| `edition_table.tsv` | 文件版本表（`analysis/file_edition_tables.py`） |
| `质量评估.md` | 115:3、109:3 与 bio 的质量对比 |

无版本后缀的 id 是基础本（网站标签 မူလနိဿယ），`_sheetNNN`、`_bhurakyi` 等是带版本名的本子。带版本本子有两种页码：`[စာမျက်နှာ-N]` 巴利原文页，`(နိဿယစာအုပ် စာမျက်နှာ N)` nissaya 纸本页。

## 上传原则

palimyanmarpitaka 全部对齐后上传，按以下顺序：

1. WikiPali 没有这本书
2. WikiPali 有这本书，但没有这个版本
3. WikiPali 有这个版本，但完成度低（< 50%）
4. 其余（WikiPali 已有同版本，完成度 ≥ 50%）

同一章节、同一版本有几个文件时（如 214:2162 的 `mula_vi_02` 与 `mula_vi_02_bhurakyi`），每一批里只传文件较大的；按 md 大小从大到小，与已选文件重复的标“暂不上传”并注明原因（8 字片段包含度任一方向 ≥ 0.35，两个都是带版本后缀的本子时 ≥ 0.8）。分册之间不重复，都上传。版本未知或未确认的不合并。

同一章节在同一批里有几个版本时，只留文件较大的版本（同版本分册大小合计）在本批，其余移到最后一批（第 4 批），备注注明原属第几批。

- “WikiPali 没有这本书”：该章节没有完成度 ≥ 0.02 的缅文 nissaya channel。
- 同版本：channel 推断版本与该文件同名（不含“X?”），或 channel 样本与同版本文件 8 字片段包含度 ≥ 0.7。WikiPali 完成度为一级章节缅文 nissaya channel 的完成度。
- Bhāsāṭīkā 根本只注约 20–30% 的巴利句子，其 channel 完成度 ≥ 0.2 视为全本。
- “对应 bio”：以该文件为最相近目标的 bio 文件及双向包含度（`reports/bio_vs_pmp.tsv`）。bio 的上传判断见 `bio/README.md`。
- 一个文件对应几个 WikiPali 章节就有几行。

## 统计

| 上传顺序 | 行数 |
|-|-|
| 1. WikiPali 没有这本书 | 32 |
| 2. WikiPali 有这本书，但没有这个版本 | 78 |
| 3. WikiPali 有这个版本，但完成度低（< 50%） | 29 |
| 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | 243 |
| 暂不上传（同章节同版本重复） | 113 |
| 暂不能上传（WikiPali 无对应章节） | 4 |

## 版本

共 49 个版本（含“未知”）。归并版本名时去掉“မူ”和括注的册次、出版地，ဘာဋီ = ဘာသာဋီကာ，推测的版本（“X?”）算作 X，“未知（相近：X）”算作未知。每个文件只算一次，归入它要上传的章节中最靠前的一批（一个文件对应几个章节时，各章节的批次可能不同）；所有章节都因重复暂不上传的，计入“暂不上传（重复）”。

| 版本 | 罗马化 | 文件数 | 第 1 批 | 第 2 批 | 第 3 批 | 第 4 批 | 暂不上传（重复） | 暂不能上传（无章节） |
|-|-|-|-|-|-|-|-|-|
| မိုးထိ | miuthi | 97 | 2 | 5 | 3 | 42 | 45 |  |
| ဘာသာဋီကာ | bhāsāṭīkā | 79 | 4 | 2 | 5 | 49 | 19 |  |
| ဗားကရာ | bākarā | 19 |  | 7 |  | 5 | 7 |  |
| သာသနာရေး | sāsanāre | 14 |  |  | 2 | 9 | 3 |  |
| ဒန့်တိုင် | dantiuṅ | 13 |  |  | 7 | 6 |  |  |
| ဦးပညိဿရ | ūpaññissara | 13 |  |  | 1 | 12 |  |  |
| ပခုက္ကူ | pakhukkū | 11 |  | 9 |  | 2 |  |  |
| အရှင်နန္ဒမေဓာ | arhaṅnandamedhā | 10 | 7 |  |  | 3 |  |  |
| နေရင်း | neraṅ | 8 |  |  |  | 5 | 3 |  |
| ပြည် | prañ | 8 |  |  | 3 | 5 |  |  |
| ရှေး | rhe | 8 | 2 | 3 | 3 |  |  |  |
| ဂူကြီး | gūkrī | 6 |  | 6 |  |  |  |  |
| ညောင်ရမ်း | ñoṅram | 6 |  |  |  | 2 | 4 |  |
| ဦးဗုဓ် | ūbudh | 6 | 4 |  |  |  |  | 2 |
| မဟာဇေယျမင်းကျောင်း | mahājeyyamaṅkyoṅ | 5 | 1 |  | 1 | 3 |  |  |
| မအူ | maū | 5 |  | 5 |  |  |  |  |
| အရှင်ဣန္ဒာသဘ | arhaṅindāsabha | 4 |  |  |  | 2 | 2 |  |
| ပြာသာဒ် | prāsād | 4 |  |  |  | 4 |  |  |
| ရာဇဂုရု | rājaguru | 4 |  | 2 |  |  | 2 |  |
| ဘုရားကြီး | bhurākrī | 3 | 1 |  |  | 1 | 1 |  |
| ဘုံကျော် | bhuṃkyo | 3 |  | 1 |  | 1 | 1 |  |
| စံကျောင်း | caṃkyoṅ | 3 |  | 1 |  |  | 2 |  |
| ချောင်းကောက် | khyoṅkok | 3 |  |  |  | 1 | 2 |  |
| နပသ | napasa | 3 |  | 1 | 2 |  |  |  |
| သဇ္ဇနောဒယ | sajjanodaya | 3 |  | 1 |  | 2 |  |  |
| ဝေယံဘုံသာ | veyaṃbhuṃsā | 3 |  | 1 |  |  | 2 |  |
| အခြေပြု | akhrepru | 2 |  |  |  | 2 |  |  |
| ဆင်တဲ | chaṅtai | 2 |  |  |  | 2 |  |  |
| ကြာခံ | krākhaṃ | 2 |  |  |  | 2 |  |  |
| မဟာစည် | mahācañ | 2 |  |  |  | 2 |  |  |
| မလှိုင်ဆရာတော် | malhiuṅcharāto | 2 |  | 2 |  |  |  |  |
| မေဒိနီ | medinī | 2 |  | 2 |  |  |  |  |
| သင်္ဂဇာ | saṅgajā | 2 |  |  |  | 1 | 1 |  |
| ထနောင်းဝန်း | thanoṅvan | 2 |  | 1 |  |  | 1 |  |
| ညောင်ကန် | ñoṅkan | 2 |  |  | 2 |  |  |  |
| အဘယာရာမ | abhayārāma | 1 | 1 |  |  |  |  |  |
| အရှင်ပညာဓိက-ကင်္ခါဋီဟော | arhaṅpaññādhika-kaṅkhāṭīho | 1 |  |  |  | 1 |  |  |
| ဘာသာဋီကာ-အလင်္ကာ | bhāsāṭīkā-alaṅkā | 1 | 1 |  |  |  |  |  |
| bhāsāṭīkā-bhedacintā | bhāsāṭīkā-bhedacintā | 1 |  |  |  |  |  | 1 |
| bhāsāṭīkā-kaccāyanasāra | bhāsāṭīkā-kaccāyanasāra | 1 |  |  |  |  |  | 1 |
| ဗုဒ္ဓဝသအဋ္ဌကထာ နိဿယ | buddhavasaaṭṭhakathā nissaya | 1 |  |  |  | 1 |  |  |
| စည်ရှင် | cañrhaṅ | 1 |  |  |  | 1 |  |  |
| ဇယဝတီ | jayavatī | 1 |  | 1 |  |  |  |  |
| ပန်းကုံး | pankuṃ | 1 | 1 |  |  |  |  |  |
| ရှေးဆရာတော် | rhecharāto | 1 | 1 |  |  |  |  |  |
| သစ်ဆိမ့် | sacchim | 1 |  |  |  | 1 |  |  |
| သကျဓီတာ | sakyadhītā | 1 |  |  |  | 1 |  |  |
| အာဒိစ္စဝံသ | ādiccavaṃsa | 1 |  |  |  | 1 |  |  |
| 未知 | — | 24 | 2 | 17 |  | 5 |  |  |

### 第 1 批：WikiPali 没有这本书（12 个版本，27 个文件）

အရှင်နန္ဒမေဓာ（arhaṅnandamedhā，7）、ဘာသာဋီကာ（bhāsāṭīkā，4）、ဦးဗုဓ်（ūbudh，4）、မိုးထိ（miuthi，2）、ရှေး（rhe，2）、အဘယာရာမ（abhayārāma，1）、ဘုရားကြီး（bhurākrī，1）、ဘာသာဋီကာ-အလင်္ကာ（bhāsāṭīkā-alaṅkā，1）、မဟာဇေယျမင်းကျောင်း（mahājeyyamaṅkyoṅ，1）、ပန်းကုံး（pankuṃ，1）、ရှေးဆရာတော်（rhecharāto，1）、未知（未知，2）

### 第 2 批：WikiPali 有这本书，但没有这个版本（18 个版本，67 个文件）

ပခုက္ကူ（pakhukkū，9）、ဗားကရာ（bākarā，7）、ဂူကြီး（gūkrī，6）、မအူ（maū，5）、မိုးထိ（miuthi，5）、ရှေး（rhe，3）、ဘာသာဋီကာ（bhāsāṭīkā，2）、မလှိုင်ဆရာတော်（malhiuṅcharāto，2）、မေဒိနီ（medinī，2）、ရာဇဂုရု（rājaguru，2）、ဘုံကျော်（bhuṃkyo，1）、စံကျောင်း（caṃkyoṅ，1）、ဇယဝတီ（jayavatī，1）、နပသ（napasa，1）、သဇ္ဇနောဒယ（sajjanodaya，1）、ထနောင်းဝန်း（thanoṅvan，1）、ဝေယံဘုံသာ（veyaṃbhuṃsā，1）、未知（未知，17）

### 第 3 批：WikiPali 有这个版本，但完成度低（< 50%）（10 个版本，29 个文件）

ဒန့်တိုင်（dantiuṅ，7）、ဘာသာဋီကာ（bhāsāṭīkā，5）、မိုးထိ（miuthi，3）、ပြည်（prañ，3）、ရှေး（rhe，3）、နပသ（napasa，2）、သာသနာရေး（sāsanāre，2）、ညောင်ကန်（ñoṅkan，2）、မဟာဇေယျမင်းကျောင်း（mahājeyyamaṅkyoṅ，1）、ဦးပညိဿရ（ūpaññissara，1）

### 第 4 批：其余（WikiPali 已有同版本，完成度 ≥ 50%）（30 个版本，174 个文件）

ဘာသာဋီကာ（bhāsāṭīkā，49）、မိုးထိ（miuthi，42）、ဦးပညိဿရ（ūpaññissara，12）、သာသနာရေး（sāsanāre，9）、ဒန့်တိုင်（dantiuṅ，6）、ဗားကရာ（bākarā，5）、နေရင်း（neraṅ，5）、ပြည်（prañ，5）、ပြာသာဒ်（prāsād，4）、အရှင်နန္ဒမေဓာ（arhaṅnandamedhā，3）、မဟာဇေယျမင်းကျောင်း（mahājeyyamaṅkyoṅ，3）、အခြေပြု（akhrepru，2）、အရှင်ဣန္ဒာသဘ（arhaṅindāsabha，2）、ဆင်တဲ（chaṅtai，2）、ကြာခံ（krākhaṃ，2）、မဟာစည်（mahācañ，2）、ပခုက္ကူ（pakhukkū，2）、သဇ္ဇနောဒယ（sajjanodaya，2）、ညောင်ရမ်း（ñoṅram，2）、အရှင်ပညာဓိက-ကင်္ခါဋီဟော（arhaṅpaññādhika-kaṅkhāṭīho，1）、ဘုရားကြီး（bhurākrī，1）、ဘုံကျော်（bhuṃkyo，1）、ဗုဒ္ဓဝသအဋ္ဌကထာ နိဿယ（buddhavasaaṭṭhakathā nissaya，1）、စည်ရှင်（cañrhaṅ，1）、ချောင်းကောက်（khyoṅkok，1）、သစ်ဆိမ့်（sacchim，1）、သကျဓီတာ（sakyadhītā，1）、သင်္ဂဇာ（saṅgajā，1）、အာဒိစ္စဝံသ（ādiccavaṃsa，1）、未知（未知，5）

## 文件

| 文件 | 书名 | 版本 | 版本依据 | WikiPali 章节 | WikiPali 最高完成度 | WikiPali 同版本完成度 | 与 WikiPali 最接近的 channel（包含度，完成度） | 对应 bio（bio⊂pmp / pmp⊂bio） | 上传顺序 | 备注 |
|-|-|-|-|-|-|-|-|-|-|-|
| mula_vi_01 | pārājikapāḷi | bhurākrīmū? | 文本比对推测（相近，未确认） | 213:3 | 0.51 | 0.51 | bhurākrī（1.00，0.51） | 001（0.945 / 0.979） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：bhurākrī 0.51 |
| mula_vi_01_pakhokku | pārājikapāḷi | pakhukkūmū | 网站标签 | 213:3 | 0.51 | 无同版本 | bhurākrī（0.64，0.51） |  | 2. WikiPali 有这本书，但没有这个版本 |  |
| mula_vi_01_bhurakyi | pārājikapāḷi | bhurākrīmū | 网站标签 | 213:3 | 0.51 | 无同版本 | bhurākrī（0.68，0.51） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | 原属第 2 批；同章节第 2 批已有较大的另一版本 mula_vi_01_pakhokku（5.3 MB，本版本 3.1 MB），移到最后一批 |
| mula_vi_01_bhasatika | pārājikapāḷi | bhāsāṭīkā | 网站标签 | 213:3 | 0.51 | 1.00 | Bhāsāṭīkā-ဘာသာဋီကာ（0.90，0.37） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.37 |
| mula_vi_02 | pācittiyapāḷi | bhurākrīmū | 截图确认 | 214:3 | 0.34 | 无同版本 | Bhāsāṭīkā-ဘာသာဋီကာ（0.36，0.34） | 002（0.960 / 0.973） | 2. WikiPali 有这本书，但没有这个版本 | 同章节同版本的 mula_vi_02_bhurakyi 暂不上传（重复） |
| mula_vi_02 | pācittiyapāḷi | bhurākrīmū | 截图确认 | 214:2162 | 无 | 无同版本 | — | 002（0.960 / 0.973） | 1. WikiPali 没有这本书 | 同章节同版本的 mula_vi_02_bhurakyi 暂不上传（重复） |
| mula_vi_02_bhurakyi | pācittiyapāḷi | bhurākrīmū | 网站标签 | 214:3 | 0.34 | 无同版本 | Bhāsāṭīkā-ဘာသာဋီကာ（0.39，0.34） |  | 暂不上传（原属第 2 批） | 同章节同版本重复：上传较大的 mula_vi_02（5.4 MB，本文件 3.1 MB；本文件⊂它 0.52，它⊂本文件 0.45） |
| mula_vi_02_bhurakyi | pācittiyapāḷi | bhurākrīmū | 网站标签 | 214:2162 | 无 | 无同版本 | — |  | 暂不上传（原属第 1 批） | 同章节同版本重复：上传较大的 mula_vi_02（5.4 MB，本文件 3.1 MB；本文件⊂它 0.52，它⊂本文件 0.45） |
| mula_vi_02_bhasatika | pācittiyapāḷi | bhāsāṭīkā | 网站标签 | 214:3 | 0.34 | 1.00 | Bhāsāṭīkā-ဘာသာဋီကာ（0.86，0.34） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.34 |
| mula_vi_02_bhasatika | pācittiyapāḷi | bhāsāṭīkā | 网站标签 | 214:2162 | 无 | 无同版本 | — |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | 原属第 1 批；同章节第 1 批已有较大的另一版本 mula_vi_02（5.4 MB，本版本 3.3 MB），移到最后一批 |
| mula_vi_03 | mahāvaggapāḷi | veyaṃbhuṃsāmū | 截图确认 | 215:3 | 0.18 | 无同版本 | နိဿယ-2（0.52，0.16） | 003（0.957 / 0.977） | 2. WikiPali 有这本书，但没有这个版本 | 同章节同版本的 mula_vi_03_sheet007、mula_vi_03_sheet006 暂不上传（重复） |
| mula_vi_03_sheet006 | mahāvaggapāḷi | veyaṃbhuṃsāmū | 网站标签 | 215:3 | 0.18 | 无同版本 | နိဿယ-2（0.51，0.16） |  | 暂不上传（原属第 2 批） | 同章节同版本重复：上传较大的 mula_vi_03（6.3 MB，本文件 2.0 MB；本文件⊂它 0.48，它⊂本文件 0.28） |
| mula_vi_03_bhasatika | mahāvaggapāḷi | bhāsāṭīkā | 网站标签 | 215:3 | 0.18 | 0.18 | နိဿယ-2（0.94，0.16） |  | 3. WikiPali 有这个版本，但完成度低（< 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.18 |
| mula_vi_03_sheet007 | mahāvaggapāḷi | veyaṃbhuṃsāmū | 网站标签 | 215:3 | 0.18 | 无同版本 | Bhāsāṭīkā-ဘာသာဋီကာ（0.30，0.18） |  | 暂不上传（原属第 2 批） | 同章节同版本重复：上传较大的 mula_vi_03（6.3 MB，本文件 2.3 MB；本文件⊂它 0.47，它⊂本文件 0.29） |
| mula_vi_04 | cūḷavaggapāḷi | caṃkyoṅmū | 截图确认 | 216:3 | 0.30 | 无同版本 | Bhāsāṭīkā-ဘာသာဋီကာ（0.33，0.30） | 004（0.961 / 0.979） | 2. WikiPali 有这本书，但没有这个版本 | 同章节同版本的 mula_vi_04_sheet009、mula_vi_04_sheet010 暂不上传（重复） |
| mula_vi_04_bhasatika | cūḷavaggapāḷi | bhāsāṭīkā | 网站标签 | 216:3 | 0.30 | 1.00 | Bhāsāṭīkā-ဘာသာဋီကာ（0.87，0.30） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.30 |
| mula_vi_04_sheet010 | cūḷavaggapāḷi | caṃkyoṅmū | 网站标签 | 216:3 | 0.30 | 无同版本 | Bhāsāṭīkā-ဘာသာဋီကာ（0.28，0.30） |  | 暂不上传（原属第 2 批） | 同章节同版本重复：上传较大的 mula_vi_04（6.1 MB，本文件 1.9 MB；本文件⊂它 0.49，它⊂本文件 0.33） |
| mula_vi_04_sheet009 | cūḷavaggapāḷi | caṃkyoṅmū | 网站标签 | 216:3 | 0.30 | 无同版本 | Bhāsāṭīkā-ဘာသာဋီကာ（0.37，0.30） |  | 暂不上传（原属第 2 批） | 同章节同版本重复：上传较大的 mula_vi_04（6.1 MB，本文件 2.7 MB；本文件⊂它 0.41，它⊂本文件 0.33） |
| mula_vi_05 | parivārapāḷi | 未知 | 未知 | 217:3 | 0.21 | 无同版本 | Bhāsāṭīkā-ဘာသာဋီကာ（0.36，0.21） | 005（0.959 / 0.978） | 2. WikiPali 有这本书，但没有这个版本 |  |
| mula_vi_05_bhasatika | parivārapāḷi | bhāsāṭīkā | 网站标签 | 217:3 | 0.21 | 1.00 | Bhāsāṭīkā-ဘာသာဋီကာ（0.93，0.21） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.21 |
| mula_vi_05_sheet012 | parivārapāḷi | sacchimmū | 网站标签 | 217:3 | 0.21 | 无同版本 | Bhāsāṭīkā-ဘာသာဋီကာ（0.37，0.21） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | 原属第 2 批；同章节第 2 批已有较大的另一版本 mula_vi_05（4.8 MB，本版本 3.1 MB），移到最后一批 |
| mula_di_01 | sīlakkhandhavaggapāḷi | neraṅmū | 文本比对推测 | 93:3 | 0.58 | 无同版本 | Bhāsāṭīkā-ဘာသာဋီကာ（0.40，0.58） | 028（0.921 / 0.958） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | 原属第 2 批；同章节第 2 批已有较大的另一版本 mula_di_01_pakhokku（5.4 MB，本版本 3.1 MB），移到最后一批；mula_di_01 / bio 028 大段漏文：bio 缺 2 段；同章节同版本的 mula_di_01_sheet014 暂不上传（重复） |
| mula_di_01_pakhokku | sīlakkhandhavaggapāḷi | pakhukkūmū | 网站标签 | 93:3 | 0.58 | 无同版本 | Bhāsāṭīkā-ဘာသာဋီကာ（0.56，0.58） |  | 2. WikiPali 有这本书，但没有这个版本 |  |
| mula_di_01_bhasatika | sīlakkhandhavaggapāḷi | bhāsāṭīkā | 网站标签 | 93:3 | 0.58 | 1.00 | Bhāsāṭīkā-ဘာသာဋီကာ（0.93，0.58） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.58 |
| mula_di_01_sheet014 | sīlakkhandhavaggapāḷi | neraṅmū | 网站标签 | 93:3 | 0.58 | 无同版本 | Bhāsāṭīkā-ဘာသာဋီကာ（0.46，0.58） |  | 暂不上传（原属第 2 批） | 同章节同版本重复：上传较大的 mula_di_01（3.1 MB，本文件 2.8 MB；本文件⊂它 0.45，它⊂本文件 0.60） |
| mula_di_02 | mahāvaggapāḷi(sut) | neraṅmū | 截图确认 | 94:3 | 0.28 | 无同版本 | Bhāsāṭīkā-ဘာသာဋီကာ（0.36，0.28） | 029（0.927 / 0.953） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | 原属第 2 批；同章节第 2 批已有较大的另一版本 mula_di_02_pakhokku（6.0 MB，本版本 3.7 MB），移到最后一批；同章节同版本的 mula_di_02_sheet017、mula_di_02_sheet018 暂不上传（重复） |
| mula_di_02_pakhokku | mahāvaggapāḷi(sut) | pakhukkūmū | 网站标签 | 94:3 | 0.28 | 无同版本 | Bhāsāṭīkā-ဘာသာဋီကာ（0.50，0.28） |  | 2. WikiPali 有这本书，但没有这个版本 |  |
| mula_di_02_bhasatika | mahāvaggapāḷi(sut) | bhāsāṭīkā | 网站标签 | 94:3 | 0.28 | 1.00 | Bhāsāṭīkā-ဘာသာဋီကာ（0.85，0.28） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.28 |
| mula_di_02_sheet017 | mahāvaggapāḷi(sut) | neraṅmū | 网站标签 | 94:3 | 0.28 | 无同版本 | Bhāsāṭīkā-ဘာသာဋီကာ（0.24，0.28） |  | 暂不上传（原属第 2 批） | 同章节同版本重复：上传较大的 mula_di_02（3.7 MB，本文件 1.9 MB；本文件⊂它 0.57，它⊂本文件 0.36） |
| mula_di_02_sheet018 | mahāvaggapāḷi(sut) | neraṅmū | 网站标签 | 94:3 | 0.28 | 无同版本 | Bhāsāṭīkā-ဘာသာဋီကာ（0.32，0.28） |  | 暂不上传（原属第 2 批） | 同章节同版本重复：上传较大的 mula_di_02（3.7 MB，本文件 1.5 MB；本文件⊂它 0.55，它⊂本文件 0.31） |
| mula_di_03 | pāthikavaggapāḷi | 未知 | 未知 | 95:3 | 0.26 | 无同版本 | Bhāsāṭīkā-ဘာသာဋီကာ（0.40，0.26） | 030（0.923 / 0.953） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | 原属第 2 批；同章节第 2 批已有较大的另一版本 mula_di_03_pakhokku（5.1 MB，本版本 3.2 MB），移到最后一批；mula_di_03 / bio 030 大段漏文：bio 缺约 1001 字；pmp 缺约 1569 字 |
| mula_di_03_pakhokku | pāthikavaggapāḷi | pakhukkūmū | 网站标签 | 95:3 | 0.26 | 无同版本 | Bhāsāṭīkā-ဘာသာဋီကာ（0.48，0.26） |  | 2. WikiPali 有这本书，但没有这个版本 |  |
| mula_di_03_sheet022 | pāthikavaggapāḷi | neraṅmū | 网站标签 | 95:3 | 0.26 | 无同版本 | Bhāsāṭīkā-ဘာသာဋီကာ（0.43，0.26） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | 原属第 2 批；同章节第 2 批已有较大的另一版本 mula_di_03_pakhokku（5.1 MB，本版本 3.0 MB），移到最后一批 |
| mula_ma_01 | mūlapaṇṇāsapāḷi | 未知 | 未知 | 164:3 | 0.61 | 无同版本 | Sujanābhivaṃsa-သုဇနာဘိဝံသ（0.59，0.61） | 039（0.898 / 0.936） | 2. WikiPali 有这本书，但没有这个版本 | mula_ma_01 / bio 039 大段漏文：bio 缺约 3896 字；pmp 缺约 1264 字 |
| mula_ma_01_sheet023 | mūlapaṇṇāsapāḷi | sāsanāremū | 网站标签 | 164:3 | 0.61 | 0.61 | Sujanābhivaṃsa-သုဇနာဘိဝံသ（0.92，0.61） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Sujanābhivaṃsa-သုဇနာဘိဝံသ 0.61 |
| mula_ma_02 | majjhimapaṇṇāsapāḷi | sāsanāremū | 文本比对推测 | 165:3 | 0.11 | 0.11 | နိဿယ（0.57，0.11） | 040（0.903 / 0.936） | 3. WikiPali 有这个版本，但完成度低（< 50%） | WikiPali 同版本 channel：နိဿယ 0.11；同章节同版本的 mula_ma_02_sheet024 暂不上传（重复） |
| mula_ma_02_sheet024 | majjhimapaṇṇāsapāḷi | sāsanāremū | 网站标签 | 165:3 | 0.11 | 0.11 | နိဿယ（0.94，0.11） |  | 暂不上传（原属第 3 批） | 同章节同版本重复：上传较大的 mula_ma_02（6.3 MB，本文件 5.6 MB；本文件⊂它 0.35，它⊂本文件 0.36） |
| mula_ma_03 | uparipaṇṇāsapāḷi | 未知 | 未知 | 166:3 | 0.58 | 无同版本 | sāsanāre-သာသနာရေး（0.46，0.58） | 041（0.892 / 0.932） | 2. WikiPali 有这本书，但没有这个版本 | mula_ma_03 / bio 041 大段漏文：bio 缺约 583 字 |
| mula_ma_03_sheet025 | uparipaṇṇāsapāḷi | sāsanāremū | 网站标签 | 166:3 | 0.58 | 0.58 | sāsanāre-သာသနာရေး（0.84，0.58） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：sāsanāre-သာသနာရေး 0.58 |
| mula_sa_01 | sagāthāvaggasaṃyuttapāḷi | sāsanāremū? | 文本比对推测（相近，未确认） | 167:3 | 0.51 | 无同版本 | နိဿယ（0.57，0.51） | 049（0.972 / 0.971） | 2. WikiPali 有这本书，但没有这个版本 | mula_sa_01 / bio 049 大段漏文：bio 缺约 744 字 |
| mula_sa_01_sheet026 | sagāthāvaggasaṃyuttapāḷi | sāsanāremū | 网站标签 | 167:3 | 0.51 | 0.51 | နိဿယ（0.89，0.51） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：နိဿယ 0.51 |
| mula_sa_02 | nidānavaggasaṃyuttapāḷi | 未知 | 未知 | 168:3 | 0.64 | 无同版本 | sāsanāre-သာသနာရေး（0.44，0.64） | 050（0.941 / 0.963） | 2. WikiPali 有这本书，但没有这个版本 | mula_sa_02 / bio 050 大段漏文：bio 缺约 1411 字 |
| mula_sa_02_sheet027 | nidānavaggasaṃyuttapāḷi | sāsanāremū | 网站标签 | 168:3 | 0.64 | 0.64 | sāsanāre-သာသနာရေး（0.77，0.64） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：sāsanāre-သာသနာရေး 0.64 |
| mula_sa_03 | khandhavaggasaṃyuttapāḷi | 未知 | 未知 | 169:3 | 0.36 | 无同版本 | sāsanāre-သာသနာရေး（0.46，0.36） | 051（0.893 / 0.922） | 2. WikiPali 有这本书，但没有这个版本 | mula_sa_03 / bio 051 大段漏文：bio 缺约 3758 字 |
| mula_sa_03_sheet028 | khandhavaggasaṃyuttapāḷi | sāsanāremū | 网站标签 | 169:3 | 0.36 | 0.36 | sāsanāre-သာသနာရေး（0.84，0.36） |  | 3. WikiPali 有这个版本，但完成度低（< 50%） | WikiPali 同版本 channel：sāsanāre-သာသနာရေး 0.36 |
| mula_sa_04 | saḷāyatanavaggasaṃyuttapāḷi | sāsanāremū? | 文本比对推测（相近，未确认） | 170:3 | 0.55 | 无同版本 | sāsanāre-သာသနာရေး（0.55，0.55） | 052（0.935 / 0.954） | 2. WikiPali 有这本书，但没有这个版本 | mula_sa_04 / bio 052 大段漏文：bio 缺约 2189 字 |
| mula_sa_04_sheet029 | saḷāyatanavaggasaṃyuttapāḷi | sāsanāremū | 网站标签 | 170:3 | 0.55 | 0.55 | sāsanāre-သာသနာရေး（0.87，0.55） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：sāsanāre-သာသနာရေး 0.55 |
| mula_sa_05 | mahāvaggasaṃyuttapāḷi | sāsanāremū? | 文本比对推测（相近，未确认） | 171:3 | 0.63 | 无同版本 | sāsanāre-သာသနာရေး（0.47，0.63） | 053（0.920 / 0.950） | 2. WikiPali 有这本书，但没有这个版本 | mula_sa_05 / bio 053 大段漏文：bio 缺约 5307 字；pmp 缺约 1963 字 |
| mula_sa_05_sheet030 | mahāvaggasaṃyuttapāḷi | sāsanāremū | 网站标签 | 171:3 | 0.63 | 0.63 | sāsanāre-သာသနာရေး（0.89，0.63） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：sāsanāre-သာသနာရေး 0.63 |
| mula_an_01 | ekakanipātapāḷi | 未知 | 未知 | 84:3 | 0.58 | 无同版本 | sāsanāre-သာသနာရေး（0.28，0.58） | 064（0.882 / 0.883） | 2. WikiPali 有这本书，但没有这个版本 | mula_an_01 / bio 064 大段漏文：bio 缺约 233 字 |
| mula_an_01_sheet031 | ekakanipātapāḷi | ūpaññissaramū | 网站标签 | 84:3 | 0.58 | 0.58 | sāsanāre-သာသနာရေး（0.91，0.58） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：sāsanāre-သာသနာရေး 0.58 |
| mula_an_01_sheet516 | ekakanipātapāḷi | bākarāmū | 网站标签 | 84:3 | 0.58 | 无同版本 | sāsanāre-သာသနာရေး（0.30，0.58） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | 原属第 2 批；同章节第 2 批已有较大的另一版本 mula_an_01（0.6 MB，本版本 0.4 MB），移到最后一批 |
| mula_an_02 | dukanipātapāḷi | bākarāmū | 文本比对推测 | 85:3 | 0.60 | 无同版本 | sāsanāre-သာသနာရေး（0.39，0.60） | 065（0.926 / 0.934） | 2. WikiPali 有这本书，但没有这个版本 | 同章节同版本的 mula_an_02_sheet516 暂不上传（重复） |
| mula_an_02_sheet031 | dukanipātapāḷi | ūpaññissaramū | 网站标签 | 85:3 | 0.60 | 0.60 | sāsanāre-သာသနာရေး（0.89，0.60） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：sāsanāre-သာသနာရေး 0.60 |
| mula_an_02_sheet516 | dukanipātapāḷi | bākarāmū | 网站标签 | 85:3 | 0.60 | 无同版本 | sāsanāre-သာသနာရေး（0.41，0.60） |  | 暂不上传（原属第 2 批） | 同章节同版本重复：上传较大的 mula_an_02（0.7 MB，本文件 0.5 MB；本文件⊂它 0.59，它⊂本文件 0.53） |
| mula_an_03 | tikanipātapāḷi | bākarāmū? | 文本比对推测（相近，未确认） | 86:3 | 0.64 | 无同版本 | sāsanāre-သာသနာရေး（0.43，0.64） | 066（0.905 / 0.922） | 2. WikiPali 有这本书，但没有这个版本 | mula_an_03 / bio 066 大段漏文：bio 缺约 13686 字；pmp 缺约 2475 字 |
| mula_an_03_sheet031 | tikanipātapāḷi | ūpaññissaramū | 网站标签 | 86:3 | 0.64 | 0.64 | sāsanāre-သာသနာရေး（0.90，0.64） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：sāsanāre-သာသနာရေး 0.64 |
| mula_an_03_sheet516 | tikanipātapāḷi | bākarāmū | 网站标签 | 86:3 | 0.64 | 无同版本 | sāsanāre-သာသနာရေး（0.44，0.64） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | 原属第 2 批；同章节第 2 批已有较大的另一版本 mula_an_03（2.9 MB，本版本 2.3 MB），移到最后一批 |
| mula_an_04 | catukkanipātapāḷi | bākarāmū | 文本比对推测 | 87:3 | 0.53 | 无同版本 | sāsanāre-သာသနာရေး（0.40，0.53） | 067（0.893 / 0.913） | 2. WikiPali 有这本书，但没有这个版本 | 同章节同版本的 mula_an_04_sheet516 暂不上传（重复） |
| mula_an_04_sheet032 | catukkanipātapāḷi | ūpaññissaramū | 网站标签 | 87:3 | 0.53 | 0.53 | sāsanāre-သာသနာရေး（0.97，0.53） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：sāsanāre-သာသနာရေး 0.53 |
| mula_an_04_sheet516 | catukkanipātapāḷi | bākarāmū | 网站标签 | 87:3 | 0.53 | 无同版本 | sāsanāre-သာသနာရေး（0.41，0.53） |  | 暂不上传（原属第 2 批） | 同章节同版本重复：上传较大的 mula_an_04（3.7 MB，本文件 2.7 MB；本文件⊂它 0.56，它⊂本文件 0.48） |
| mula_an_05 | pañcakanipātapāḷi | bākarāmū? | 文本比对推测（相近，未确认） | 88:3 | 0.64 | 无同版本 | sāsanāre-သာသနာရေး（0.43，0.64） | 068（0.889 / 0.918） | 2. WikiPali 有这本书，但没有这个版本 | mula_an_05 / bio 068 大段漏文：bio 缺约 2216 字 |
| mula_an_05_sheet033 | pañcakanipātapāḷi | ūpaññissaramū | 网站标签 | 88:3 | 0.64 | 0.64 | sāsanāre-သာသနာရေး（0.95，0.64） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：sāsanāre-သာသနာရေး 0.64 |
| mula_an_05_sheet517 | pañcakanipātapāḷi | bākarāmū | 网站标签 | 88:3 | 0.64 | 无同版本 | sāsanāre-သာသနာရေး（0.40，0.64） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | 原属第 2 批；同章节第 2 批已有较大的另一版本 mula_an_05（3.4 MB，本版本 2.4 MB），移到最后一批 |
| mula_an_06 | chakkanipātapāḷi | bākarāmū | 文本比对推测 | 89:3 | 0.64 | 无同版本 | sāsanāre-သာသနာရေး（0.37，0.64） | 069（0.900 / 0.923） | 2. WikiPali 有这本书，但没有这个版本 | 同章节同版本的 mula_an_06_sheet517 暂不上传（重复） |
| mula_an_06_sheet033 | chakkanipātapāḷi | ūpaññissaramū | 网站标签 | 89:3 | 0.64 | 0.64 | sāsanāre-သာသနာရေး（0.95，0.64） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：sāsanāre-သာသနာရေး 0.64 |
| mula_an_06_sheet517 | chakkanipātapāḷi | bākarāmū | 网站标签 | 89:3 | 0.64 | 无同版本 | sāsanāre-သာသနာရေး（0.37，0.64） |  | 暂不上传（原属第 2 批） | 同章节同版本重复：上传较大的 mula_an_06（2.2 MB，本文件 1.6 MB；本文件⊂它 0.57，它⊂本文件 0.47） |
| mula_an_07 | sattakanipātapāḷi | bākarāmū | 文本比对推测 | 90:3 | 0.72 | 无同版本 | sāsanāre-သာသနာရေး（0.41，0.72） | 070（0.926 / 0.947） | 2. WikiPali 有这本书，但没有这个版本 | 同章节同版本的 mula_an_07_sheet517 暂不上传（重复） |
| mula_an_07_sheet034 | sattakanipātapāḷi | ūpaññissaramū | 网站标签 | 90:3 | 0.72 | 0.72 | sāsanāre-သာသနာရေး（0.96，0.72） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：sāsanāre-သာသနာရေး 0.72 |
| mula_an_07_sheet517 | sattakanipātapāḷi | bākarāmū | 网站标签 | 90:3 | 0.72 | 无同版本 | sāsanāre-သာသနာရေး（0.40，0.72） |  | 暂不上传（原属第 2 批） | 同章节同版本重复：上传较大的 mula_an_07（1.6 MB，本文件 1.3 MB；本文件⊂它 0.60，它⊂本文件 0.55） |
| mula_an_08 | aṭṭhakanipātapāḷi | bākarāmū | 文本比对推测 | 91:3 | 0.63 | 无同版本 | sāsanāre-သာသနာရေး（0.40，0.63） | 071（0.904 / 0.942） | 2. WikiPali 有这本书，但没有这个版本 | 同章节同版本的 mula_an_08_sheet518 暂不上传（重复） |
| mula_an_08_sheet034 | aṭṭhakanipātapāḷi | ūpaññissaramū | 网站标签 | 91:3 | 0.63 | 0.63 | sāsanāre-သာသနာရေး（0.97，0.63） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：sāsanāre-သာသနာရေး 0.63 |
| mula_an_08_sheet518 | aṭṭhakanipātapāḷi | bākarāmū | 网站标签 | 91:3 | 0.63 | 无同版本 | sāsanāre-သာသနာရေး（0.40，0.63） |  | 暂不上传（原属第 2 批） | 同章节同版本重复：上传较大的 mula_an_08（2.2 MB，本文件 1.6 MB；本文件⊂它 0.58，它⊂本文件 0.51） |
| mula_an_09 | navakanipātapāḷi | bākarāmū? | 文本比对推测（相近，未确认） | 92:3 | 0.69 | 无同版本 | sāsanāre-သာသနာရေး（0.41，0.69） | 072（0.908 / 0.938） | 2. WikiPali 有这本书，但没有这个版本 | mula_an_09 / bio 072 大段漏文：bio 缺约 404 字；pmp 缺约 416 字 |
| mula_an_09_sheet035 | navakanipātapāḷi | ūpaññissaramū | 网站标签 | 92:3 | 0.69 | 0.69 | sāsanāre-သာသနာရေး（0.91，0.69） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：sāsanāre-သာသနာရေး 0.69 |
| mula_an_09_sheet518 | navakanipātapāḷi | bākarāmū | 网站标签 | 92:3 | 0.69 | 无同版本 | sāsanāre-သာသနာရေး（0.38，0.69） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | 原属第 2 批；同章节第 2 批已有较大的另一版本 mula_an_09（1.4 MB，本版本 1.0 MB），移到最后一批 |
| mula_an_10 | dasakanipātapāḷi | bākarāmū | 文本比对推测 | 82:3 | 0.57 | 无同版本 | sāsanāre-သာသနာရေး（0.43，0.57） | 073（0.912 / 0.945） | 2. WikiPali 有这本书，但没有这个版本 | mula_an_10 / bio 073 大段漏文：bio 缺 1 段；同章节同版本的 mula_an_10_sheet518 暂不上传（重复） |
| mula_an_10_sheet035 | dasakanipātapāḷi | ūpaññissaramū | 网站标签 | 82:3 | 0.57 | 0.57 | sāsanāre-သာသနာရေး（0.94，0.57） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：sāsanāre-သာသနာရေး 0.57 |
| mula_an_10_sheet518 | dasakanipātapāḷi | bākarāmū | 网站标签 | 82:3 | 0.57 | 无同版本 | sāsanāre-သာသနာရေး（0.40，0.57） |  | 暂不上传（原属第 2 批） | 同章节同版本重复：上传较大的 mula_an_10（3.7 MB，本文件 2.4 MB；本文件⊂它 0.58，它⊂本文件 0.49） |
| mula_an_11 | ekādasakanipātapāḷi | bākarāmū | 文本比对推测 | 83:3 | 0.49 | 无同版本 | sāsanāre-သာသနာရေး（0.41，0.49） | 074（0.915 / 0.921） | 2. WikiPali 有这本书，但没有这个版本 | mula_an_11 / bio 074 大段漏文：bio 缺 1 段；同章节同版本的 mula_an_11_sheet518 暂不上传（重复） |
| mula_an_11_sheet035 | ekādasakanipātapāḷi | ūpaññissaramū | 网站标签 | 83:3 | 0.49 | 0.49 | sāsanāre-သာသနာရေး（0.94，0.49） |  | 3. WikiPali 有这个版本，但完成度低（< 50%） | WikiPali 同版本 channel：sāsanāre-သာသနာရေး 0.49 |
| mula_an_11_sheet518 | ekādasakanipātapāḷi | bākarāmū | 网站标签 | 83:3 | 0.49 | 无同版本 | sāsanāre-သာသနာရေး（0.24，0.49） |  | 暂不上传（原属第 2 批） | 同章节同版本重复：上传较大的 mula_an_11（0.6 MB，本文件 0.4 MB；本文件⊂它 0.56，它⊂本文件 0.39） |
| mula_ku_01 | khuddakapāṭhapāḷi | miuthimū | 文本比对推测 | 154:3 | 0.65 | 0.65 | နိဿယ（0.94，0.65） | 083（0.954 / 0.919） | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 mula_ku_01_sheet036（0.1 MB，本文件 0.1 MB；本文件⊂它 0.60，它⊂本文件 0.68） |
| mula_ku_01_sheet036 | khuddakapāṭhapāḷi | miuthimū | 网站标签 | 154:3 | 0.65 | 0.65 | နိဿယ（0.78，0.65） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：နိဿယ 0.65；同章节同版本的 mula_ku_01 暂不上传（重复） |
| mula_ku_02 | dhammapadapāḷi | saṅgajāmū | 文本比对推测 | 156:3 | 无 | 无同版本 | — | 084（0.884 / 0.888） | 暂不上传（原属第 1 批） | 同章节同版本重复：上传较大的 mula_ku_02_sheet037（1.1 MB，本文件 0.4 MB；本文件⊂它 0.64，它⊂本文件 0.31） |
| mula_ku_02_sheet037 | dhammapadapāḷi | saṅgajāmū | 网站标签 | 156:3 | 无 | 无同版本 | — |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | 原属第 1 批；同章节第 1 批已有较大的另一版本 mula_ku_02_sheet523（2.6 MB，本版本 1.1 MB），移到最后一批；同章节同版本的 mula_ku_02 暂不上传（重复） |
| mula_ku_02_sheet523 | dhammapadapāḷi | pankuṃ | 网站标签 | 156:3 | 无 | 无同版本 | — |  | 1. WikiPali 没有这本书 |  |
| mula_ku_03 | udānapāḷi | miuthimū | 截图确认 | 157:3 | 0.85 | 无同版本 | miuthi-မိုးထိ（0.43，0.85） | 085（0.910 / 0.930） | 暂不上传（原属第 2 批） | 同章节同版本重复：上传较大的 mula_ku_03_sheet038（1.9 MB，本文件 1.3 MB；本文件⊂它 0.70，它⊂本文件 0.68） |
| mula_ku_03_sheet038 | udānapāḷi | miuthimū | 网站标签 | 157:3 | 0.85 | 无同版本 | miuthi-မိုးထိ（0.43，0.85） |  | 2. WikiPali 有这本书，但没有这个版本 | 同章节同版本的 mula_ku_03 暂不上传（重复） |
| mula_ku_03_sheet519 | udānapāḷi | sajjanodaya | 网站标签 | 157:3 | 0.85 | 0.85 | miuthi-မိုးထိ（0.91，0.85） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：miuthi-မိုးထိ 0.85 |
| mula_ku_04 | itivuttakapāḷi | miuthimū | 文本比对推测 | 158:3 | 0.69 | 无同版本 | — |  | 暂不上传（原属第 2 批） | 同章节同版本重复：上传较大的 mula_ku_04_sheet039（1.3 MB，本文件 0.2 MB；本文件⊂它 0.68，它⊂本文件 0.20） |
| mula_ku_04_sheet039 | itivuttakapāḷi | miuthimū | 网站标签 | 158:3 | 0.69 | 无同版本 | နိဿယ（0.30，0.69） | 086（0.644 / 0.661） | 2. WikiPali 有这本书，但没有这个版本 | 同章节同版本的 mula_ku_04 暂不上传（重复） |
| mula_ku_04_sheet520 | itivuttakapāḷi | sajjanodaya | 网站标签 | 158:3 | 0.69 | 0.69 | နိဿယ（0.89，0.69） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：နိဿယ 0.69 |
| mula_ku_05 | suttanipātapāḷi | miuthimū | 文本比对推测 | 159:3 | 0.58 | 0.58 | နိဿယ（0.95，0.58） | 087（0.929 / 0.929） | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 mula_ku_05_sheet040（2.4 MB，本文件 1.7 MB；本文件⊂它 0.57，它⊂本文件 0.63） |
| mula_ku_05_sheet040 | suttanipātapāḷi | miuthimū | 网站标签 | 159:3 | 0.58 | 0.58 | နိဿယ（0.80，0.58） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：နိဿယ 0.58；同章节同版本的 mula_ku_05 暂不上传（重复） |
| mula_ku_05_sheet521 | suttanipātapāḷi | sajjanodaya | 网站标签 | 159:3 | 0.58 | 无同版本 | နိဿယ（0.41，0.58） |  | 2. WikiPali 有这本书，但没有这个版本 |  |
| mula_ku_06 | vimānavatthupāḷi | miuthimū | 文本比对推测 | 160:3 | 0.96 | 0.96 | နိဿယ（0.82，0.96） | 088（0.911 / 0.909） | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 mula_ku_06_sheet041（1.7 MB，本文件 1.2 MB；本文件⊂它 0.59，它⊂本文件 0.60） |
| mula_ku_06_sheet041 | vimānavatthupāḷi | miuthimū | 网站标签 | 160:3 | 0.96 | 0.96 | နိဿယ（0.66，0.96） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：နိဿယ 0.96；同章节同版本的 mula_ku_06 暂不上传（重复） |
| mula_ku_07 | petavatthupāḷi | miuthimū | 文本比对推测 | 161:3 | 0.87 | 0.87 | နိဿယ（0.83，0.87） | 089（0.921 / 0.917） | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 mula_ku_07_sheet042（1.3 MB，本文件 1.0 MB；本文件⊂它 0.56，它⊂本文件 0.60） |
| mula_ku_07_sheet042 | petavatthupāḷi | miuthimū | 网站标签 | 161:3 | 0.87 | 0.87 | နိဿယ（0.63，0.87） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：နိဿယ 0.87；同章节同版本的 mula_ku_07 暂不上传（重复） |
| mula_ku_08 | theragāthāpāḷi | miuthimū | 文本比对推测 | 162:3 | 0.92 | 0.92 | နိဿယ（0.82，0.92） | 090（0.915 / 0.908） | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 mula_ku_08_sheet043（2.3 MB，本文件 1.7 MB；本文件⊂它 0.54，它⊂本文件 0.59） |
| mula_ku_08_sheet043 | theragāthāpāḷi | miuthimū | 网站标签 | 162:3 | 0.92 | 0.92 | နိဿယ（0.64，0.92） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：နိဿယ 0.92；同章节同版本的 mula_ku_08 暂不上传（重复） |
| mula_ku_09 | therīgāthāpāḷi | miuthimū | 截图确认 | 163:3 | 0.50 | 0.50 | နိဿယ（0.90，0.50） | 091（0.926 / 0.922） | 暂不上传（原属第 3 批） | 同章节同版本重复：上传较大的 mula_ku_09_sheet044（0.8 MB，本文件 0.5 MB；本文件⊂它 0.61，它⊂本文件 0.65） |
| mula_ku_09_sheet044 | therīgāthāpāḷi | miuthimū | 网站标签 | 163:3 | 0.50 | 0.50 | နိဿယ（0.72，0.50） |  | 3. WikiPali 有这个版本，但完成度低（< 50%） | WikiPali 同版本 channel：နိဿယ 0.50；同章节同版本的 mula_ku_09 暂不上传（重复） |
| mula_ku_10 | apadānapāḷi (pa) | miuthimū | 文本比对推测 | 143:3 | 0.66 | 0.66 | နိဿယ（0.89，0.66） | 092（0.886 / 0.902） | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 mula_ku_10_sheet045（3.5 MB，本文件 3.4 MB；本文件⊂它 0.40，它⊂本文件 0.57） |
| mula_ku_10_sheet046 | apadānapāḷi (pa) | miuthimū | 网站标签 | 143:3 | 0.66 | 0.66 | နိဿယ（0.33，0.66） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：နိဿယ 0.66 |
| mula_ku_10_sheet045 | apadānapāḷi (pa) | miuthimū | 网站标签 | 143:3 | 0.66 | 0.66 | နိဿယ（0.62，0.66） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：နိဿယ 0.66；同章节同版本的 mula_ku_10 暂不上传（重复） |
| mula_ku_11 | apadānapāḷi (du) | miuthimū | 文本比对推测 | 144:3 | 0.51 | 0.51 | နိဿယ（0.91，0.51） | 093（0.894 / 0.902） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：နိဿယ 0.51；mula_ku_11 / bio 093 大段漏文：bio 缺 6 段；同章节同版本的 mula_ku_11_sheet046、mula_ku_11_sheet047 暂不上传（重复） |
| mula_ku_11 | apadānapāḷi (du) | miuthimū | 文本比对推测 | 144:6534 | 0.97 | 0.97 | နိဿယ（0.90，0.97） | 093（0.894 / 0.902） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：နိဿယ 0.97；mula_ku_11 / bio 093 大段漏文：bio 缺 6 段；同章节同版本的 mula_ku_11_sheet046、mula_ku_11_sheet047 暂不上传（重复） |
| mula_ku_11_sheet046 | apadānapāḷi (du) | miuthimū | 网站标签 | 144:3 | 0.51 | 0.51 | နိဿယ（0.78，0.51） |  | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 mula_ku_11（2.1 MB，本文件 2.0 MB；本文件⊂它 0.65，它⊂本文件 0.40） |
| mula_ku_11_sheet046 | apadānapāḷi (du) | miuthimū | 网站标签 | 144:6534 | 0.97 | 0.97 | နိဿယ（0.46，0.97） |  | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 mula_ku_11（2.1 MB，本文件 2.0 MB；本文件⊂它 0.65，它⊂本文件 0.40） |
| mula_ku_11_sheet047 | apadānapāḷi (du) | miuthimū | 网站标签 | 144:3 | 0.51 | 0.51 | နိဿယ（0.41，0.51） |  | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 mula_ku_11（2.1 MB，本文件 1.4 MB；本文件⊂它 0.66，它⊂本文件 0.35） |
| mula_ku_11_sheet047 | apadānapāḷi (du) | miuthimū | 网站标签 | 144:6534 | 0.97 | 0.97 | နိဿယ（0.74，0.97） |  | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 mula_ku_11（2.1 MB，本文件 1.4 MB；本文件⊂它 0.66，它⊂本文件 0.35） |
| mula_ku_12 | buddhavaṃsapāḷi | miuthimū | 文本比对推测 | 145:3 | 0.99 | 0.99 | နိဿယ（0.90，0.99） | 094（0.921 / 0.931） | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 mula_ku_12_sheet048（1.3 MB，本文件 0.9 MB；本文件⊂它 0.68，它⊂本文件 0.66） |
| mula_ku_12_sheet048 | buddhavaṃsapāḷi | miuthimū | 网站标签 | 145:3 | 0.99 | 0.99 | နိဿယ（0.77，0.99） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：နိဿယ 0.99；同章节同版本的 mula_ku_12 暂不上传（重复） |
| mula_ku_13 | cariyāpiṭakapāḷi | miuthimū | 文本比对推测 | 146:3 | 0.52 | 0.52 | နိဿယ（0.86，0.52） | 095（0.901 / 0.895） | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 mula_ku_13_sheet049（0.4 MB，本文件 0.3 MB；本文件⊂它 0.52，它⊂本文件 0.55） |
| mula_ku_13_sheet049 | cariyāpiṭakapāḷi | miuthimū | 网站标签 | 146:3 | 0.52 | 0.52 | နိဿယ（0.54，0.52） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：နိဿယ 0.52；同章节同版本的 mula_ku_13 暂不上传（重复） |
| mula_ku_14 | jātakapāḷi (pa) | miuthimū | 截图确认 | 148:3 | 0.13 | 无同版本 | နိဿယ-1（0.26，0.13） | 096（0.874 / 0.883） | 暂不上传（原属第 2 批） | 同章节同版本重复：上传较大的 mula_ku_14_sheet052（4.5 MB，本文件 3.0 MB；本文件⊂它 0.55，它⊂本文件 0.60） |
| mula_ku_14_sheet050 | jātakapāḷi (pa) | ñoṅkanmū | 网站标签 | 148:3 | 0.13 | 0.13 | နိဿယ-1（0.85，0.13） |  | 3. WikiPali 有这个版本，但完成度低（< 50%） | WikiPali 同版本 channel：နိဿယ-1 0.13 |
| mula_ku_14_sheet051 | jātakapāḷi (pa) | ñoṅkanmū | 网站标签 | 148:3 | 0.13 | 0.13 | နိဿယ-1（0.35，0.13） |  | 3. WikiPali 有这个版本，但完成度低（< 50%） | WikiPali 同版本 channel：နိဿယ-1 0.13 |
| mula_ku_14_sheet052 | jātakapāḷi (pa) | miuthimū | 网站标签 | 148:3 | 0.13 | 无同版本 | နိဿယ-1（0.26，0.13） |  | 2. WikiPali 有这本书，但没有这个版本 | 同章节同版本的 mula_ku_14 暂不上传（重复） |
| mula_ku_15 | jātakapāḷi (du) | miuthimū | 文本比对推测 | 147:3 | 无 | 无同版本 | — | 097（0.865 / 0.882） | 暂不上传（原属第 1 批） | 同章节同版本重复：上传较大的 mula_ku_15_sheet053（1.9 MB，本文件 1.4 MB；本文件⊂它 0.51，它⊂本文件 0.58） |
| mula_ku_15_sheet053 | jātakapāḷi (du) | miuthimū | 网站标签 | 147:3 | 无 | 无同版本 | — |  | 1. WikiPali 没有这本书 | 同章节同版本的 mula_ku_15 暂不上传（重复） |
| mula_ku_16 | mahāniddesapāḷi | miuthimū | 文本比对推测 | 149:3 | 0.45 | 0.45 | miuthi-မိုးထိ（0.89，0.06） | 098（0.875 / 0.911） | 3. WikiPali 有这个版本，但完成度低（< 50%） | WikiPali 同版本 channel：နိဿယ 0.45；mula_ku_16 / bio 098 大段漏文：pmp 缺 2 段；同章节同版本的 mula_ku_16_sheet054、mula_ku_16_sheet055 暂不上传（重复） |
| mula_ku_16_sheet054 | mahāniddesapāḷi | miuthimū | 网站标签 | 149:3 | 0.45 | 0.45 | miuthi-မိုးထိ（0.79，0.06） |  | 暂不上传（原属第 3 批） | 同章节同版本重复：上传较大的 mula_ku_16（5.2 MB，本文件 4.0 MB；本文件⊂它 0.68，它⊂本文件 0.42） |
| mula_ku_16_sheet055 | mahāniddesapāḷi | miuthimū | 网站标签 | 149:3 | 0.45 | 0.45 | miuthi-မိုးထိ（0.45，0.06） |  | 暂不上传（原属第 3 批） | 同章节同版本重复：上传较大的 mula_ku_16（5.2 MB，本文件 3.2 MB；本文件⊂它 0.68，它⊂本文件 0.36） |
| mula_ku_17 | cūḷaniddesapāḷi | miuthimū | 文本比对推测 | 150:3 | 0.91 | 0.91 | နိဿယ（0.94，0.91） | 099（0.868 / 0.901） | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 mula_ku_17_sheet056（4.9 MB，本文件 3.5 MB；本文件⊂它 0.62，它⊂本文件 0.61） |
| mula_ku_17_sheet056 | cūḷaniddesapāḷi | miuthimū | 网站标签 | 150:3 | 0.91 | 0.91 | နိဿယ（0.80，0.91） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：နိဿယ 0.91；同章节同版本的 mula_ku_17 暂不上传（重复） |
| mula_ku_18 | paṭisambhidāmaggapāḷi | sāsanāremū? | 文本比对推测（相近，未确认） | 151:3 | 0.64 | 无同版本 | နိဿယ（0.67，0.64） | 100（0.862 / 0.892） | 2. WikiPali 有这本书，但没有这个版本 | mula_ku_18 / bio 100 大段漏文：bio 缺约 17142 字；pmp 缺约 864 字 |
| mula_ku_18_sheet057 | paṭisambhidāmaggapāḷi | sāsanāremū | 网站标签 | 151:3 | 0.64 | 0.64 | နိဿယ（0.94，0.64） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：နိဿယ 0.64 |
| mula_ku_19 | milindapañhapāḷi | 未知 | 未知 | 152:3 | 0.87 | 无同版本 | နိဿယ（0.48，0.87） | 101（0.815 / 0.845） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | 原属第 2 批；同章节第 2 批已有较大的另一版本 mula_ku_19_sheet058、mula_ku_19_sheet059（6.2 MB，本版本 2.4 MB），移到最后一批；mula_ku_19 / bio 101 大段漏文：bio 缺约 1448 字；pmp 缺约 3212 字 |
| mula_ku_19_sheet058 | milindapañhapāḷi | miuthimū | 网站标签 | 152:3 | 0.87 | 无同版本 | နိဿယ（0.42，0.87） |  | 2. WikiPali 有这本书，但没有这个版本 |  |
| mula_ku_19_sheet059 | milindapañhapāḷi | miuthimū | 网站标签 | 152:3 | 0.87 | 无同版本 | နိဿယ（0.41，0.87） |  | 2. WikiPali 有这本书，但没有这个版本 |  |
| mula_ku_19_sheet522 | milindapañhapāḷi | ādiccavaṃsamū | 网站标签 | 152:3 | 0.87 | 0.87 | နိဿယ（0.68，0.87） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：နိဿယ 0.87 |
| mula_ku_20 | nettippakaraṇapāḷi | miuthimū | 文本比对推测 | 153:3 | 0.98 | 0.98 | နိဿယ（0.92，0.98） | 102（0.809 / 0.879） | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 mula_ku_20_sheet060（2.9 MB，本文件 2.1 MB；本文件⊂它 0.70，它⊂本文件 0.69） |
| mula_ku_20_sheet060 | nettippakaraṇapāḷi | miuthimū | 网站标签 | 153:3 | 0.98 | 0.98 | နိဿယ（0.81，0.98） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：နိဿယ 0.98；同章节同版本的 mula_ku_20 暂不上传（重复） |
| mula_ku_21 | peṭakopadesapāḷi | miuthimū | 文本比对推测 | 155:3 | 0.99 | 0.99 | နိဿယ（0.92，0.99） | 103（0.904 / 0.922） | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 mula_ku_21_sheet061（3.0 MB，本文件 2.1 MB；本文件⊂它 0.82，它⊂本文件 0.83） |
| mula_ku_21_sheet061 | peṭakopadesapāḷi | miuthimū | 网站标签 | 155:3 | 0.99 | 0.99 | နိဿယ（0.89，0.99） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：နိဿယ 0.99；同章节同版本的 mula_ku_21 暂不上传（重复） |
| mula_bi_01 | dhammasaṅgaṇīpāḷi | thanoṅvanmū | 文本比对推测 | 73:3 | 0.15 | 无同版本 | Bhāsāṭīkā-ဘာသာဋီကာ（0.38，0.15） | 134（0.896 / 0.885） | 2. WikiPali 有这本书，但没有这个版本 | mula_bi_01 / bio 134 大段漏文：bio 缺 36 段；同章节同版本的 mula_bi_01_sheet062 暂不上传（重复） |
| mula_bi_01_sheet062 | dhammasaṅgaṇīpāḷi | thanoṅvanmū | 网站标签 | 73:3 | 0.15 | 无同版本 | Bhāsāṭīkā-ဘာသာဋီကာ（0.41，0.15） |  | 暂不上传（原属第 2 批） | 同章节同版本重复：上传较大的 mula_bi_01（3.0 MB，本文件 2.8 MB；本文件⊂它 0.61，它⊂本文件 0.62） |
| mula_bi_01_bhasatika | dhammasaṅgaṇīpāḷi | bhāsāṭīkā | 网站标签 | 73:3 | 0.15 | 0.15 | Bhāsāṭīkā-ဘာသာဋီကာ（0.91，0.15） |  | 3. WikiPali 有这个版本，但完成度低（< 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.15 |
| mula_bi_02 | vibhaṅgapāḷi | rājagurumū | 截图确认 | 74:3 | 0.05 | 无同版本 | Bhāsāṭīkā-ဘာသာဋီကာ（0.54，0.05） | 135（0.865 / 0.901） | 2. WikiPali 有这本书，但没有这个版本 | mula_bi_02 / bio 135 大段漏文：bio 缺 2 段；同章节同版本的 mula_bi_02_sheet064 暂不上传（重复） |
| mula_bi_02_bhasatika | vibhaṅgapāḷi | bhāsāṭīkā | 网站标签 | 74:3 | 0.05 | 0.05 | Bhāsāṭīkā-ဘာသာဋီကာ（0.94，0.05） |  | 3. WikiPali 有这个版本，但完成度低（< 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.05 |
| mula_bi_02_sheet064 | vibhaṅgapāḷi | rājagurumū | 网站标签 | 74:3 | 0.05 | 无同版本 | Bhāsāṭīkā-ဘာသာဋီကာ（0.61，0.05） |  | 暂不上传（原属第 2 批） | 同章节同版本重复：上传较大的 mula_bi_02（5.5 MB，本文件 3.1 MB；本文件⊂它 0.60，它⊂本文件 0.47） |
| mula_bi_03 | dhātukathāpāḷi | bhuṃkyomū? | 文本比对推测（相近，未确认） | 75:3 | 0.04 | 无同版本 | Bhāsāṭīkā-ဘာသာဋီကာ（0.52，0.04） | 136（0.673 / 0.830） | 2. WikiPali 有这本书，但没有这个版本 |  |
| mula_bi_03_bhasatika | dhātukathāpāḷi | bhāsāṭīkā | 网站标签 | 75:3 | 0.04 | 0.04 | Bhāsāṭīkā-ဘာသာဋီကာ（0.95，0.04） |  | 3. WikiPali 有这个版本，但完成度低（< 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.04 |
| mula_bi_03_sheet066 | dhātukathāpāḷi | bhuṃkyomū | 网站标签 | 75:3 | 0.04 | 无同版本 | Bhāsāṭīkā-ဘာသာဋီကာ（0.59，0.04） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | 原属第 2 批；同章节第 2 批已有较大的另一版本 mula_bi_03（1.5 MB，本版本 1.0 MB），移到最后一批 |
| mula_bi_04 | puggalapaññattipāḷi | bhuṃkyomū | 文本比对推测 | 76:3 | 0.38 | 无同版本 | Bhāsāṭīkā-ဘာသာဋီကာ（0.46，0.38） | 137（0.881 / 0.916） | 暂不上传（原属第 2 批） | 同章节同版本重复：上传较大的 mula_bi_04_sheet066（1.1 MB，本文件 1.0 MB；本文件⊂它 0.59，它⊂本文件 0.55） |
| mula_bi_04_bhasatika | puggalapaññattipāḷi | bhāsāṭīkā | 网站标签 | 76:3 | 0.38 | 1.00 | Bhāsāṭīkā-ဘာသာဋီကာ（0.95，0.38） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.38 |
| mula_bi_04_sheet066 | puggalapaññattipāḷi | bhuṃkyomū | 网站标签 | 76:3 | 0.38 | 无同版本 | Bhāsāṭīkā-ဘာသာဋီကာ（0.43，0.38） |  | 2. WikiPali 有这本书，但没有这个版本 | 同章节同版本的 mula_bi_04 暂不上传（重复） |
| mula_bi_05 | kathāvatthupāḷi | rājagurumū | 截图确认 | 77:3 | 0.32 | 无同版本 | Bhāsāṭīkā-ဘာသာဋီကာ（0.47，0.32） | 138（0.860 / 0.883） | 2. WikiPali 有这本书，但没有这个版本 | 报告 5.6：bio 138 质量优于 mula_bi_05；mula_bi_05 / bio 138 大段漏文：bio 缺 1 段；pmp 缺 1 段；同章节同版本的 mula_bi_05_sheet068 暂不上传（重复） |
| mula_bi_05_bhasatika | kathāvatthupāḷi | bhāsāṭīkā | 网站标签 | 77:3 | 0.32 | 1.00 | Bhāsāṭīkā-ဘာသာဋီကာ（0.89，0.32） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.32 |
| mula_bi_05_sheet068 | kathāvatthupāḷi | rājagurumū | 网站标签 | 77:3 | 0.32 | 无同版本 | Bhāsāṭīkā-ဘာသာဋီကာ（0.41，0.32） |  | 暂不上传（原属第 2 批） | 同章节同版本重复：上传较大的 mula_bi_05（5.8 MB，本文件 3.5 MB；本文件⊂它 0.36，它⊂本文件 0.32） |
| mula_bi_06_01 | yamakapāḷi (pa) | 未知 | 未知 | 78:3 | 无 | 无同版本 | — | 139（0.779 / 0.841） | 1. WikiPali 没有这本书 |  |
| mula_bi_06_01_sheet070 | yamakapāḷi (pa) | arhaṅnandamedhāmū | 网站标签 | 78:3 | 无 | 无同版本 | — |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | 原属第 1 批；同章节第 1 批已有较大的另一版本 mula_bi_06_01（3.7 MB，本版本 2.3 MB），移到最后一批 |
| mula_bi_06_02 | yamakapāḷi (du) | 未知 | 未知 | 79:3 | 无 | 无同版本 | — | 140（0.789 / 0.792） | 1. WikiPali 没有这本书 |  |
| mula_bi_06_02_sheet071 | yamakapāḷi (du) | arhaṅnandamedhāmū | 网站标签 | 79:3 | 无 | 无同版本 | — |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | 原属第 1 批；同章节第 1 批已有较大的另一版本 mula_bi_06_02（4.9 MB，本版本 1.9 MB），移到最后一批 |
| mula_bi_06_03 | yamakapāḷi (ta) | miuthimū | 文本比对推测 | 80:3 | 无 | 无同版本 | — | 141（0.870 / 0.874） | 1. WikiPali 没有这本书 | 报告 5.6：bio 141 质量优于 mula_bi_06_03；mula_bi_06_03 / bio 141 大段漏文：bio 缺约 21934 字；pmp 缺约 670 字 |
| mula_bi_06_03_sheet071 | yamakapāḷi (ta) | arhaṅnandamedhāmū | 网站标签 | 80:3 | 无 | 无同版本 | — |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | 原属第 1 批；同章节第 1 批已有较大的另一版本 mula_bi_06_03（4.7 MB，本版本 1.9 MB），移到最后一批 |
| mula_bi_07_01_sheet072 | paṭṭhānapāḷi (pa) | arhaṅnandamedhāmū | 网站标签 | 81:3 | 无 | 无同版本 | — | 142（0.294 / 0.108） | 1. WikiPali 没有这本书 |  |
| mula_bi_07_01_sheet073 | paṭṭhānapāḷi (pa) | arhaṅnandamedhāmū | 网站标签 | 81:3 | 无 | 无同版本 | — |  | 1. WikiPali 没有这本书 |  |
| mula_bi_07_01_sheet074 | paṭṭhānapāḷi (pa) | arhaṅnandamedhāmū | 网站标签 | 81:3 | 无 | 无同版本 | — |  | 1. WikiPali 没有这本书 |  |
| mula_bi_07_02_sheet074 | paṭṭhānapāḷi (du) | arhaṅnandamedhāmū | 网站标签 | 69:3 | 无 | 无同版本 | — |  | 1. WikiPali 没有这本书 |  |
| mula_bi_07_03_sheet075 | paṭṭhānapāḷi (ta) | arhaṅnandamedhāmū | 网站标签 | 70:3 | 无 | 无同版本 | — |  | 1. WikiPali 没有这本书 |  |
| mula_bi_07_04_sheet075 | paṭṭhānapāḷi (ca) | arhaṅnandamedhāmū | 网站标签 | 71:3 | 无 | 无同版本 | — |  | 1. WikiPali 没有这本书 |  |
| mula_bi_07_05_sheet075 | paṭṭhānapāḷi (pañca) | arhaṅnandamedhāmū | 网站标签 | 72:3 | 无 | 无同版本 | — |  | 1. WikiPali 没有这本书 |  |
| attha_vi_01_01 | pārājikakaṇḍaaṭṭhakathā (pa) | bhāṭī | 截图确认 | 138:3 | 0.95 | 0.95 | Bhāsāṭīkā-ဘာသာဋီကာ（0.60，0.95） | 006（0.971 / 0.974） | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 attha_vi_01_01_sheet079（4.2 MB，本文件 3.9 MB；本文件⊂它 0.48，它⊂本文件 0.49） |
| attha_vi_01_01_sheet077 | pārājikakaṇḍaaṭṭhakathā (pa) | maūmū | 网站标签 | 138:3 | 0.95 | 无同版本 | Bhāsāṭīkā-ဘာသာဋီကာ（0.22，0.95） |  | 2. WikiPali 有这本书，但没有这个版本 |  |
| attha_vi_01_01_sheet079 | pārājikakaṇḍaaṭṭhakathā (pa) | bhāṭīmū | 网站标签 | 138:3 | 0.95 | 0.95 | Bhāsāṭīkā-ဘာသာဋီကာ（0.48，0.95） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.95；同章节同版本的 attha_vi_01_01 暂不上传（重复） |
| attha_vi_01_01_sheet080 | pārājikakaṇḍaaṭṭhakathā (pa) | maūmū | 网站标签 | 138:3 | 0.95 | 无同版本 | Bhāsāṭīkā-ဘာသာဋီကာ（0.33，0.95） |  | 2. WikiPali 有这本书，但没有这个版本 |  |
| attha_vi_01_01_sheet082 | pārājikakaṇḍaaṭṭhakathā (pa) | bhāṭīmū | 网站标签 | 138:3 | 0.95 | 0.95 | Bhāsāṭīkā-ဘာသာဋီကာ（0.34，0.95） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.95 |
| attha_vi_01_01_sheet076 | pārājikakaṇḍaaṭṭhakathā (pa) | maūmū | 网站标签 | 138:3 | 0.95 | 无同版本 | — |  | 2. WikiPali 有这本书，但没有这个版本 |  |
| attha_vi_01_01_sheet078 | pārājikakaṇḍaaṭṭhakathā (pa) | bhāṭīmū | 网站标签 | 138:3 | 0.95 | 0.95 | Bhāsāṭīkā-ဘာသာဋီကာ（0.29，0.95） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.95 |
| attha_vi_01_02 | pārājikakaṇḍaaṭṭhakathā (du) | bhāṭī | 截图确认 | 138:3 | 0.95 | 0.95 | Bhāsāṭīkā-ဘာသာဋီကာ（0.56，0.95） |  | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 attha_vi_01_02_sheet082（3.2 MB，本文件 3.2 MB；本文件⊂它 0.49，它⊂本文件 0.58） |
| attha_vi_01_02_sheet081 | pārājikakaṇḍaaṭṭhakathā (du) | maūmū | 网站标签 | 138:3 | 0.95 | 无同版本 | Bhāsāṭīkā-ဘာသာဋီကာ（0.38，0.95） |  | 2. WikiPali 有这本书，但没有这个版本 |  |
| attha_vi_01_02_sheet082 | pārājikakaṇḍaaṭṭhakathā (du) | bhāṭīmū | 网站标签 | 138:3 | 0.95 | 0.95 | Bhāsāṭīkā-ဘာသာဋီကာ（0.38，0.95） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.95；同章节同版本的 attha_vi_01_02 暂不上传（重复） |
| attha_vi_01_02_sheet083 | pārājikakaṇḍaaṭṭhakathā (du) | bhāṭīmū | 网站标签 | 138:3 | 0.95 | 0.95 | Bhāsāṭīkā-ဘာသာဋီကာ（0.45，0.95） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.95 |
| attha_vi_02 | pācittiyaaṭṭhakathā | bhāṭīmū | 文本比对推测 | 139:3 | 0.94 | 0.94 | Bhāsāṭīkā-ဘာသာဋီကာ（0.77，0.94） |  | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 attha_vi_02_sheet084（2.5 MB，本文件 2.3 MB；本文件⊂它 0.56，它⊂本文件 0.60） |
| attha_vi_02 | pācittiyaaṭṭhakathā | bhāṭīmū | 文本比对推测 | 139:925 | 0.80 | 0.80 | Bhāsāṭīkā-ဘာသာဋီကာ（0.79，0.80） |  | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 attha_vi_02_sheet084（2.5 MB，本文件 2.3 MB；本文件⊂它 0.56，它⊂本文件 0.60） |
| attha_vi_02_sheet084 | pācittiyaaṭṭhakathā | bhāṭīmū | 网站标签 | 139:3 | 0.94 | 0.94 | Bhāsāṭīkā-ဘာသာဋီကာ（0.64，0.94） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.94；同章节同版本的 attha_vi_02 暂不上传（重复） |
| attha_vi_02_sheet084 | pācittiyaaṭṭhakathā | bhāṭīmū | 网站标签 | 139:925 | 0.80 | 0.80 | Bhāsāṭīkā-ဘာသာဋီကာ（0.32，0.80） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.80；同章节同版本的 attha_vi_02 暂不上传（重复） |
| attha_vi_02_sheet085 | pācittiyaaṭṭhakathā | bhāṭīmū | 网站标签 | 139:3 | 0.94 | 0.94 | Bhāsāṭīkā-ဘာသာဋီကာ（0.59，0.94） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.94 |
| attha_vi_02_sheet085 | pācittiyaaṭṭhakathā | bhāṭīmū | 网站标签 | 139:925 | 0.80 | 0.80 | Bhāsāṭīkā-ဘာသာဋီကာ（0.93，0.80） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.80 |
| attha_vi_03 | mahāvaggaaṭṭhakathā | bhāṭīmū | 文本比对推测 | 140:3 | 0.94 | 0.94 | Bhāsāṭīkā-ဘာသာဋီကာ（0.82，0.94） | 009（0.973 / 0.980） | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 attha_vi_03_sheet087（2.9 MB，本文件 2.3 MB；本文件⊂它 0.56，它⊂本文件 0.52） |
| attha_vi_03_sheet086 | mahāvaggaaṭṭhakathā | maū | 网站标签 | 140:3 | 0.94 | 无同版本 | Bhāsāṭīkā-ဘာသာဋီကာ（0.52，0.94） |  | 2. WikiPali 有这本书，但没有这个版本 |  |
| attha_vi_03_sheet087 | mahāvaggaaṭṭhakathā | bhāṭīmū | 网站标签 | 140:3 | 0.94 | 0.94 | Bhāsāṭīkā-ဘာသာဋီကာ（0.59，0.94） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.94；同章节同版本的 attha_vi_03 暂不上传（重复） |
| attha_vi_03_sheet088 | mahāvaggaaṭṭhakathā | bhāṭīmū | 网站标签 | 140:3 | 0.94 | 0.94 | Bhāsāṭīkā-ဘာသာဋီကာ（0.60，0.94） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.94 |
| attha_vi_04 | cūḷavaggaaṭṭhakathā | bhāṭī | 文本比对推测 | 141:3 | 0.98 | 0.98 | Bhāsāṭīkā-ဘာသာဋီကာ（0.80，0.98） |  | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 attha_vi_04_sheet089（3.3 MB，本文件 1.5 MB；本文件⊂它 0.86，它⊂本文件 0.46） |
| attha_vi_04_sheet089 | cūḷavaggaaṭṭhakathā | bhāṭī | 网站标签 | 141:3 | 0.98 | 0.98 | Bhāsāṭīkā-ဘာသာဋီကာ（0.87，0.98） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.98；同章节同版本的 attha_vi_04 暂不上传（重复） |
| attha_vi_05 | parivāraaṭṭhakathā | bhāṭī | 文本比对推测 | 142:3 | 0.97 | 0.97 | Bhāsāṭīkā-ဘာသာဋီကာ（0.80，0.97） |  | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 attha_vi_05_sheet090（2.6 MB，本文件 1.3 MB；本文件⊂它 0.84，它⊂本文件 0.54） |
| attha_vi_05_sheet090 | parivāraaṭṭhakathā | bhāṭī | 网站标签 | 142:3 | 0.97 | 0.97 | Bhāsāṭīkā-ဘာသာဋီကာ（0.90，0.97） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.97；同章节同版本的 attha_vi_05 暂不上传（重复） |
| attha_di_01 | sīlakkhandhavaggaṭṭhakathā | bhāṭīmū | 文本比对推测 | 103:3 | 0.97 | 0.97 | Bhāsāṭīkā-ဘာသာဋီကာ（0.78，0.97） | 031（0.951 / 0.942） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.97；attha_di_01 / bio 031 大段漏文：pmp 缺 4 段；同章节同版本的 attha_di_01_sheet101、attha_di_01_sheet103、attha_di_01_sheet102、attha_di_01_sheet104 暂不上传（重复） |
| attha_di_01_sheet098 | sīlakkhandhavaggaṭṭhakathā | pakhukkūmū | 网站标签 | 103:3 | 0.97 | 无同版本 | Bhāsāṭīkā-ဘာသာဋီကာ（0.50，0.97） |  | 2. WikiPali 有这本书，但没有这个版本 |  |
| attha_di_01_sheet100 | sīlakkhandhavaggaṭṭhakathā | neraṅmū | 网站标签 | 103:3 | 0.97 | 无同版本 | Bhāsāṭīkā-ဘာသာဋီကာ（0.43，0.97） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | 原属第 2 批；同章节第 2 批已有较大的另一版本 attha_di_01_sheet097、attha_di_01_sheet098（9.4 MB，本版本 6.0 MB），移到最后一批 |
| attha_di_01_sheet101 | sīlakkhandhavaggaṭṭhakathā | bhāṭīmū | 网站标签 | 103:3 | 0.97 | 0.97 | Bhāsāṭīkā-ဘာသာဋီကာ（0.35，0.97） |  | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 attha_di_01（5.0 MB，本文件 3.9 MB；本文件⊂它 0.44，它⊂本文件 0.35） |
| attha_di_01_sheet102 | sīlakkhandhavaggaṭṭhakathā | bhāṭīmū | 网站标签 | 103:3 | 0.97 | 0.97 | Bhāsāṭīkā-ဘာသာဋီကာ（0.46，0.97） |  | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 attha_di_01（5.0 MB，本文件 3.0 MB；本文件⊂它 0.37，它⊂本文件 0.24） |
| attha_di_01_sheet103 | sīlakkhandhavaggaṭṭhakathā | bhāṭīmū | 网站标签 | 103:3 | 0.97 | 0.97 | Bhāsāṭīkā-ဘာသာဋီကာ（0.50，0.97） |  | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 attha_di_01（5.0 MB，本文件 3.4 MB；本文件⊂它 0.39，它⊂本文件 0.29） |
| attha_di_01_sheet104 | sīlakkhandhavaggaṭṭhakathā | bhāṭīmū | 网站标签 | 103:3 | 0.97 | 0.97 | Bhāsāṭīkā-ဘာသာဋီကာ（0.51，0.97） |  | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 attha_di_01（5.0 MB，本文件 2.2 MB；本文件⊂它 0.45，它⊂本文件 0.21） |
| attha_di_01_sheet097 | sīlakkhandhavaggaṭṭhakathā | pakhukkūmū | 网站标签 | 103:3 | 0.97 | 无同版本 | Bhāsāṭīkā-ဘာသာဋီကာ（0.32，0.97） |  | 2. WikiPali 有这本书，但没有这个版本 |  |
| attha_di_01_sheet099 | sīlakkhandhavaggaṭṭhakathā | neraṅmū | 网站标签 | 103:3 | 0.97 | 无同版本 | Bhāsāṭīkā-ဘာသာဋီကာ（0.26，0.97） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | 原属第 2 批；同章节第 2 批已有较大的另一版本 attha_di_01_sheet097、attha_di_01_sheet098（9.4 MB，本版本 6.0 MB），移到最后一批 |
| attha_di_02 | mahāvaggaṭṭhakathā | bhāṭī | 截图确认 | 104:3 | 0.98 | 0.98 | Bhāsāṭīkā-ဘာသာဋီကာ（0.60，0.98） | 032（0.676 / 0.971） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.98；同章节同版本的 attha_di_02_sheet107、attha_di_02_sheet108 暂不上传（重复） |
| attha_di_02_sheet108 | mahāvaggaṭṭhakathā | bhāṭīmū | 网站标签 | 104:3 | 0.98 | 0.98 | Bhāsāṭīkā-ဘာသာဋီကာ（0.42，0.98） |  | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 attha_di_02（2.5 MB，本文件 2.1 MB；本文件⊂它 0.64，它⊂本文件 0.45） |
| attha_di_02_sheet105 | mahāvaggaṭṭhakathā | pakhukkūmū | 网站标签 | 104:3 | 0.98 | 无同版本 | Bhāsāṭīkā-ဘာသာဋီကာ（0.43，0.98） |  | 2. WikiPali 有这本书，但没有这个版本 |  |
| attha_di_02_sheet106 | mahāvaggaṭṭhakathā | pakhukkūmū | 网站标签 | 104:3 | 0.98 | 无同版本 | Bhāsāṭīkā-ဘာသာဋီကာ（0.41，0.98） |  | 2. WikiPali 有这本书，但没有这个版本 |  |
| attha_di_02_sheet107 | mahāvaggaṭṭhakathā | bhāṭīmū | 网站标签 | 104:3 | 0.98 | 0.98 | Bhāsāṭīkā-ဘာသာဋီကာ（0.43，0.98） |  | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 attha_di_02（2.5 MB，本文件 2.4 MB；本文件⊂它 0.57，它⊂本文件 0.46） |
| attha_di_02_sheet109 | mahāvaggaṭṭhakathā | bhāṭīmū | 网站标签 | 104:3 | 0.98 | 0.98 | Bhāsāṭīkā-ဘာသာဋီကာ（0.58，0.98） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.98 |
| attha_di_03 | pāthikavaggaṭṭhakathā | bhāṭī? | 文本比对推测（相近，未确认） | 105:3 | 0.39 | 无同版本 | Bhāsāṭīkā-ဘာသာဋီကာ（0.47，0.39） | 033（0.968 / 0.960） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | 原属第 2 批；同章节第 2 批已有较大的另一版本 attha_di_03_sheet110（5.2 MB，本版本 2.5 MB），移到最后一批；attha_di_03 / bio 033 大段漏文：bio 缺约 975 字；pmp 缺约 974 字 |
| attha_di_03_sheet110 | pāthikavaggaṭṭhakathā | pakhukkū | 网站标签 | 105:3 | 0.39 | 无同版本 | Bhāsāṭīkā-ဘာသာဋီကာ（0.47，0.39） |  | 2. WikiPali 有这本书，但没有这个版本 |  |
| attha_di_03_sheet111 | pāthikavaggaṭṭhakathā | bhāṭī | 网站标签 | 105:3 | 0.39 | 0.39 | Bhāsāṭīkā-ဘာသာဋီကာ（0.79，0.39） |  | 3. WikiPali 有这个版本，但完成度低（< 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.39 |
| attha_ma_01_01 | mūlapaṇṇāsaaṭṭhakathā (pa) | miuthimū | 文本比对推测 | 130:3 | 0.99 | 0.99 | miuthi-မိုးထိ（0.59，0.99） | 042（0.830 / 0.854） | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 attha_ma_01_01_sheet112（4.1 MB，本文件 3.1 MB；本文件⊂它 0.68，它⊂本文件 0.68） |
| attha_ma_01_01_sheet112 | mūlapaṇṇāsaaṭṭhakathā (pa) | miuthimū | 网站标签 | 130:3 | 0.99 | 0.99 | miuthi-မိုးထိ（0.53，0.99） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：miuthi-မိုးထိ 0.99；同章节同版本的 attha_ma_01_01 暂不上传（重复） |
| attha_ma_01_01_sheet113 | mūlapaṇṇāsaaṭṭhakathā (pa) | miuthimū | 网站标签 | 130:3 | 0.99 | 0.99 | miuthi-မိုးထိ（0.40，0.99） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：miuthi-မိုးထိ 0.99 |
| attha_ma_01_02 | mūlapaṇṇāsaaṭṭhakathā (du) | miuthimū | 文本比对推测 | 130:3 | 0.99 | 0.99 | miuthi-မိုးထိ（0.46，0.99） | 043（0.837 / 0.843） | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 attha_ma_01_02_sheet114（4.3 MB，本文件 3.1 MB；本文件⊂它 0.69，它⊂本文件 0.69） |
| attha_ma_01_02_sheet114 | mūlapaṇṇāsaaṭṭhakathā (du) | miuthimū | 网站标签 | 130:3 | 0.99 | 0.99 | miuthi-မိုးထိ（0.43，0.99） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：miuthi-မိုးထိ 0.99；同章节同版本的 attha_ma_01_02 暂不上传（重复） |
| attha_ma_01_02_sheet113 | mūlapaṇṇāsaaṭṭhakathā (du) | miuthimū | 网站标签 | 130:3 | 0.99 | 0.99 | miuthi-မိုးထိ（0.27，0.99） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：miuthi-မိုးထိ 0.99 |
| attha_ma_02 | majjhimapaṇṇāsaaṭṭhakathā | miuthimū | 文本比对推测 | 131:3 | 0.99 | 0.99 | miuthi-မိုးထိ（0.92，0.99） | 044（0.861 / 0.494） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：miuthi-မိုးထိ 0.99；同章节同版本的 attha_ma_02_sheet115、attha_ma_02_sheet116 暂不上传（重复） |
| attha_ma_02_sheet116 | majjhimapaṇṇāsaaṭṭhakathā | miuthimū | 网站标签 | 131:3 | 0.99 | 0.99 | miuthi-မိုးထိ（0.54，0.99） |  | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 attha_ma_02（4.1 MB，本文件 2.7 MB；本文件⊂它 0.75，它⊂本文件 0.41） |
| attha_ma_02_sheet115 | majjhimapaṇṇāsaaṭṭhakathā | miuthimū | 网站标签 | 131:3 | 0.99 | 0.99 | miuthi-မိုးထိ（0.55，0.99） |  | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 attha_ma_02（4.1 MB，本文件 2.8 MB；本文件⊂它 0.75，它⊂本文件 0.41） |
| attha_ma_03 | uparipaṇṇāsaaṭṭhakathā | miuthimū | 文本比对推测 | 132:3 | 0.98 | 0.98 | နိဿယ（0.88，0.98） | 045（0.905 / 0.905） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：နိဿယ 0.98；同章节同版本的 attha_ma_03_sheet117、attha_ma_03_sheet118 暂不上传（重复） |
| attha_ma_03_sheet117 | uparipaṇṇāsaaṭṭhakathā | miuthimū | 网站标签 | 132:3 | 0.98 | 0.98 | နိဿယ（0.48，0.98） |  | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 attha_ma_03（3.3 MB，本文件 2.4 MB；本文件⊂它 0.70，它⊂本文件 0.41） |
| attha_ma_03_sheet118 | uparipaṇṇāsaaṭṭhakathā | miuthimū | 网站标签 | 132:3 | 0.98 | 0.98 | နိဿယ（0.55，0.98） |  | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 attha_ma_03（3.3 MB，本文件 2.0 MB；本文件⊂它 0.73，它⊂本文件 0.37） |
| attha_sa_01 | sagāthāvaggaaṭṭhakathā | miuthimū | 文本比对推测 | 133:3 | 0.99 | 0.99 | miuthi-မိုးထိ（0.62，0.99） | 054（0.529 / 0.919） | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 attha_sa_01_sheet119（2.9 MB，本文件 2.1 MB；本文件⊂它 0.68，它⊂本文件 0.71） |
| attha_sa_01_sheet119 | sagāthāvaggaaṭṭhakathā | miuthimū | 网站标签 | 133:3 | 0.99 | 0.99 | miuthi-မိုးထိ（0.55，0.99） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：miuthi-မိုးထိ 0.99；同章节同版本的 attha_sa_01 暂不上传（重复） |
| attha_sa_01_sheet120 | sagāthāvaggaaṭṭhakathā | miuthimū | 网站标签 | 133:3 | 0.99 | 0.99 | miuthi-မိုးထိ（0.45，0.99） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：miuthi-မိုးထိ 0.99 |
| attha_sa_02 | nidānavaggaaṭṭhakathā | miuthimū | 文本比对推测 | 134:3 | 0.99 | 0.99 | miuthi-မိုးထိ（0.92，0.99） | 055（0.938 / 0.940） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：miuthi-မိုးထိ 0.99；同章节同版本的 attha_sa_02_sheet121、attha_sa_02_sheet122 暂不上传（重复） |
| attha_sa_02_sheet121 | nidānavaggaaṭṭhakathā | miuthimū | 网站标签 | 134:3 | 0.99 | 0.99 | miuthi-မိုးထိ（0.40，0.99） |  | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 attha_sa_02（2.9 MB，本文件 2.1 MB；本文件⊂它 0.72，它⊂本文件 0.41） |
| attha_sa_02_sheet122 | nidānavaggaaṭṭhakathā | miuthimū | 网站标签 | 134:3 | 0.99 | 0.99 | miuthi-မိုးထိ（0.60，0.99） |  | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 attha_sa_02（2.9 MB，本文件 1.8 MB；本文件⊂它 0.70，它⊂本文件 0.35） |
| attha_sa_03 | khandhavaggaaṭṭhakathā | miuthi | 文本比对推测 | 135:3 | 0.97 | 0.97 | miuthi-မိုးထိ（0.89，0.97） | 056（0.915 / 0.913） | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 attha_sa_03_sheet123（1.6 MB，本文件 1.2 MB；本文件⊂它 0.65，它⊂本文件 0.69） |
| attha_sa_03_sheet123 | khandhavaggaaṭṭhakathā | miuthi | 网站标签 | 135:3 | 0.97 | 0.97 | miuthi-မိုးထိ（0.77，0.97） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：miuthi-မိုးထိ 0.97；同章节同版本的 attha_sa_03 暂不上传（重复） |
| attha_sa_04 | saḷāyatanavaggaaṭṭhakathā | miuthi | 文本比对推测 | 136:3 | 0.98 | 0.98 | miuthi-မိုးထိ（0.88，0.98） | 057（0.897 / 0.900） | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 attha_sa_04_sheet124（2.4 MB，本文件 1.8 MB；本文件⊂它 0.61，它⊂本文件 0.66） |
| attha_sa_04_sheet124 | saḷāyatanavaggaaṭṭhakathā | miuthi | 网站标签 | 136:3 | 0.98 | 0.98 | miuthi-မိုးထိ（0.72，0.98） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：miuthi-မိုးထိ 0.98；同章节同版本的 attha_sa_04 暂不上传（重复） |
| attha_sa_05 | mahāvaggaaṭṭhakathā | miuthi | 文本比对推测 | 137:3 | 0.96 | 0.96 | miuthi-မိုးထိ（0.84，0.96） | 058（0.901 / 0.903） | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 attha_sa_05_sheet125（3.0 MB，本文件 2.2 MB；本文件⊂它 0.63，它⊂本文件 0.67） |
| attha_sa_05_sheet125 | mahāvaggaaṭṭhakathā | miuthi | 网站标签 | 137:3 | 0.96 | 0.96 | miuthi-မိုးထိ（0.72，0.96） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：miuthi-မိုးထိ 0.96；同章节同版本的 attha_sa_05 暂不上传（重复） |
| attha_an_01 | ekakanipātaaṭṭhakathā | miuthi | 截图确认 | 99:3 | 0.84 | 0.84 | miuthi-မိုးထိ（0.74，0.84） | 075（0.908 / 0.930） | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 attha_an_01_sheet126（4.8 MB，本文件 3.0 MB；本文件⊂它 0.46，它⊂本文件 0.41） |
| attha_an_01_sheet127 | ekakanipātaaṭṭhakathā | miuthimū | 网站标签 | 99:3 | 0.84 | 0.84 | miuthi-မိုးထိ（0.60，0.84） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：miuthi-မိုးထိ 0.84 |
| attha_an_01_sheet126 | ekakanipātaaṭṭhakathā | miuthimū | 网站标签 | 99:3 | 0.84 | 0.84 | miuthi-မိုးထိ（0.64，0.84） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：miuthi-မိုးထိ 0.84；同章节同版本的 attha_an_01 暂不上传（重复） |
| attha_an_02 | dukādinipātaaṭṭhakathā | miuthi | 截图确认 | 100:3 | 0.99 | 0.99 | miuthi-မိုးထိ（0.95，0.99） | 076（0.909 / 0.895） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：miuthi-မိုးထိ 0.99；attha_an_02 / bio 076 大段漏文：bio 缺 37 段；pmp 缺 2 段；同章节同版本的 attha_an_02_sheet129、attha_an_02_sheet128、attha_an_02_sheet127 暂不上传（重复） |
| attha_an_02 | dukādinipātaaṭṭhakathā | miuthi | 截图确认 | 100:325 | 0.98 | 0.98 | miuthi-မိုးထိ（0.89，0.98） | 076（0.909 / 0.895） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：miuthi-မိုးထိ 0.98；attha_an_02 / bio 076 大段漏文：bio 缺 37 段；pmp 缺 2 段；同章节同版本的 attha_an_02_sheet129、attha_an_02_sheet128、attha_an_02_sheet127 暂不上传（重复） |
| attha_an_02 | dukādinipātaaṭṭhakathā | miuthi | 截图确认 | 100:997 | 0.97 | 0.97 | miuthi-မိုးထိ（0.85，0.97） | 076（0.909 / 0.895） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：miuthi-မိုးထိ 0.97；attha_an_02 / bio 076 大段漏文：bio 缺 37 段；pmp 缺 2 段；同章节同版本的 attha_an_02_sheet129、attha_an_02_sheet128、attha_an_02_sheet127 暂不上传（重复） |
| attha_an_02_sheet127 | dukādinipātaaṭṭhakathā | miuthimū | 网站标签 | 100:3 | 0.99 | 0.99 | miuthi-မိုးထိ（0.91，0.99） |  | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 attha_an_02（4.9 MB，本文件 1.2 MB；本文件⊂它 0.89，它⊂本文件 0.20） |
| attha_an_02_sheet127 | dukādinipātaaṭṭhakathā | miuthimū | 网站标签 | 100:325 | 0.98 | 0.98 | miuthi-မိုးထိ（0.25，0.98） |  | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 attha_an_02（4.9 MB，本文件 1.2 MB；本文件⊂它 0.89，它⊂本文件 0.20） |
| attha_an_02_sheet127 | dukādinipātaaṭṭhakathā | miuthimū | 网站标签 | 100:997 | 0.97 | 0.97 | miuthi-မိုးထိ（0.23，0.97） |  | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 attha_an_02（4.9 MB，本文件 1.2 MB；本文件⊂它 0.89，它⊂本文件 0.20） |
| attha_an_02_sheet129 | dukādinipātaaṭṭhakathā | miuthimū | 网站标签 | 100:3 | 0.99 | 0.99 | miuthi-မိုးထိ（0.45，0.99） |  | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 attha_an_02（4.9 MB，本文件 3.2 MB；本文件⊂它 0.73，它⊂本文件 0.41） |
| attha_an_02_sheet129 | dukādinipātaaṭṭhakathā | miuthimū | 网站标签 | 100:325 | 0.98 | 0.98 | miuthi-မိုးထိ（0.55，0.98） |  | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 attha_an_02（4.9 MB，本文件 3.2 MB；本文件⊂它 0.73，它⊂本文件 0.41） |
| attha_an_02_sheet129 | dukādinipātaaṭṭhakathā | miuthimū | 网站标签 | 100:997 | 0.97 | 0.97 | miuthi-မိုးထိ（0.77，0.97） |  | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 attha_an_02（4.9 MB，本文件 3.2 MB；本文件⊂它 0.73，它⊂本文件 0.41） |
| attha_an_02_sheet128 | dukādinipātaaṭṭhakathā | miuthimū | 网站标签 | 100:3 | 0.99 | 0.99 | miuthi-မိုးထိ（0.40，0.99） |  | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 attha_an_02（4.9 MB，本文件 2.4 MB；本文件⊂它 0.85，它⊂本文件 0.38） |
| attha_an_02_sheet128 | dukādinipātaaṭṭhakathā | miuthimū | 网站标签 | 100:325 | 0.98 | 0.98 | miuthi-မိုးထိ（0.57，0.98） |  | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 attha_an_02（4.9 MB，本文件 2.4 MB；本文件⊂它 0.85，它⊂本文件 0.38） |
| attha_an_02_sheet128 | dukādinipātaaṭṭhakathā | miuthimū | 网站标签 | 100:997 | 0.97 | 0.97 | miuthi-မိုးထိ（0.31，0.97） |  | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 attha_an_02（4.9 MB，本文件 2.4 MB；本文件⊂它 0.85，它⊂本文件 0.38） |
| attha_an_03 | pañcakādinipātaaṭṭhakathā | miuthimū | 文本比对推测 | 101:3 | 0.96 | 0.96 | miuthi-မိုးထိ（0.90，0.96） | 077（0.885 / 0.888） | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 attha_an_03_sheet130（2.9 MB，本文件 2.0 MB；本文件⊂它 0.70，它⊂本文件 0.70） |
| attha_an_03 | pañcakādinipātaaṭṭhakathā | miuthimū | 文本比对推测 | 101:503 | 0.97 | 0.97 | miuthi-မိုးထိ（0.91，0.97） | 077（0.885 / 0.888） | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 attha_an_03_sheet130（2.9 MB，本文件 2.0 MB；本文件⊂它 0.70，它⊂本文件 0.70） |
| attha_an_03 | pañcakādinipātaaṭṭhakathā | miuthimū | 文本比对推测 | 101:792 | 0.98 | 0.98 | miuthi-မိုးထိ（0.91，0.98） | 077（0.885 / 0.888） | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 attha_an_03_sheet130（2.9 MB，本文件 2.0 MB；本文件⊂它 0.70，它⊂本文件 0.70） |
| attha_an_03_sheet130 | pañcakādinipātaaṭṭhakathā | miuthimū | 网站标签 | 101:3 | 0.96 | 0.96 | miuthi-မိုးထိ（0.79，0.96） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：miuthi-မိုးထိ 0.96；同章节同版本的 attha_an_03 暂不上传（重复） |
| attha_an_03_sheet130 | pañcakādinipātaaṭṭhakathā | miuthimū | 网站标签 | 101:503 | 0.97 | 0.97 | miuthi-မိုးထိ（0.79，0.97） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：miuthi-မိုးထိ 0.97；同章节同版本的 attha_an_03 暂不上传（重复） |
| attha_an_03_sheet130 | pañcakādinipātaaṭṭhakathā | miuthimū | 网站标签 | 101:792 | 0.98 | 0.98 | miuthi-မိုးထိ（0.77，0.98） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：miuthi-မိုးထိ 0.98；同章节同版本的 attha_an_03 暂不上传（重复） |
| attha_an_04 | aṭṭhakādinipātaaṭṭhakathā | miuthimū | 文本比对推测 | 102:3 | 0.96 | 0.96 | miuthi-မိုးထိ（0.92，0.96） | 078（0.927 / 0.919） | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 attha_an_04_sheet131（2.5 MB，本文件 1.8 MB；本文件⊂它 0.73，它⊂本文件 0.72） |
| attha_an_04 | aṭṭhakādinipātaaṭṭhakathā | miuthimū | 文本比对推测 | 102:275 | 0.95 | 0.95 | miuthi-မိုးထိ（0.95，0.95） | 078（0.927 / 0.919） | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 attha_an_04_sheet131（2.5 MB，本文件 1.8 MB；本文件⊂它 0.73，它⊂本文件 0.72） |
| attha_an_04 | aṭṭhakādinipātaaṭṭhakathā | miuthimū | 文本比对推测 | 102:409 | 0.91 | 0.91 | miuthi-မိုးထိ（0.93，0.91） | 078（0.927 / 0.919） | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 attha_an_04_sheet131（2.5 MB，本文件 1.8 MB；本文件⊂它 0.73，它⊂本文件 0.72） |
| attha_an_04 | aṭṭhakādinipātaaṭṭhakathā | miuthimū | 文本比对推测 | 102:706 | 0.96 | 0.96 | miuthi-မိုးထိ（0.95，0.96） | 078（0.927 / 0.919） | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 attha_an_04_sheet131（2.5 MB，本文件 1.8 MB；本文件⊂它 0.73，它⊂本文件 0.72） |
| attha_an_04_sheet131 | aṭṭhakādinipātaaṭṭhakathā | miuthimū | 网站标签 | 102:3 | 0.96 | 0.96 | miuthi-မိုးထိ（0.79，0.96） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：miuthi-မိုးထိ 0.96；同章节同版本的 attha_an_04 暂不上传（重复） |
| attha_an_04_sheet131 | aṭṭhakādinipātaaṭṭhakathā | miuthimū | 网站标签 | 102:275 | 0.95 | 0.95 | miuthi-မိုးထိ（0.79，0.95） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：miuthi-မိုးထိ 0.95；同章节同版本的 attha_an_04 暂不上传（重复） |
| attha_an_04_sheet131 | aṭṭhakādinipātaaṭṭhakathā | miuthimū | 网站标签 | 102:409 | 0.91 | 0.91 | miuthi-မိုးထိ（0.80，0.91） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：miuthi-မိုးထိ 0.91；同章节同版本的 attha_an_04 暂不上传（重复） |
| attha_an_04_sheet131 | aṭṭhakādinipātaaṭṭhakathā | miuthimū | 网站标签 | 102:706 | 0.96 | 0.96 | miuthi-မိုးထိ（0.71，0.96） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：miuthi-မိုးထိ 0.96；同章节同版本的 attha_an_04 暂不上传（重复） |
| attha_ku_01 | khuddakapāṭhaaṭṭhakathā | miuthi | 文本比对推测 | 116:3 | 0.98 | 0.98 | miuthi-မိုးထိ（0.95，0.98） | 104（0.931 / 0.919） | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 attha_ku_01_sheet132（3.7 MB，本文件 2.7 MB；本文件⊂它 0.70，它⊂本文件 0.72） |
| attha_ku_01_sheet132 | khuddakapāṭhaaṭṭhakathā | miuthi | 网站标签 | 116:3 | 0.98 | 0.98 | miuthi-မိုးထိ（0.83，0.98） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：miuthi-မိုးထိ 0.98；同章节同版本的 attha_ku_01 暂不上传（重复） |
| attha_ku_02_01 | dhammapadaaṭṭhakathā (pa) | bhāṭī | 网站标签 | 122:3 | 0.61 | 0.58 | Sujanābhivaṃsa-သုဇနာဘိဝံသ（0.84，0.58） | 120（0.181 / 0.101）、122（0.231 / 0.051）、125（0.207 / 0.081） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Sujanābhivaṃsa-သုဇနာဘိဝံသ 0.58 |
| attha_ku_02_01_sheet133 | dhammapadaaṭṭhakathā (pa) | prāsādmū | 网站标签 | 122:3 | 0.61 | 0.61 | Sujanābhivaṃsa-သုဇနာဘိဝံသ（0.25，0.58） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：သာရဒဿီ-sāradassī 0.61 |
| attha_ku_02_01_sheet134 | dhammapadaaṭṭhakathā (pa) | prāsādmū | 网站标签 | 122:3 | 0.61 | 0.61 | Sujanābhivaṃsa-သုဇနာဘိဝံသ（0.36，0.58） | 105（0.522 / 0.818） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：သာရဒဿီ-sāradassī 0.61 |
| attha_ku_02_02 | dhammapadaaṭṭhakathā (du) | bhāṭī | 网站标签 | 122:3 | 0.61 | 0.58 | Sujanābhivaṃsa-သုဇနာဘိဝံသ（0.44，0.58） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Sujanābhivaṃsa-သုဇနာဘိဝံသ 0.58 |
| attha_ku_02_02_sheet136 | dhammapadaaṭṭhakathā (du) | prāsādmū | 网站标签 | 122:3 | 0.61 | 0.61 | သာရဒဿီ-sāradassī（0.51，0.61） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：သာရဒဿီ-sāradassī 0.61 |
| attha_ku_02_02_sheet135 | dhammapadaaṭṭhakathā (du) | prāsādmū | 网站标签 | 122:3 | 0.61 | 0.61 | သာရဒဿီ-sāradassī（0.46，0.61） | 106（0.446 / 0.709） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：သာရဒဿီ-sāradassī 0.61 |
| attha_ku_03 | udānaaṭṭhakathā | miuthimū | 文本比对推测 | 123:3 | 0.99 | 0.99 | miuthi-မိုးထိ（0.64，0.99） | 107（0.614 / 0.920） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：miuthi-မိုးထိ 0.99；同章节同版本的 attha_ku_03_sheet137 暂不上传（重复） |
| attha_ku_03_sheet137 | udānaaṭṭhakathā | miuthimū | 网站标签 | 123:3 | 0.99 | 0.99 | miuthi-မိုးထိ（0.51，0.99） |  | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 attha_ku_03（3.6 MB，本文件 3.4 MB；本文件⊂它 0.69，它⊂本文件 0.58） |
| attha_ku_03_sheet138 | udānaaṭṭhakathā | miuthimū | 网站标签 | 123:3 | 0.99 | 0.99 | miuthi-မိုးထိ（0.60，0.99） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：miuthi-မိုးထိ 0.99 |
| attha_ku_04_sheet139 | itivuttakaaṭṭhakathā | miuthimū | 网站标签 | 124:3 | 0.47 | 0.47 | miuthi-မိုးထိ（0.76，0.47） |  | 3. WikiPali 有这个版本，但完成度低（< 50%） | WikiPali 同版本 channel：miuthi-မိုးထိ 0.47 |
| attha_ku_05_01 | suttanipātaaṭṭhakathā (pa) | miuthimū | 文本比对推测 | 125:3 | 0.66 | 0.66 | miuthi-မိုးထိ（0.59，0.66） | 109（0.683 / 0.916） | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 attha_ku_05_01_sheet140（3.6 MB，本文件 2.5 MB；本文件⊂它 0.69，它⊂本文件 0.65） |
| attha_ku_05_01_sheet140 | suttanipātaaṭṭhakathā (pa) | miuthimū | 网站标签 | 125:3 | 0.66 | 0.66 | miuthi-မိုးထိ（0.55，0.66） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：miuthi-မိုးထိ 0.66；同章节同版本的 attha_ku_05_01 暂不上传（重复） |
| attha_ku_05_01_sheet141 | suttanipātaaṭṭhakathā (pa) | miuthimū | 网站标签 | 125:3 | 0.66 | 0.66 | miuthi-မိုးထိ（0.42，0.66） |  | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 attha_ku_05_02（2.7 MB，本文件 1.8 MB；本文件⊂它 0.69，它⊂本文件 0.36） |
| attha_ku_05_02 | suttanipātaaṭṭhakathā (du) | miuthimū | 文本比对推测 | 125:3 | 0.66 | 0.66 | miuthi-မိုးထိ（0.73，0.66） | 110（0.910 / 0.507） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：miuthi-မိုးထိ 0.66；同章节同版本的 attha_ku_05_02_sheet141、attha_ku_05_01_sheet141 暂不上传（重复） |
| attha_ku_05_02_sheet141 | suttanipātaaṭṭhakathā (du) | miuthimū | 网站标签 | 125:3 | 0.66 | 0.66 | miuthi-မိုးထိ（0.55，0.66） |  | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 attha_ku_05_02（2.7 MB，本文件 1.9 MB；本文件⊂它 0.70，它⊂本文件 0.38） |
| attha_ku_05_02_sheet142 | suttanipātaaṭṭhakathā (du) | miuthimū | 网站标签 | 125:3 | 0.66 | 0.66 | နိဿယ（0.71，0.27） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：miuthi-မိုးထိ 0.66 |
| attha_ku_06 | vimānavatthuaṭṭhakathā | miuthimū | 文本比对推测 | 126:3 | 0.92 | 0.92 | miuthi-မိုးထိ（0.92，0.92） | 111（0.777 / 0.922） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：miuthi-မိုးထိ 0.92；同章节同版本的 attha_ku_06_sheet143、attha_ku_06_sheet144 暂不上传（重复） |
| attha_ku_06_sheet144 | vimānavatthuaṭṭhakathā | miuthimū | 网站标签 | 126:3 | 0.92 | 0.92 | miuthi-မိုးထိ（0.45，0.92） |  | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 attha_ku_06（2.7 MB，本文件 2.5 MB；本文件⊂它 0.59，它⊂本文件 0.38） |
| attha_ku_06_sheet143 | vimānavatthuaṭṭhakathā | miuthimū | 网站标签 | 126:3 | 0.92 | 0.92 | miuthi-မိုးထိ（0.56，0.92） |  | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 attha_ku_06（2.7 MB，本文件 2.5 MB；本文件⊂它 0.64，它⊂本文件 0.42） |
| attha_ku_07_sheet145 | petavatthuaṭṭhakathā | miuthi | 网站标签 | 127:3 | 0.90 | 0.90 | miuthi-မိုးထိ（0.75，0.90） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：miuthi-မိုးထိ 0.90 |
| attha_ku_08_01_sheet146 | theragāthāaṭṭhakathā (pa) | miuthimū | 网站标签 | 128:3 | 0.89 | 0.89 | miuthi-မိုးထိ（0.44，0.89） | 113（0.206 / 0.242） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：miuthi-မိုးထိ 0.89 |
| attha_ku_08_01_sheet147 | theragāthāaṭṭhakathā (pa) | miuthimū | 网站标签 | 128:3 | 0.89 | 0.89 | miuthi-မိုးထိ（0.50，0.89） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：miuthi-မိုးထိ 0.89 |
| attha_ku_08_02_sheet148 | theragāthāaṭṭhakathā (du) | miuthimū | 网站标签 | 129:3 | 0.95 | 0.95 | miuthi-မိုးထိ（0.58，0.95） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：miuthi-မိုးထိ 0.95 |
| attha_ku_08_02_sheet149 | theragāthāaṭṭhakathā (du) | miuthimū | 网站标签 | 129:3 | 0.95 | 0.95 | miuthi-မိုးထိ（0.34，0.95） | 114（0.298 / 0.270） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：miuthi-မိုးထိ 0.95 |
| attha_ku_09_sheet334 | therīgāthāaṭṭhakathā | sakyadhītā | 网站标签 | 106:3 | 0.83 | 0.83 | kusalavatī-ကုသလဝတီ（0.91，0.83） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：kusalavatī-ကုသလဝတီ 0.83 |
| attha_ku_10 | apadānaaṭṭhakathā (pa) | 未知 | 未知 | 107:3 | 0.44 | 无同版本 | — | 116（0.855 / 0.852） | 2. WikiPali 有这本书，但没有这个版本 | attha_ku_10 / bio 116 大段漏文：bio 缺约 5335 字 |
| attha_ku_11 | apadānaaṭṭhakathā (du) | 未知 | 未知 | 107:3 | 0.44 | 无同版本 | Pāmokkha-ပါမောက္ခ（0.35，0.44） | 117（0.906 / 0.884） | 2. WikiPali 有这本书，但没有这个版本 | attha_ku_11 / bio 117 大段漏文：bio 缺约 17133 字 |
| attha_ku_11_sheet515 | apadānaaṭṭhakathā (du) | napasa(rankun)mū | 网站标签 | 107:3 | 0.44 | 0.44 | Pāmokkha-ပါမောက္ခ（0.61，0.44） |  | 3. WikiPali 有这个版本，但完成度低（< 50%） | WikiPali 同版本 channel：Pāmokkha-ပါမောက္ခ 0.44 |
| attha_ku_11_sheet514 | apadānaaṭṭhakathā (du) | napasa(rankun)mū | 网站标签 | 107:3 | 0.44 | 0.44 | Pāmokkha-ပါမောက္ခ（0.60，0.44） |  | 3. WikiPali 有这个版本，但完成度低（< 50%） | WikiPali 同版本 channel：Pāmokkha-ပါမောက္ခ 0.44 |
| attha_ku_12 | buddhavaṃsaaṭṭhakathā | mahājeyyamaṅkyoṅ? | 文本比对推测（相近，未确认） | 108:3 | 0.90 | 无同版本 | Kovidābhivaṃsa-ကောဝိဒါဘိဝံသ（0.58，0.90） | 118（0.549 / 0.557） | 2. WikiPali 有这本书，但没有这个版本 |  |
| attha_ku_12_sheet336 | buddhavaṃsaaṭṭhakathā | mahājeyyamaṅkyoṅ | 网站标签 | 108:3 | 0.90 | 0.90 | Kovidābhivaṃsa-ကောဝိဒါဘိဝံသ（0.83，0.90） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Kovidābhivaṃsa-ကောဝိဒါဘိဝံသ 0.90 |
| attha_ku_12_sheet335 | buddhavaṃsaaṭṭhakathā | buddhavasaaṭṭhakathā nissayamū | 网站标签 | 108:3 | 0.90 | 无同版本 | Kovidābhivaṃsa-ကောဝိဒါဘိဝံသ（0.58，0.90） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | 原属第 2 批；同章节第 2 批已有较大的另一版本 attha_ku_12（3.6 MB，本版本 3.5 MB），移到最后一批 |
| attha_ku_13_sheet150 | cariyāpiṭakaaṭṭhakathā | rhecharāto | 网站标签 | 109:3 | 无 | 无同版本 | — | 119（0.417 / 0.815） | 1. WikiPali 没有这本书 |  |
| attha_ku_18_01 | paṭisambhidāmaggaaṭṭhakathā (pa) | sāsanāre | 截图确认 | 120:3 | 0.99 | 0.99 | sāsanāre-သာသနာရေး（0.66，0.99） | 129（0.943 / 0.944） | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 attha_ku_18_01_sheet164（6.9 MB，本文件 4.5 MB；本文件⊂它 0.87，它⊂本文件 0.86） |
| attha_ku_18_01_sheet164 | paṭisambhidāmaggaaṭṭhakathā (pa) | sāsanāremū | 网站标签 | 120:3 | 0.99 | 0.99 | sāsanāre-သာသနာရေး（0.65，0.99） | 127（0.201 / 0.244）、128（0.211 / 0.150） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：sāsanāre-သာသနာရေး 0.99；同章节同版本的 attha_ku_18_01 暂不上传（重复） |
| attha_ku_18_02 | paṭisambhidāmaggaaṭṭhakathā (du) | sāsanāre | 截图确认 | 120:3 | 0.99 | 0.99 | sāsanāre-သာသနာရေး（0.77，0.99） | 130（0.944 / 0.946） | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 attha_ku_18_02_sheet165（5.8 MB，本文件 3.6 MB；本文件⊂它 0.87，它⊂本文件 0.85） |
| attha_ku_18_02_sheet165 | paṭisambhidāmaggaaṭṭhakathā (du) | sāsanāremū | 网站标签 | 120:3 | 0.99 | 0.99 | sāsanāre-သာသနာရေး（0.75，0.99） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：sāsanāre-သာသနာရေး 0.99；同章节同版本的 attha_ku_18_02 暂不上传（重复） |
| attha_ku_20 | nettippakaraṇaaṭṭhakathā | khyoṅkok | 截图确认 | 121:3 | 0.66 | 0.66 | arhaငasaddhammanandī-အရှင်သဒ္ဓမ္（0.84，0.66） | 131（0.884 / 0.819） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：arhaငasaddhammanandī-အရှင်သဒ္ဓမ္ 0.66；报告 5.6：bio 131 质量优于 attha_ku_20；同章节同版本的 attha_ku_20_sheet166、attha_ku_20_sheet167 暂不上传（重复） |
| attha_ku_20_sheet167 | nettippakaraṇaaṭṭhakathā | khyoṅkokmū | 网站标签 | 121:3 | 0.66 | 0.66 | arhaငasaddhammanandī-အရှင်သဒ္ဓမ္（0.61，0.66） |  | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 attha_ku_20（3.8 MB，本文件 2.4 MB；本文件⊂它 0.87，它⊂本文件 0.47） |
| attha_ku_20_sheet166 | nettippakaraṇaaṭṭhakathā | khyoṅkokmū | 网站标签 | 121:3 | 0.66 | 0.66 | arhaငasaddhammanandī-အရှင်သဒ္ဓမ္（0.77，0.66） |  | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 attha_ku_20（3.8 MB，本文件 2.7 MB；本文件⊂它 0.68，它⊂本文件 0.41） |
| attha_ku_zat_01_sheet337 | jātakaaṭṭhakathā (pa) | jayavatīmū | 网站标签 | 110:4 | 0.99 | 无同版本 | Sujanābhivaṃsa-သုဇနာဘိဝံသ（0.53，0.99） |  | 2. WikiPali 有这本书，但没有这个版本 |  |
| attha_ku_zat_02_sheet510 | jātakaaṭṭhakathā (du) | mahājeyyamaṅkyoṅ | 网站标签 | 111:3 | 0.60 | 0.39 | Kovidābhivaṃsa-ကောဝိဒါဘိဝံသ（0.90，0.39） | 121（0.184 / 0.411） | 3. WikiPali 有这个版本，但完成度低（< 50%） | WikiPali 同版本 channel：Kovidābhivaṃsa-ကောဝိဒါဘိဝံသ 0.39 |
| attha_ku_zat_04_sheet512 | jātakaaṭṭhakathā (ca) | mahājeyyamaṅkyoṅ | 网站标签 | 113:4 | 0.69 | 0.69 | Kovidābhivaṃsa-ကောဝိဒါဘိဝံသ（0.44，0.69） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Kovidābhivaṃsa-ကောဝိဒါဘိဝံသ 0.69 |
| attha_ku_zat_04_sheet511 | jātakaaṭṭhakathā (ca) | mahājeyyamaṅkyoṅ | 网站标签 | 113:4 | 0.69 | 0.69 | Kovidābhivaṃsa-ကောဝိဒါဘိဝံသ（0.79，0.69） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Kovidābhivaṃsa-ကောဝိဒါဘိဝံသ 0.69 |
| attha_ku_zat_05_sheet513 | jātakaaṭṭhakathā (pañca) | napasa | 网站标签 | 113:5312 | 0.95 | 无同版本 | Kesara-ကေသရ（0.33，0.95） |  | 2. WikiPali 有这本书，但没有这个版本 |  |
| attha_ku_zat_05_sheet513 | jātakaaṭṭhakathā (pañca) | napasa | 网站标签 | 114:1 | 0.60 | 0.60 | paññananda-ပညနန္ဒ（0.61，0.60） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：paññananda-ပညနန္ဒ 0.60 |
| attha_ku_zat_06_sheet151 | jātakaaṭṭhakathā (cha) | dantiuṅ | 网站标签 | 115:3 | 0.21 | 0.12 | နိဿယ（0.49，0.21） |  | 3. WikiPali 有这个版本，但完成度低（< 50%） | WikiPali 同版本 channel：danatiuna-ဒန့်တိုင် 0.12 |
| attha_ku_zat_06_sheet157 | jātakaaṭṭhakathā (cha) | dantiuṅ | 网站标签 | 115:3 | 0.21 | 0.12 | — |  | 3. WikiPali 有这个版本，但完成度低（< 50%） | WikiPali 同版本 channel：danatiuna-ဒန့်တိုင် 0.12 |
| attha_ku_zat_06_sheet156 | jātakaaṭṭhakathā (cha) | dantiuṅ | 网站标签 | 115:3 | 0.21 | 0.12 | — |  | 3. WikiPali 有这个版本，但完成度低（< 50%） | WikiPali 同版本 channel：danatiuna-ဒန့်တိုင် 0.12 |
| attha_ku_zat_06_sheet155 | jātakaaṭṭhakathā (cha) | dantiuṅ | 网站标签 | 115:3 | 0.21 | 0.12 | danatiuna-ဒန့်တိုင်（0.43，0.12） |  | 3. WikiPali 有这个版本，但完成度低（< 50%） | WikiPali 同版本 channel：danatiuna-ဒန့်တိုင် 0.12 |
| attha_ku_zat_06_sheet154 | jātakaaṭṭhakathā (cha) | dantiuṅ | 网站标签 | 115:3 | 0.21 | 0.12 | danatiuna-ဒန့်တိုင်（0.62，0.12） |  | 3. WikiPali 有这个版本，但完成度低（< 50%） | WikiPali 同版本 channel：danatiuna-ဒန့်တိုင် 0.12 |
| attha_ku_zat_06_sheet153 | jātakaaṭṭhakathā (cha) | dantiuṅ | 网站标签 | 115:3 | 0.21 | 0.12 | နိဿယ（0.43，0.21） |  | 3. WikiPali 有这个版本，但完成度低（< 50%） | WikiPali 同版本 channel：danatiuna-ဒန့်တိုင် 0.12 |
| attha_ku_zat_06_sheet152 | jātakaaṭṭhakathā (cha) | dantiuṅ | 网站标签 | 115:3 | 0.21 | 0.12 | — |  | 3. WikiPali 有这个版本，但完成度低（< 50%） | WikiPali 同版本 channel：danatiuna-ဒန့်တိုင် 0.12 |
| attha_ku_zat_07_sheet162 | jātakaaṭṭhakathā (satta) | dantiuṅ | 网站标签 | 117:3 | 0.71 | 0.71 | နိဿယ（0.38，0.71） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：နိဿယ 0.71 |
| attha_ku_zat_07_sheet161 | jātakaaṭṭhakathā (satta) | dantiuṅ | 网站标签 | 117:3 | 0.71 | 0.71 | နိဿယ（0.25，0.71） | 126（0.207 / 0.686） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：နိဿယ 0.71 |
| attha_ku_zat_07_sheet163 | jātakaaṭṭhakathā (satta) | dantiuṅ | 网站标签 | 117:3 | 0.71 | 0.71 | နိဿယ（0.21，0.71） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：နိဿယ 0.71 |
| attha_ku_zat_07_sheet160 | jātakaaṭṭhakathā (satta) | dantiuṅ | 网站标签 | 117:3 | 0.71 | 0.71 | နိဿယ（0.21，0.71） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：နိဿယ 0.71 |
| attha_ku_zat_07_sheet159 | jātakaaṭṭhakathā (satta) | dantiuṅ | 网站标签 | 117:3 | 0.71 | 0.71 | — |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：နိဿယ 0.71 |
| attha_ku_zat_07_sheet158 | jātakaaṭṭhakathā (satta) | dantiuṅ | 网站标签 | 117:3 | 0.71 | 0.71 | နိဿယ（0.49，0.71） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：နိဿယ 0.71 |
| attha_bi_01_sheet173 | dhammasaṅgaṇīaṭṭhakathā | prañmū | 网站标签 | 96:4 | 0.94 | 0.28 | နိဿယ（0.82，0.28） |  | 3. WikiPali 有这个版本，但完成度低（< 50%） | WikiPali 同版本 channel：နိဿယ 0.28 |
| attha_bi_01_sheet175 | dhammasaṅgaṇīaṭṭhakathā | prañmū | 网站标签 | 96:4 | 0.94 | 0.28 | နိဿယ（0.37，0.28） |  | 3. WikiPali 有这个版本，但完成度低（< 50%） | WikiPali 同版本 channel：နိဿယ 0.28 |
| attha_bi_01_sheet176 | dhammasaṅgaṇīaṭṭhakathā | bhāṭīmū | 网站标签 | 96:4 | 0.94 | 0.94 | နိဿယ（0.43，0.28） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.94 |
| attha_bi_01_sheet177 | dhammasaṅgaṇīaṭṭhakathā | bhāṭīmū | 网站标签 | 96:4 | 0.94 | 0.94 | Bhāsāṭīkā-ဘာသာဋီကာ（0.54，0.94） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.94 |
| attha_bi_01_sheet178 | dhammasaṅgaṇīaṭṭhakathā | bhāṭīmū | 网站标签 | 96:4 | 0.94 | 0.94 | Bhāsāṭīkā-ဘာသာဋီကာ（0.63，0.94） | 147（0.281 / 0.551） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.94 |
| attha_bi_01_sheet179 | dhammasaṅgaṇīaṭṭhakathā | bhāṭīmū | 网站标签 | 96:4 | 0.94 | 0.94 | Bhāsāṭīkā-ဘာသာဋီကာ（0.37，0.94） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.94 |
| attha_bi_01_sheet174 | dhammasaṅgaṇīaṭṭhakathā | prañmū | 网站标签 | 96:4 | 0.94 | 0.28 | နိဿယ（0.39，0.28） |  | 3. WikiPali 有这个版本，但完成度低（< 50%） | WikiPali 同版本 channel：နိဿယ 0.28 |
| attha_bi_02_sheet180 | vibhaṅgaaṭṭhakathā | bhāṭīmū | 网站标签 | 97:4 | 0.93 | 0.93 | Bhāsāṭīkā-ဘာသာဋီကာ（0.49，0.93） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.93 |
| attha_bi_02_sheet181 | vibhaṅgaaṭṭhakathā | bhāṭīmū | 网站标签 | 97:4 | 0.93 | 0.93 | Bhāsāṭīkā-ဘာသာဋီကာ（0.55，0.93） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.93 |
| attha_bi_02_sheet182 | vibhaṅgaaṭṭhakathā | bhāṭīmū | 网站标签 | 97:4 | 0.93 | 0.93 | Bhāsāṭīkā-ဘာသာဋီကာ（0.57，0.93） | 148（0.501 / 0.617） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.93 |
| attha_bi_03_sheet184 | pañcapakaraṇaaṭṭhakathā | bhāṭī | 网站标签 | 98:4 | 0.96 | 0.96 | Bhāsāṭīkā-ဘာသာဋီကာ（0.28，0.96） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.96 |
| attha_bi_03_sheet184 | pañcapakaraṇaaṭṭhakathā | bhāṭī | 网站标签 | 98:173 | 0.84 | 0.84 | Bhāsāṭīkā-ဘာသာဋီကာ（0.32，0.84） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.84 |
| attha_bi_03_sheet184 | pañcapakaraṇaaṭṭhakathā | bhāṭī | 网站标签 | 98:474 | 0.97 | 0.97 | Bhāsāṭīkā-ဘာသာဋီကာ（0.51，0.97） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.97 |
| attha_bi_03_sheet184 | pañcapakaraṇaaṭṭhakathā | bhāṭī | 网站标签 | 98:1623 | 0.95 | 0.95 | Bhāsāṭīkā-ဘာသာဋီကာ（0.29，0.95） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.95 |
| attha_bi_03_sheet184 | pañcapakaraṇaaṭṭhakathā | bhāṭī | 网站标签 | 98:1880 | 0.92 | 0.92 | Bhāsāṭīkā-ဘာသာဋီကာ（0.23，0.92） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.92 |
| attha_bi_03_sheet183 | pañcapakaraṇaaṭṭhakathā | bhāṭī | 网站标签 | 98:4 | 0.96 | 0.96 | Bhāsāṭīkā-ဘာသာဋီကာ（0.82，0.96） | 149（0.280 / 0.723） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.96 |
| attha_bi_03_sheet183 | pañcapakaraṇaaṭṭhakathā | bhāṭī | 网站标签 | 98:173 | 0.84 | 0.84 | Bhāsāṭīkā-ဘာသာဋီကာ（0.83，0.84） | 149（0.280 / 0.723） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.84 |
| attha_bi_03_sheet183 | pañcapakaraṇaaṭṭhakathā | bhāṭī | 网站标签 | 98:474 | 0.97 | 0.97 | Bhāsāṭīkā-ဘာသာဋီကာ（0.23，0.97） | 149（0.280 / 0.723） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.97 |
| attha_bi_03_sheet183 | pañcapakaraṇaaṭṭhakathā | bhāṭī | 网站标签 | 98:1623 | 0.95 | 0.95 | Bhāsāṭīkā-ဘာသာဋီကာ（0.28，0.95） | 149（0.280 / 0.723） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.95 |
| attha_bi_03_sheet183 | pañcapakaraṇaaṭṭhakathā | bhāṭī | 网站标签 | 98:1880 | 0.92 | 0.92 | Bhāsāṭīkā-ဘာသာဋီကာ（0.27，0.92） | 149（0.280 / 0.723） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.92 |
| attha_bi_03_sheet185 | pañcapakaraṇaaṭṭhakathā | bhāṭī | 网站标签 | 98:4 | 0.96 | 0.96 | Bhāsāṭīkā-ဘာသာဋီကာ（0.21，0.96） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.96 |
| attha_bi_03_sheet185 | pañcapakaraṇaaṭṭhakathā | bhāṭī | 网站标签 | 98:173 | 0.84 | 0.84 | Bhāsāṭīkā-ဘာသာဋီကာ（0.24，0.84） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.84 |
| attha_bi_03_sheet185 | pañcapakaraṇaaṭṭhakathā | bhāṭī | 网站标签 | 98:474 | 0.97 | 0.97 | Bhāsāṭīkā-ဘာသာဋီကာ（0.60，0.97） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.97 |
| attha_bi_03_sheet185 | pañcapakaraṇaaṭṭhakathā | bhāṭī | 网站标签 | 98:1623 | 0.95 | 0.95 | Bhāsāṭīkā-ဘာသာဋီကာ（0.21，0.95） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.95 |
| attha_bi_03_sheet185 | pañcapakaraṇaaṭṭhakathā | bhāṭī | 网站标签 | 98:1880 | 0.92 | 0.92 | — |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.92 |
| attha_bi_03_sheet186 | pañcapakaraṇaaṭṭhakathā | bhāṭī | 网站标签 | 98:4 | 0.96 | 0.96 | Bhāsāṭīkā-ဘာသာဋီကာ（0.27，0.96） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.96 |
| attha_bi_03_sheet186 | pañcapakaraṇaaṭṭhakathā | bhāṭī | 网站标签 | 98:173 | 0.84 | 0.84 | Bhāsāṭīkā-ဘာသာဋီကာ（0.28，0.84） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.84 |
| attha_bi_03_sheet186 | pañcapakaraṇaaṭṭhakathā | bhāṭī | 网站标签 | 98:474 | 0.97 | 0.97 | — |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.97 |
| attha_bi_03_sheet186 | pañcapakaraṇaaṭṭhakathā | bhāṭī | 网站标签 | 98:1623 | 0.95 | 0.95 | Bhāsāṭīkā-ဘာသာဋီကာ（0.87，0.95） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.95 |
| attha_bi_03_sheet186 | pañcapakaraṇaaṭṭhakathā | bhāṭī | 网站标签 | 98:1880 | 0.92 | 0.92 | Bhāsāṭīkā-ဘာသာဋီကာ（0.23，0.92） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.92 |
| attha_bi_03_sheet187 | pañcapakaraṇaaṭṭhakathā | bhāṭī | 网站标签 | 98:4 | 0.96 | 0.96 | Bhāsāṭīkā-ဘာသာဋီကာ（0.35，0.96） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.96 |
| attha_bi_03_sheet187 | pañcapakaraṇaaṭṭhakathā | bhāṭī | 网站标签 | 98:173 | 0.84 | 0.84 | Bhāsāṭīkā-ဘာသာဋီကာ（0.30，0.84） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.84 |
| attha_bi_03_sheet187 | pañcapakaraṇaaṭṭhakathā | bhāṭī | 网站标签 | 98:474 | 0.97 | 0.97 | Bhāsāṭīkā-ဘာသာဋီကာ（0.21，0.97） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.97 |
| attha_bi_03_sheet187 | pañcapakaraṇaaṭṭhakathā | bhāṭī | 网站标签 | 98:1623 | 0.95 | 0.95 | Bhāsāṭīkā-ဘာသာဋီကာ（0.32，0.95） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.95 |
| attha_bi_03_sheet187 | pañcapakaraṇaaṭṭhakathā | bhāṭī | 网站标签 | 98:1880 | 0.92 | 0.92 | Bhāsāṭīkā-ဘာသာဋီကာ（0.85，0.92） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.92 |
| tika_vi_01 | sāratthadīpanīṭīkā (pa) | 未知 | 未知 | 204:3 | 0.63 | 无同版本 | နိဿယ（0.60，0.63） | 012（0.389 / 0.430） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | 原属第 2 批；同章节第 2 批已有较大的另一版本 tika_vi_01_sheet527、tika_vi_01_sheet528、tika_vi_01_sheet534（8.2 MB，本版本 4.1 MB），移到最后一批 |
| tika_vi_01_sheet528 | sāratthadīpanīṭīkā (pa) | rhemū | 网站标签 | 204:3 | 0.63 | 无同版本 | နိဿယ（0.57，0.63） |  | 2. WikiPali 有这本书，但没有这个版本 |  |
| tika_vi_01_sheet527 | sāratthadīpanīṭīkā (pa) | rhemū | 网站标签 | 204:3 | 0.63 | 无同版本 | နိဿယ（0.35，0.63） |  | 2. WikiPali 有这本书，但没有这个版本 |  |
| tika_vi_01_sheet534 | sāratthadīpanīṭīkā (pa) | rhemū | 网站标签 | 204:3 | 0.63 | 无同版本 | နိဿယ（0.50，0.63） |  | 2. WikiPali 有这本书，但没有这个版本 |  |
| tika_vi_02_sheet529 | sāratthadīpanīṭīkā (du) | rhemū | 网站标签 | 205:3 | 0.37 | 0.37 | နိဿယ（0.97，0.37） |  | 3. WikiPali 有这个版本，但完成度低（< 50%） | WikiPali 同版本 channel：နိဿယ 0.37 |
| tika_vi_02_sheet530 | sāratthadīpanīṭīkā (du) | rhemū | 网站标签 | 205:3 | 0.37 | 0.37 | နိဿယ（0.35，0.37） |  | 3. WikiPali 有这个版本，但完成度低（< 50%） | WikiPali 同版本 channel：နိဿယ 0.37 |
| tika_vi_02_sheet531 | sāratthadīpanīṭīkā (du) | rhemū | 网站标签 | 205:3 | 0.37 | 0.37 | နိဿယ（0.35，0.37） | 014（0.266 / 0.401） | 3. WikiPali 有这个版本，但完成度低（< 50%） | WikiPali 同版本 channel：နိဿယ 0.37 |
| tika_vi_03_sheet533 | sāratthadīpanīṭīkā (ta) | rhemū | 网站标签 | 206:3 | 0.02 | 无同版本 | နိဿယ（0.36，0.02） |  | 2. WikiPali 有这本书，但没有这个版本 |  |
| tika_vi_03_sheet533 | sāratthadīpanīṭīkā (ta) | rhemū | 网站标签 | 206:717 | 无 | 无同版本 | — |  | 1. WikiPali 没有这本书 |  |
| tika_vi_03_sheet533 | sāratthadīpanīṭīkā (ta) | rhemū | 网站标签 | 206:1753 | 无 | 无同版本 | — |  | 1. WikiPali 没有这本书 |  |
| tika_vi_03_sheet533 | sāratthadīpanīṭīkā (ta) | rhemū | 网站标签 | 206:2154 | 无 | 无同版本 | — |  | 1. WikiPali 没有这本书 |  |
| tika_vi_03_sheet532 | sāratthadīpanīṭīkā (ta) | rhemū | 网站标签 | 206:3 | 0.02 | 无同版本 | နိဿယ（0.67，0.02） |  | 2. WikiPali 有这本书，但没有这个版本 |  |
| tika_vi_03_sheet532 | sāratthadīpanīṭīkā (ta) | rhemū | 网站标签 | 206:717 | 无 | 无同版本 | — |  | 1. WikiPali 没有这本书 |  |
| tika_vi_03_sheet532 | sāratthadīpanīṭīkā (ta) | rhemū | 网站标签 | 206:1753 | 无 | 无同版本 | — |  | 1. WikiPali 没有这本书 |  |
| tika_vi_03_sheet532 | sāratthadīpanīṭīkā (ta) | rhemū | 网站标签 | 206:2154 | 无 | 无同版本 | — |  | 1. WikiPali 没有这本书 |  |
| tika_vi_04_sheet191 | vajirabuddhiṭīkā | chaṅtaimū | 网站标签 | 209:3 | 0.98 | 0.98 | arhaငaindāsabha（0.42，0.98） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：arhaငaindāsabha 0.98 |
| tika_vi_04_sheet191 | vajirabuddhiṭīkā | chaṅtaimū | 网站标签 | 209:166 | 0.98 | 0.98 | arhaငaindāsabha（0.39，0.98） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：arhaငaindāsabha 0.98 |
| tika_vi_04_sheet191 | vajirabuddhiṭīkā | chaṅtaimū | 网站标签 | 209:992 | 0.99 | 0.99 | arhaငaindāsabha（0.82，0.99） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：arhaငaindāsabha 0.99 |
| tika_vi_04_sheet191 | vajirabuddhiṭīkā | chaṅtaimū | 网站标签 | 209:1708 | 0.98 | 0.98 | arhaငaindāsabha（0.87，0.98） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：arhaငaindāsabha 0.98 |
| tika_vi_04_sheet191 | vajirabuddhiṭīkā | chaṅtaimū | 网站标签 | 209:2217 | 0.98 | 0.98 | arhaငaindāsabha（0.87，0.98） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：arhaငaindāsabha 0.98 |
| tika_vi_04_sheet191 | vajirabuddhiṭīkā | chaṅtaimū | 网站标签 | 209:2428 | 0.99 | 0.99 | arhaငaindāsabha（0.91，0.99） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：arhaငaindāsabha 0.99 |
| tika_vi_04_sheet190 | vajirabuddhiṭīkā | chaṅtaimū | 网站标签 | 209:3 | 0.98 | 0.98 | arhaငaindāsabha（0.77，0.98） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：arhaငaindāsabha 0.98 |
| tika_vi_04_sheet190 | vajirabuddhiṭīkā | chaṅtaimū | 网站标签 | 209:166 | 0.98 | 0.98 | arhaငaindāsabha（0.81，0.98） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：arhaငaindāsabha 0.98 |
| tika_vi_04_sheet190 | vajirabuddhiṭīkā | chaṅtaimū | 网站标签 | 209:992 | 0.99 | 0.99 | arhaငaindāsabha（0.37，0.99） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：arhaငaindāsabha 0.99 |
| tika_vi_04_sheet190 | vajirabuddhiṭīkā | chaṅtaimū | 网站标签 | 209:1708 | 0.98 | 0.98 | arhaငaindāsabha（0.39，0.98） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：arhaငaindāsabha 0.98 |
| tika_vi_04_sheet190 | vajirabuddhiṭīkā | chaṅtaimū | 网站标签 | 209:2217 | 0.98 | 0.98 | arhaငaindāsabha（0.39，0.98） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：arhaငaindāsabha 0.98 |
| tika_vi_04_sheet190 | vajirabuddhiṭīkā | chaṅtaimū | 网站标签 | 209:2428 | 0.99 | 0.99 | arhaငaindāsabha（0.41，0.99） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：arhaငaindāsabha 0.99 |
| tika_vi_05 | vimativinodanīṭīkā (pa) | arhaṅindāsabhamū | 文本比对推测 | 210:3 | 1.00 | 1.00 | arhaငaindāsabha（0.58，1.00） | 013（0.271 / 0.312）、018（0.919 / 0.900） | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 tika_vi_05_sheet188（5.6 MB，本文件 4.2 MB；本文件⊂它 0.68，它⊂本文件 0.72） |
| tika_vi_05_sheet188 | vimativinodanīṭīkā (pa) | arhaṅindāsabhamū | 网站标签 | 210:3 | 1.00 | 1.00 | arhaငaindāsabha（0.60，1.00） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：arhaငaindāsabha 1.00；同章节同版本的 tika_vi_05 暂不上传（重复） |
| tika_vi_06 | vimativinodanīṭīkā (du) | arhaṅindāsabha | 截图确认 | 210:1658 | 0.99 | 0.99 | arhaငaindāsabha（0.88，0.99） | 019（0.938 / 0.931） | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 tika_vi_06_sheet189（4.3 MB，本文件 3.0 MB；本文件⊂它 0.74，它⊂本文件 0.78） |
| tika_vi_06 | vimativinodanīṭīkā (du) | arhaṅindāsabha | 截图确认 | 210:1779 | 0.99 | 0.99 | arhaငaindāsabha（0.88，0.99） | 019（0.938 / 0.931） | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 tika_vi_06_sheet189（4.3 MB，本文件 3.0 MB；本文件⊂它 0.74，它⊂本文件 0.78） |
| tika_vi_06 | vimativinodanīṭīkā (du) | arhaṅindāsabha | 截图确认 | 210:2431 | 1.00 | 1.00 | arhaငaindāsabha（0.90，1.00） | 019（0.938 / 0.931） | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 tika_vi_06_sheet189（4.3 MB，本文件 3.0 MB；本文件⊂它 0.74，它⊂本文件 0.78） |
| tika_vi_06 | vimativinodanīṭīkā (du) | arhaṅindāsabha | 截图确认 | 210:2792 | 0.99 | 0.99 | arhaငaindāsabha（0.86，0.99） | 019（0.938 / 0.931） | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 tika_vi_06_sheet189（4.3 MB，本文件 3.0 MB；本文件⊂它 0.74，它⊂本文件 0.78） |
| tika_vi_06_sheet189 | vimativinodanīṭīkā (du) | arhaṅindāsabhamū | 网站标签 | 210:1658 | 0.99 | 0.99 | arhaငaindāsabha（0.91，0.99） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：arhaငaindāsabha 0.99；同章节同版本的 tika_vi_06 暂不上传（重复） |
| tika_vi_06_sheet189 | vimativinodanīṭīkā (du) | arhaṅindāsabhamū | 网站标签 | 210:1779 | 0.99 | 0.99 | arhaငaindāsabha（0.87，0.99） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：arhaငaindāsabha 0.99；同章节同版本的 tika_vi_06 暂不上传（重复） |
| tika_vi_06_sheet189 | vimativinodanīṭīkā (du) | arhaṅindāsabhamū | 网站标签 | 210:2431 | 1.00 | 1.00 | arhaငaindāsabha（0.92，1.00） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：arhaငaindāsabha 1.00；同章节同版本的 tika_vi_06 暂不上传（重复） |
| tika_vi_06_sheet189 | vimativinodanīṭīkā (du) | arhaṅindāsabhamū | 网站标签 | 210:2792 | 0.99 | 0.99 | arhaငaindāsabha（0.91，0.99） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：arhaငaindāsabha 0.99；同章节同版本的 tika_vi_06 暂不上传（重复） |
| tika_di_01_02 | sīlakkhandhavaggaabhinavaṭīkā (pa) | ñoṅram | 截图确认 | 188:3 | 0.99 | 0.99 | နိဿယ（0.90，0.99） | 037（0.953 / 0.925） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：နိဿယ 0.99；同章节同版本的 tika_di_01_02_sheet195、tika_di_01_02_sheet194 暂不上传（重复） |
| tika_di_01_02_sheet195 | sīlakkhandhavaggaabhinavaṭīkā (pa) | ñoṅrammū | 网站标签 | 188:3 | 0.99 | 0.99 | နိဿယ（0.84，0.99） |  | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 tika_di_01_02（8.2 MB，本文件 5.6 MB；本文件⊂它 0.73，它⊂本文件 0.44） |
| tika_di_01_02_sheet194 | sīlakkhandhavaggaabhinavaṭīkā (pa) | ñoṅrammū | 网站标签 | 188:3 | 0.99 | 0.99 | နိဿယ（0.52，0.99） |  | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 tika_di_01_02（8.2 MB，本文件 4.8 MB；本文件⊂它 0.64，它⊂本文件 0.34） |
| tika_di_01_03 | sīlakkhandhavaggaabhinavaṭīkā (du) | ñoṅram | 截图确认 | 189:3 | 0.97 | 0.97 | နိဿယ（0.84，0.97） | 038（0.949 / 0.931） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：နိဿယ 0.97；同章节同版本的 tika_di_01_03_sheet196、tika_di_01_03_sheet197 暂不上传（重复） |
| tika_di_01_03_sheet196 | sīlakkhandhavaggaabhinavaṭīkā (du) | ñoṅrammū | 网站标签 | 189:3 | 0.97 | 0.97 | နိဿယ（0.55，0.97） |  | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 tika_di_01_03（6.6 MB，本文件 4.9 MB；本文件⊂它 0.72，它⊂本文件 0.46） |
| tika_di_01_03_sheet197 | sīlakkhandhavaggaabhinavaṭīkā (du) | ñoṅrammū | 网站标签 | 189:3 | 0.97 | 0.97 | နိဿယ（0.74，0.97） |  | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 tika_di_01_03（6.6 MB，本文件 3.6 MB；本文件⊂它 0.73，它⊂本文件 0.36） |
| tika_di_02_sheet198 | mahāvaggaṭīkā | ūpaññissaramū | 网站标签 | 186:3 | 0.99 | 0.99 | နိဿယ（0.57，0.99） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：နိဿယ 0.99 |
| tika_di_02_sheet199 | mahāvaggaṭīkā | ūpaññissaramū | 网站标签 | 186:3 | 0.99 | 0.99 | နိဿယ（0.56，0.99） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：နိဿယ 0.99 |
| tika_di_03_sheet526 | pāthikavaggaṭīkā | mahājeyyamaṅkyoṅ | 网站标签 | 187:3 | 无 | 无同版本 | — |  | 1. WikiPali 没有这本书 |  |
| tika_bi_01 | dhammasaṅgaṇīmūlaṭīkā | bhāṭī | 截图确认 | 172:3 | 0.77 | 0.77 | Bhāsāṭīkā-ဘာသာဋီကာ（0.75，0.77） | 150（0.665 / 0.911） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.77；同章节同版本的 tika_bi_01_sheet207、tika_bi_01_sheet205、tika_bi_01_sheet525、tika_bi_01_sheet206 暂不上传（重复） |
| tika_bi_01_sheet205 | dhammasaṅgaṇīmūlaṭīkā | bhāṭīmū | 网站标签 | 172:3 | 0.77 | 0.77 | Bhāsāṭīkā-ဘာသာဋီကာ（0.68，0.77） |  | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 tika_bi_01（1.9 MB，本文件 1.3 MB；本文件⊂它 0.63，它⊂本文件 0.37） |
| tika_bi_01_sheet204 | dhammasaṅgaṇīmūlaṭīkā | bhāṭīmū | 网站标签 | 172:3 | 0.77 | 0.77 | Bhāsāṭīkā-ဘာသာဋီကာ（0.41，0.77） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.77；同章节同版本的 tika_bi_01_sheet524 暂不上传（重复） |
| tika_bi_01_sheet206 | dhammasaṅgaṇīmūlaṭīkā | bhāṭīmū | 网站标签 | 172:3 | 0.77 | 0.77 | Bhāsāṭīkā-ဘာသာဋီကာ（0.25，0.77） |  | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 tika_bi_01（1.9 MB，本文件 1.1 MB；本文件⊂它 0.62，它⊂本文件 0.32） |
| tika_bi_01_sheet207 | dhammasaṅgaṇīmūlaṭīkā | bhāṭīmū | 网站标签 | 172:3 | 0.77 | 0.77 | Bhāsāṭīkā-ဘာသာဋီကာ（0.38，0.77） |  | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 tika_bi_01（1.9 MB，本文件 1.3 MB；本文件⊂它 0.60，它⊂本文件 0.35） |
| tika_bi_01_sheet328 | dhammasaṅgaṇīmūlaṭīkā | gūkrī | 网站标签 | 172:3 | 0.77 | 无同版本 | Bhāsāṭīkā-ဘာသာဋီကာ（0.33，0.77） |  | 2. WikiPali 有这本书，但没有这个版本 |  |
| tika_bi_01_sheet329 | dhammasaṅgaṇīmūlaṭīkā | gūkrī | 网站标签 | 172:3 | 0.77 | 无同版本 | Bhāsāṭīkā-ဘာသာဋီကာ（0.38，0.77） |  | 2. WikiPali 有这本书，但没有这个版本 |  |
| tika_bi_01_sheet525 | dhammasaṅgaṇīmūlaṭīkā | bhāṭīmū | 网站标签 | 172:3 | 0.77 | 0.77 | Bhāsāṭīkā-ဘာသာဋီကာ（0.69，0.77） |  | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 tika_bi_01（1.9 MB，本文件 1.3 MB；本文件⊂它 0.65，它⊂本文件 0.38） |
| tika_bi_01_sheet524 | dhammasaṅgaṇīmūlaṭīkā | bhāṭīmū | 网站标签 | 172:3 | 0.77 | 0.77 | Bhāsāṭīkā-ဘာသာဋီကာ（0.41，0.77） |  | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 tika_bi_01_sheet204（1.8 MB，本文件 1.8 MB；本文件⊂它 0.91，它⊂本文件 0.91） |
| tika_bi_01_sheet535 | dhammasaṅgaṇīmūlaṭīkā | krākhaṃ | 网站标签 | 172:3 | 0.77 | 无同版本 | Bhāsāṭīkā-ဘာသာဋီကာ（0.39，0.77） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | 原属第 2 批；同章节第 2 批已有较大的另一版本 tika_bi_01_sheet328、tika_bi_01_sheet329（3.9 MB，本版本 3.1 MB），移到最后一批 |
| tika_bi_02_01_sheet209 | vibhaṅgamūlaṭīkā (pa) | bhāṭīmū | 网站标签 | 173:3 | 0.81 | 0.81 | Bhāsāṭīkā-ဘာသာဋီကာ（0.62，0.81） | 152（0.829 / 0.217） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.81 |
| tika_bi_02_01_sheet208 | vibhaṅgamūlaṭīkā (pa) | bhāṭīmū | 网站标签 | 173:3 | 0.81 | 0.81 | Bhāsāṭīkā-ဘာသာဋီကာ（0.56，0.81） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.81 |
| tika_bi_02_01_sheet210 | vibhaṅgamūlaṭīkā (pa) | bhāṭīmū | 网站标签 | 173:3 | 0.81 | 0.81 | Bhāsāṭīkā-ဘာသာဋီကာ（0.31，0.81） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.81 |
| tika_bi_02_01_sheet331 | vibhaṅgamūlaṭīkā (pa) | gūkrī | 网站标签 | 173:3 | 0.81 | 无同版本 | Bhāsāṭīkā-ဘာသာဋီကာ（0.39，0.81） |  | 2. WikiPali 有这本书，但没有这个版本 |  |
| tika_bi_02_01_sheet330 | vibhaṅgamūlaṭīkā (pa) | gūkrī | 网站标签 | 173:3 | 0.81 | 无同版本 | Bhāsāṭīkā-ဘာသာဋီကာ（0.39，0.81） |  | 2. WikiPali 有这本书，但没有这个版本 |  |
| tika_bi_03_sheet213 | pañcapakaraṇamūlaṭīkā | bhāṭīmū | 网站标签 | 174:4 | 0.98 | 0.98 | — |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.98 |
| tika_bi_03_sheet213 | pañcapakaraṇamūlaṭīkā | bhāṭīmū | 网站标签 | 174:100 | 0.99 | 0.99 | — |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.99 |
| tika_bi_03_sheet213 | pañcapakaraṇamūlaṭīkā | bhāṭīmū | 网站标签 | 174:201 | 0.94 | 0.94 | Bhāsāṭīkā-ဘာသာဋီကာ（0.51，0.94） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.94 |
| tika_bi_03_sheet213 | pañcapakaraṇamūlaṭīkā | bhāṭīmū | 网站标签 | 174:865 | 0.94 | 0.94 | — |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.94 |
| tika_bi_03_sheet213 | pañcapakaraṇamūlaṭīkā | bhāṭīmū | 网站标签 | 174:1059 | 0.98 | 0.98 | — |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.98 |
| tika_bi_03_sheet214 | pañcapakaraṇamūlaṭīkā | bhāṭī | 网站标签 | 174:4 | 0.98 | 0.98 | Bhāsāṭīkā-ဘာသာဋီကာ（0.33，0.98） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.98 |
| tika_bi_03_sheet214 | pañcapakaraṇamūlaṭīkā | bhāṭī | 网站标签 | 174:100 | 0.99 | 0.99 | Bhāsāṭīkā-ဘာသာဋီကာ（0.31，0.99） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.99 |
| tika_bi_03_sheet214 | pañcapakaraṇamūlaṭīkā | bhāṭī | 网站标签 | 174:201 | 0.94 | 0.94 | Bhāsāṭīkā-ဘာသာဋီကာ（0.23，0.94） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.94 |
| tika_bi_03_sheet214 | pañcapakaraṇamūlaṭīkā | bhāṭī | 网站标签 | 174:865 | 0.94 | 0.94 | Bhāsāṭīkā-ဘာသာဋီကာ（0.90，0.94） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.94 |
| tika_bi_03_sheet214 | pañcapakaraṇamūlaṭīkā | bhāṭī | 网站标签 | 174:1059 | 0.98 | 0.98 | Bhāsāṭīkā-ဘာသာဋီကာ（0.26，0.98） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.98 |
| tika_bi_03_sheet212 | pañcapakaraṇamūlaṭīkā | bhāṭīmū | 网站标签 | 174:4 | 0.98 | 0.98 | Bhāsāṭīkā-ဘာသာဋီကာ（0.23，0.98） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.98 |
| tika_bi_03_sheet212 | pañcapakaraṇamūlaṭīkā | bhāṭīmū | 网站标签 | 174:100 | 0.99 | 0.99 | Bhāsāṭīkā-ဘာသာဋီကာ（0.25，0.99） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.99 |
| tika_bi_03_sheet212 | pañcapakaraṇamūlaṭīkā | bhāṭīmū | 网站标签 | 174:201 | 0.94 | 0.94 | Bhāsāṭīkā-ဘာသာဋီကာ（0.54，0.94） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.94 |
| tika_bi_03_sheet212 | pañcapakaraṇamūlaṭīkā | bhāṭīmū | 网站标签 | 174:865 | 0.94 | 0.94 | Bhāsāṭīkā-ဘာသာဋီကာ（0.23，0.94） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.94 |
| tika_bi_03_sheet212 | pañcapakaraṇamūlaṭīkā | bhāṭīmū | 网站标签 | 174:1059 | 0.98 | 0.98 | Bhāsāṭīkā-ဘာသာဋီကာ（0.21，0.98） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.98 |
| tika_bi_03_sheet215 | pañcapakaraṇamūlaṭīkā | bhāṭī | 网站标签 | 174:4 | 0.98 | 0.98 | Bhāsāṭīkā-ဘာသာဋီကာ（0.39，0.98） | 154（0.454 / 0.487） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.98 |
| tika_bi_03_sheet215 | pañcapakaraṇamūlaṭīkā | bhāṭī | 网站标签 | 174:100 | 0.99 | 0.99 | Bhāsāṭīkā-ဘာသာဋီကာ（0.34，0.99） | 154（0.454 / 0.487） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.99 |
| tika_bi_03_sheet215 | pañcapakaraṇamūlaṭīkā | bhāṭī | 网站标签 | 174:201 | 0.94 | 0.94 | Bhāsāṭīkā-ဘာသာဋီကာ（0.28，0.94） | 154（0.454 / 0.487） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.94 |
| tika_bi_03_sheet215 | pañcapakaraṇamūlaṭīkā | bhāṭī | 网站标签 | 174:865 | 0.94 | 0.94 | Bhāsāṭīkā-ဘာသာဋီကာ（0.38，0.94） | 154（0.454 / 0.487） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.94 |
| tika_bi_03_sheet215 | pañcapakaraṇamūlaṭīkā | bhāṭī | 网站标签 | 174:1059 | 0.98 | 0.98 | Bhāsāṭīkā-ဘာသာဋီကာ（0.89，0.98） | 154（0.454 / 0.487） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.98 |
| tika_bi_03_sheet211 | pañcapakaraṇamūlaṭīkā | bhāṭī | 网站标签 | 174:4 | 0.98 | 0.98 | Bhāsāṭīkā-ဘာသာဋီကာ（0.88，0.98） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.98 |
| tika_bi_03_sheet211 | pañcapakaraṇamūlaṭīkā | bhāṭī | 网站标签 | 174:100 | 0.99 | 0.99 | Bhāsāṭīkā-ဘာသာဋီကာ（0.89，0.99） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.99 |
| tika_bi_03_sheet211 | pañcapakaraṇamūlaṭīkā | bhāṭī | 网站标签 | 174:201 | 0.94 | 0.94 | Bhāsāṭīkā-ဘာသာဋီကာ（0.24，0.94） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.94 |
| tika_bi_03_sheet211 | pañcapakaraṇamūlaṭīkā | bhāṭī | 网站标签 | 174:865 | 0.94 | 0.94 | Bhāsāṭīkā-ဘာသာဋီကာ（0.31，0.94） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.94 |
| tika_bi_03_sheet211 | pañcapakaraṇamūlaṭīkā | bhāṭī | 网站标签 | 174:1059 | 0.98 | 0.98 | Bhāsāṭīkā-ဘာသာဋီကာ（0.29，0.98） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.98 |
| tika_bi_03_sheet332 | pañcapakaraṇamūlaṭīkā | gūkrī | 网站标签 | 174:4 | 0.98 | 无同版本 | Bhāsāṭīkā-ဘာသာဋီကာ（0.51，0.98） |  | 2. WikiPali 有这本书，但没有这个版本 |  |
| tika_bi_03_sheet332 | pañcapakaraṇamūlaṭīkā | gūkrī | 网站标签 | 174:100 | 0.99 | 无同版本 | Bhāsāṭīkā-ဘာသာဋီကာ（0.48，0.99） |  | 2. WikiPali 有这本书，但没有这个版本 |  |
| tika_bi_03_sheet332 | pañcapakaraṇamūlaṭīkā | gūkrī | 网站标签 | 174:201 | 0.94 | 无同版本 | Bhāsāṭīkā-ဘာသာဋီကာ（0.49，0.94） |  | 2. WikiPali 有这本书，但没有这个版本 |  |
| tika_bi_03_sheet332 | pañcapakaraṇamūlaṭīkā | gūkrī | 网站标签 | 174:865 | 0.94 | 无同版本 | Bhāsāṭīkā-ဘာသာဋီကာ（0.29，0.94） |  | 2. WikiPali 有这本书，但没有这个版本 |  |
| tika_bi_03_sheet332 | pañcapakaraṇamūlaṭīkā | gūkrī | 网站标签 | 174:1059 | 0.98 | 无同版本 | Bhāsāṭīkā-ဘာသာဋီကာ（0.26，0.98） |  | 2. WikiPali 有这本书，但没有这个版本 |  |
| tika_bi_03_sheet333 | pañcapakaraṇamūlaṭīkā | gūkrī | 网站标签 | 174:4 | 0.98 | 无同版本 | Bhāsāṭīkā-ဘာသာဋီကာ（0.29，0.98） |  | 2. WikiPali 有这本书，但没有这个版本 |  |
| tika_bi_03_sheet333 | pañcapakaraṇamūlaṭīkā | gūkrī | 网站标签 | 174:100 | 0.99 | 无同版本 | Bhāsāṭīkā-ဘာသာဋီကာ（0.33，0.99） |  | 2. WikiPali 有这本书，但没有这个版本 |  |
| tika_bi_03_sheet333 | pañcapakaraṇamūlaṭīkā | gūkrī | 网站标签 | 174:201 | 0.94 | 无同版本 | Bhāsāṭīkā-ဘာသာဋီကာ（0.27，0.94） |  | 2. WikiPali 有这本书，但没有这个版本 |  |
| tika_bi_03_sheet333 | pañcapakaraṇamūlaṭīkā | gūkrī | 网站标签 | 174:865 | 0.94 | 无同版本 | Bhāsāṭīkā-ဘာသာဋီကာ（0.55，0.94） |  | 2. WikiPali 有这本书，但没有这个版本 |  |
| tika_bi_03_sheet333 | pañcapakaraṇamūlaṭīkā | gūkrī | 网站标签 | 174:1059 | 0.98 | 无同版本 | Bhāsāṭīkā-ဘာသာဋီကာ（0.53，0.98） |  | 2. WikiPali 有这本书，但没有这个版本 |  |
| tika_bi_03_sheet536 | pañcapakaraṇamūlaṭīkā | krākhaṃ | 网站标签 | 174:4 | 0.98 | 无同版本 | Bhāsāṭīkā-ဘာသာဋီကာ（0.56，0.98） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | 原属第 2 批；同章节第 2 批已有较大的另一版本 tika_bi_03_sheet332、tika_bi_03_sheet333（4.4 MB，本版本 0.9 MB），移到最后一批 |
| tika_bi_03_sheet536 | pañcapakaraṇamūlaṭīkā | krākhaṃ | 网站标签 | 174:100 | 0.99 | 无同版本 | — |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | 原属第 2 批；同章节第 2 批已有较大的另一版本 tika_bi_03_sheet332、tika_bi_03_sheet333（4.4 MB，本版本 0.9 MB），移到最后一批 |
| tika_bi_03_sheet536 | pañcapakaraṇamūlaṭīkā | krākhaṃ | 网站标签 | 174:201 | 0.94 | 无同版本 | — |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | 原属第 2 批；同章节第 2 批已有较大的另一版本 tika_bi_03_sheet332、tika_bi_03_sheet333（4.4 MB，本版本 0.9 MB），移到最后一批 |
| tika_bi_03_sheet536 | pañcapakaraṇamūlaṭīkā | krākhaṃ | 网站标签 | 174:865 | 0.94 | 无同版本 | Bhāsāṭīkā-ဘာသာဋီကာ（0.20，0.94） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | 原属第 2 批；同章节第 2 批已有较大的另一版本 tika_bi_03_sheet332、tika_bi_03_sheet333（4.4 MB，本版本 0.9 MB），移到最后一批 |
| tika_bi_03_sheet536 | pañcapakaraṇamūlaṭīkā | krākhaṃ | 网站标签 | 174:1059 | 0.98 | 无同版本 | — |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | 原属第 2 批；同章节第 2 批已有较大的另一版本 tika_bi_03_sheet332、tika_bi_03_sheet333（4.4 MB，本版本 0.9 MB），移到最后一批 |
| annya_vi_01_01_bhasatika | dvemātikā | bhāsāṭīkā | 网站标签 | 207:3 | 无 | 无同版本 | — |  | 1. WikiPali 没有这本书 |  |
| annya_vi_01_01_bhasatika | dvemātikā | bhāsāṭīkā | 网站标签 | 207:524 | 无 | 无同版本 | — |  | 1. WikiPali 没有这本书 |  |
| annya_vi_01_02_sheet093 | kaṅkhāvitaraṇīaṭṭhakathā | bhāṭīmū | 网站标签 | 207:1215 | 0.94 | 0.94 | Bhāsāṭīkā-ဘာသာဋီကာ（0.40，0.94） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.94；同章节同版本的 annya_vi_01_02_sheet429 暂不上传（重复） |
| annya_vi_01_02_sheet094 | kaṅkhāvitaraṇīaṭṭhakathā | bhāṭīmū | 网站标签 | 207:1215 | 0.94 | 0.94 | Bhāsāṭīkā-ဘာသာဋီကာ（0.77，0.94） |  | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 annya_vi_01_02_sheet430（3.2 MB，本文件 3.2 MB；本文件⊂它 0.91，它⊂本文件 0.91） |
| annya_vi_01_02_sheet429 | kaṅkhāvitaraṇīaṭṭhakathā | bhāsāṭīkā | 网站标签 | 207:1215 | 0.94 | 0.94 | Bhāsāṭīkā-ဘာသာဋီကာ（0.42，0.94） |  | 暂不上传（原属第 4 批） | 同章节同版本重复：上传较大的 annya_vi_01_02_sheet093（2.9 MB，本文件 2.9 MB；本文件⊂它 0.89，它⊂本文件 0.90） |
| annya_vi_01_02_sheet430 | kaṅkhāvitaraṇīaṭṭhakathā | bhāsāṭīkā | 网站标签 | 207:1215 | 0.94 | 0.94 | Bhāsāṭīkā-ဘာသာဋီကာ（0.79，0.94） | 015（0.524 / 0.564） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Bhāsāṭīkā-ဘာသာဋီကာ 0.94；同章节同版本的 annya_vi_01_02_sheet094 暂不上传（重复） |
| annya_vi_01_03_sheet437 | kaṅkhāvitaraṇīpurāṇaṭīkā | arhaṅpaññādhika-kaṅkhāṭīho | 网站标签 | 212:2 | 0.95 | 0.95 | နိဿယ（0.93，0.95） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：နိဿယ 0.95 |
| annya_vi_01_04_sheet192 | kaṅkhāvitaraṇīabhinavaṭīkā | pakhukkūmū | 网站标签 | 212:671 | 0.99 | 0.99 | နိဿယ（0.36，0.99） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：နိဿယ 0.99 |
| annya_vi_01_04_sheet193 | kaṅkhāvitaraṇīabhinavaṭīkā | pakhukkūmū | 网站标签 | 212:671 | 0.99 | 0.99 | နိဿယ（0.79，0.99） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：နိဿယ 0.99 |
| annya_vi_02_sheet096 | vinayasaṅgahaaṭṭhakathā | malhiuṅcharātomū | 网站标签 | 208:3 | 0.92 | 无同版本 | malhiuငacharātoa（0.43，0.92） |  | 2. WikiPali 有这本书，但没有这个版本 |  |
| annya_vi_02_sheet095 | vinayasaṅgahaaṭṭhakathā | malhiuṅcharātomū | 网站标签 | 208:3 | 0.92 | 无同版本 | malhiuငacharātoa（0.59，0.92） | 016（0.366 / 0.590） | 2. WikiPali 有这本书，但没有这个版本 |  |
| annya_vi_05_01_bhasatika | khuddasikkhā | bhāsāṭīkā | 网站标签 | 203:3 | 0.52 | 0.52 | နိဿယ（0.66，0.52） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：နိဿယ 0.52 |
| annya_bi_01_sheet168 | visuddhimaggo (pa) | prañmū | 网站标签 | 64:2 | 0.96 | 0.96 | prañña charāto-ပြည် ဆရာတော်（0.72，0.96） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：prañña charāto-ပြည် ဆရာတော် 0.96 |
| annya_bi_01_sheet169 | visuddhimaggo (pa) | prañmū | 网站标签 | 64:2 | 0.96 | 0.96 | prañña charāto-ပြည် ဆရာတော်（0.46，0.96） | 156（0.532 / 0.632） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：prañña charāto-ပြည် ဆရာတော် 0.96 |
| annya_bi_02_sheet170 | visuddhimaggo (du) | prañmū | 网站标签 | 65:2 | 0.97 | 0.97 | prañña charāto-ပြည် ဆရာတော်（0.55，0.97） | 157（0.589 / 0.645） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：prañña charāto-ပြည် ဆရာတော် 0.97 |
| annya_bi_02_sheet171 | visuddhimaggo (du) | prañmū | 网站标签 | 65:2 | 0.97 | 0.97 | prañña charāto-ပြည် ဆရာတော်（0.35，0.97） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：prañña charāto-ပြည် ဆရာတော် 0.97 |
| annya_bi_02_sheet172 | visuddhimaggo (du) | prañmū | 网站标签 | 65:2 | 0.97 | 0.97 | prañña charāto-ပြည် ဆရာတော်（0.58，0.97） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：prañña charāto-ပြည် ဆရာတော် 0.97 |
| annya_bi_03 | visuddhimaggamahāṭīkā (pa) | mahācañ | 网站标签 | 66:2 | 0.99 | 0.99 | Mahasi Sayadaw（0.92，0.99） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Mahasi Sayadaw 0.99 |
| annya_bi_04 | visuddhimaggamahāṭīkā (du) | mahācañ | 网站标签 | 67:2 | 1.00 | 1.00 | Mahasi Sayadaw（0.96，1.00） | 144（0.275 / 0.013） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Mahasi Sayadaw 1.00 |
| annya_bi_05_sheet352 | abhidhammatthasaṅgaho | bākarā | 网站标签 | 178:2 | 无 | 无同版本 | — |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | 原属第 1 批；同章节第 1 批已有较大的另一版本 annya_bi_05_bhasatika（4.4 MB，本版本 1.6 MB），移到最后一批 |
| annya_bi_05_sheet353 | abhidhammatthasaṅgaho | akhrepru | 网站标签 | 178:2 | 无 | 无同版本 | — |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | 原属第 1 批；同章节第 1 批已有较大的另一版本 annya_bi_05_bhasatika（4.4 MB，本版本 2.4 MB），移到最后一批 |
| annya_bi_05_bhasatika | abhidhammatthasaṅgaho | bhāsāṭīkā | 网站标签 | 178:2 | 无 | 无同版本 | — |  | 1. WikiPali 没有这本书 |  |
| annya_bi_06_sheet539 | abhidhammatthavibhāvinīṭīkā | medinī | 网站标签 | 178:875 | 0.96 | 无同版本 | နိဿယ（0.41，0.96） |  | 2. WikiPali 有这本书，但没有这个版本 |  |
| annya_bi_06_sheet538 | abhidhammatthavibhāvinīṭīkā | medinī | 网站标签 | 178:875 | 0.96 | 无同版本 | နိဿယ（0.44，0.96） |  | 2. WikiPali 有这本书，但没有这个版本 |  |
| annya_sadda_01_sheet355 | kaccāyanabyākaraṇaṃ | bhāsāṭīkāmū | 网站标签 | 14:2 | 0.99 | 无同版本 | Janakābhivaṃsa-ဇနကာဘိဝံသ（0.49，0.99） |  | 2. WikiPali 有这本书，但没有这个版本 |  |
| annya_sadda_01_sheet356 | kaccāyanabyākaraṇaṃ | bhāsāṭīkāmū | 网站标签 | 14:2 | 0.99 | 无同版本 | Janakābhivaṃsa-ဇနကာဘိဝံသ（0.52，0.99） |  | 2. WikiPali 有这本书，但没有这个版本 |  |
| annya_sadda_01_sheet540 | kaccāyanabyākaraṇaṃ | akhrepru | 网站标签 | 14:2 | 0.99 | 0.99 | Janakābhivaṃsa-ဇနကာဘိဝံသ（0.72，0.99） |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | WikiPali 同版本 channel：Janakābhivaṃsa-ဇနကာဘိဝံသ 0.99 |
| annya_sadda_02_sheet506 | padarūpasiddhi | cañrhaṅ | 网站标签 | 17:2 | 无 | 无同版本 | — |  | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | 原属第 1 批；同章节第 1 批已有较大的另一版本 annya_sadda_02_sheet362、annya_sadda_02_sheet363（9.4 MB，本版本 5.5 MB），移到最后一批 |
| annya_sadda_02_sheet362 | padarūpasiddhi | bhāsāṭīkāmū | 网站标签 | 17:2 | 无 | 无同版本 | — |  | 1. WikiPali 没有这本书 |  |
| annya_sadda_02_sheet363 | padarūpasiddhi | bhāsāṭīkāmū | 网站标签 | 17:2 | 无 | 无同版本 | — |  | 1. WikiPali 没有这本书 |  |
| annya_sadda_03_sheet507 | moggallānasuttapāṭho | abhayārāmamū | 网站标签 | 13:2 | 无 | 无同版本 | — |  | 1. WikiPali 没有这本书 |  |
| annya_sadda_07_sheet404 | saddanītippakaraṇaṃ (padamālā) | ūbudh | 网站标签 | 15:2 | 无 | 无同版本 | — |  | 1. WikiPali 没有这本书 |  |
| annya_sadda_07_sheet405 | saddanītippakaraṇaṃ (padamālā) | ūbudh | 网站标签 | 15:2 | 无 | 无同版本 | — |  | 1. WikiPali 没有这本书 |  |
| annya_sadda_08_sheet406 | saddanītippakaraṇaṃ (dhātumālā) | ūbudh | 网站标签 | 16:2 | 无 | 无同版本 | — |  | 1. WikiPali 没有这本书 |  |
| annya_sadda_08_sheet407 | saddanītippakaraṇaṃ (dhātumālā) | ūbudh | 网站标签 | 16:2 | 无 | 无同版本 | — |  | 1. WikiPali 没有这本书 |  |
| annya_sadda_09_sheet408 | saddanītippakaraṇaṃ (suttamālā) | ūbudh | 网站标签 | — |  |  |  |  | 暂不能上传（WikiPali 无对应章节） |  |
| annya_sadda_09_sheet409 | saddanītippakaraṇaṃ (suttamālā) | ūbudh | 网站标签 | — |  |  |  |  | 暂不能上传（WikiPali 无对应章节） |  |
| annya_sadda_14_sheet418 | subodhālaṅkāro | bhāsāṭīkā-alaṅkā | 网站标签 | 10:2 | 无 | 无同版本 | — |  | 1. WikiPali 没有这本书 |  |
| annya_sadda_16_sheet424 | kaccāyanasāra | bhāsāṭīkā-kaccāyanasāra | 网站标签 | — |  |  |  |  | 暂不能上传（WikiPali 无对应章节） |  |
| annya_sadda_17_sheet421 | saddatthabhedacintā | bhāsāṭīkā-bhedacintā | 网站标签 | — |  |  |  |  | 暂不能上传（WikiPali 无对应章节） |  |
