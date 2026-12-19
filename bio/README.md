# bio：手工录入的缅文 nissaya

本文件由 `analysis/upload_plan.py` 生成，版本结论或比对结果变了要重跑（见 `reports/上传计划.md`）。

## 目录

| 路径 | 内容 |
|-|-|
| `NsyData/*.txt` | 原始录入文本，Zawgyi 编码，只读 |
| `NsyUni/*.txt` | 转成 Unicode 的版本（旧转换器，留有转码残留） |
| `NsyMd/*.md` | WikiPali nissaya 格式（`analysis/bio_to_nissaya.py`；参照 NsyData 修正了转码残留） |
| `edition_table.tsv` | 文件版本表（`analysis/file_edition_tables.py`） |

## 上传原则

palimyanmarpitaka 全部上传；bio 中与 palimyanmarpitaka 或 WikiPali 现有文本几乎相同的不上传，其余按以下顺序上传。报告 5.6 判定质量优于 palimyanmarpitaka 的 bio（`reports/bio_vs_pmp_choice.tsv` 建议取 bio）一律上传。

1. WikiPali 没有这本书
2. WikiPali 有这本书，但没有这个版本
3. WikiPali 有这个版本，但完成度低（< 50%）
4. 其余（WikiPali 已有同版本，完成度 ≥ 50%）

- 与 pmp 几乎相同：bio 被同一 WikiPali 章节的全部 palimyanmarpitaka 文件合起来包含 ≥ 0.9（8 字片段抽样，`reports/bio_vs_pmp_union.tsv`）。
- 与 WikiPali 几乎相同：某个完成度 ≥ 50% 的 channel 样本被该 bio 文件包含 ≥ 0.9。
- 同版本：channel 推断版本与 bio 同名，或 channel 样本与同版本文件包含度 ≥ 0.7。WikiPali 完成度为一级章节缅文 nissaya channel 的完成度。
- 一个文件对应几个 WikiPali 章节就有几行。

## 统计

| 上传优先级 | 行数 |
|-|-|
| 1. WikiPali 没有这本书 | 10 |
| 2. WikiPali 有这本书，但没有这个版本 | 18 |
| 3. WikiPali 有这个版本，但完成度低（< 50%） | 3 |
| 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） | 32 |
| 不上传 | 86 |

## 文件

| 文件 | 书名 | 版本 | 版本依据 | WikiPali 章节 | WikiPali 最高完成度 | WikiPali 同版本完成度 | 与 WikiPali 最接近的 channel（包含度，完成度） | 与 pmp 同章节全部文件（包含度） | 最相近的 pmp 文件（bio⊂pmp / pmp⊂bio） | 上传优先级 |
|-|-|-|-|-|-|-|-|-|-|-|
| 001 | pārājikapāḷi | bhurākrīmū? | 文本比对推测（相近，未确认） | 213:3 | 0.51 | 0.51 | bhurākrī（0.99，0.51） | 0.95 | mula_vi_01（0.945 / 0.979） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.95） |
| 002 | pācittiyapāḷi | bhurākrīmū | 截图确认 | 214:3 | 0.34 | 无同版本 | Bhāsāṭīkā-ဘာသာဋီကာ（0.36，0.34） | 0.96 | mula_vi_02（0.960 / 0.973） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.96） |
| 002 | pācittiyapāḷi | bhurākrīmū | 截图确认 | 214:2162 | 无 | 无同版本 | — | 0.96 | mula_vi_02（0.960 / 0.973） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.96） |
| 003 | mahāvaggapāḷi | veyaṃbhuṃsāmū | 截图确认 | 215:3 | 0.18 | 无同版本 | နိဿယ-2（0.53，0.16） | 0.96 | mula_vi_03（0.957 / 0.977） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.96） |
| 004 | cūḷavaggapāḷi | caṃkyoṅmū | 截图确认 | 216:3 | 0.30 | 无同版本 | Bhāsāṭīkā-ဘာသာဋီကာ（0.34，0.30） | 0.97 | mula_vi_04（0.961 / 0.979） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.97） |
| 005 | parivārapāḷi | 未知 | 未知 | 217:3 | 0.21 | 无同版本 | Bhāsāṭīkā-ဘာသာဋီကာ（0.36，0.21） | 0.96 | mula_vi_05（0.959 / 0.978） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.96） |
| 006 | pārājikakaṇḍaaṭṭhakathā (pa) | bhāṭī | 截图确认 | 138:3 | 0.95 | 0.95 | Bhāsāṭīkā-ဘာသာဋီကာ（0.59，0.95） | 0.98 | attha_vi_01_01（0.971 / 0.974） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.98） |
| 007 | 3- tatiyapārājika（文件首行） | bhāṭīmū | 文本比对推测 | 138:3 | 0.95 | 0.95 | Bhāsāṭīkā-ဘာသာဋီကာ（0.55，0.95） | 0.98 | old/vinaya-atthakatha/ပါရာဇိကအဋ္ဌကထာနိဿယ(2).md（0.972 / 0.968） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.98） |
| 008 | 5- pācittiyakaṇḍa（文件首行） | bhāṭīmū | 文本比对推测 | 139:3 | 0.94 | 0.94 | Bhāsāṭīkā-ဘာသာဋီကာ（0.77，0.94） | 0.98 | old/vinaya-atthakatha/ပါစိတျာဒိအဋ္ဌကထာ နိဿယ.md（0.982 / 0.982） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.98） |
| 008 | 5- pācittiyakaṇḍa（文件首行） | bhāṭīmū | 文本比对推测 | 139:925 | 0.80 | 0.80 | Bhāsāṭīkā-ဘာသာဋီကာ（0.78，0.80） | 0.98 | old/vinaya-atthakatha/ပါစိတျာဒိအဋ္ဌကထာ နိဿယ.md（0.982 / 0.982） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.98） |
| 009 | mahāvaggaaṭṭhakathā | bhāṭīmū | 文本比对推测 | 140:3 | 0.94 | 0.94 | Bhāsāṭīkā-ဘာသာဋီကာ（0.83，0.94） | 0.98 | attha_vi_03（0.973 / 0.980） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.98） |
| 010 | cūḷavāaṭṭhakathā（文件题记） | bhāṭī | 文本比对推测 | 141:3 | 0.98 | 0.98 | Bhāsāṭīkā-ဘာသာဋီကာ（0.80，0.98） | 0.98 | old/vinaya-atthakatha/စူဠဝဂ္ဂါဒိအဋ္ဌကထာနိဿယ.md（0.973 / 0.974） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.98） |
| 011 | parivāraaṭṭhakathānissaya（文件题记） | bhāṭī | 文本比对推测 | 142:3 | 0.97 | 0.97 | Bhāsāṭīkā-ဘာသာဋီကာ（0.80，0.97） | 0.99 | old/vinaya-atthakatha/ပရိဝါရအဋ္ဌကထာနိဿယ.md（0.984 / 0.982） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.99） |
| 012 | sāratthadīpanīṭīkānissaya (pathamatvai)（文件题记） | 未知 | 未知 | 204:3 | 0.63 | 0.63 | နိဿယ（0.73，0.63） | 0.66 | tika_vi_01（0.389 / 0.430） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） |
| 013 | sāratthadīpanīṭīkānissaya (dutiyatvai)（文件题记） | 未知 | 未知 | 205:3 | 0.37 | 无同版本 | နိဿယ（0.69，0.37） | 0.58 | tika_vi_05（0.271 / 0.312） | 2. WikiPali 有这本书，但没有这个版本 |
| 014 | namo tassa bhagavato arahato sammāsambuddhassa,（文件首行） | 未知 | 未知 | 206:3 | 0.02 | 0.02 | နိဿယ（0.92，0.02） | 0.26 | tika_vi_02_sheet531（0.266 / 0.401） | 3. WikiPali 有这个版本，但完成度低（< 50%） |
| 015 | kaṅkhāvitaraṇīaṭṭhakathā（最相近 annya_vi_01_02_sheet430，包含度 0.52） | bhāṭīmū | 文本比对推测 | 207:1215 | 0.94 | 0.94 | Bhāsāṭīkā-ဘာသာဋီကာ（0.81，0.94） | 0.84 | annya_vi_01_02_sheet430（0.524 / 0.564） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） |
| 016 | vinayasaṅgahaaṭṭhakathānissayasac（文件题记） | malhiuṅcharātomū? | 文本比对推测（相近，未确认） | 208:3 | 0.92 | 0.92 | malhiuငacharātoa（0.89，0.92） | 0.60 | annya_vi_02_sheet095（0.366 / 0.590） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） |
| 017 | vajirabuddhiṭīkānissaya（文件题记） | chaṅtaimū | 文本比对推测 | 209:3 | 0.98 | 0.98 | arhaငaindāsabha（0.88，0.98） | 0.76 | old/vinaya/tika/vajirabuddhiṭīkānissaya.md（0.627 / 0.885） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） |
| 017 | vajirabuddhiṭīkānissaya（文件题记） | chaṅtaimū | 文本比对推测 | 209:166 | 0.98 | 0.98 | arhaငaindāsabha（0.95，0.98） | 0.76 | old/vinaya/tika/vajirabuddhiṭīkānissaya.md（0.627 / 0.885） | 不上传：与 WikiPali channel arhaငaindāsabha 几乎相同（包含度 0.95） |
| 017 | vajirabuddhiṭīkānissaya（文件题记） | chaṅtaimū | 文本比对推测 | 209:992 | 0.99 | 0.99 | arhaငaindāsabha（0.94，0.99） | 0.76 | old/vinaya/tika/vajirabuddhiṭīkānissaya.md（0.627 / 0.885） | 不上传：与 WikiPali channel arhaငaindāsabha 几乎相同（包含度 0.94） |
| 017 | vajirabuddhiṭīkānissaya（文件题记） | chaṅtaimū | 文本比对推测 | 209:1708 | 0.98 | 0.98 | arhaငaindāsabha（0.95，0.98） | 0.76 | old/vinaya/tika/vajirabuddhiṭīkānissaya.md（0.627 / 0.885） | 不上传：与 WikiPali channel arhaငaindāsabha 几乎相同（包含度 0.95） |
| 017 | vajirabuddhiṭīkānissaya（文件题记） | chaṅtaimū | 文本比对推测 | 209:2217 | 0.98 | 0.98 | arhaငaindāsabha（0.93，0.98） | 0.76 | old/vinaya/tika/vajirabuddhiṭīkānissaya.md（0.627 / 0.885） | 不上传：与 WikiPali channel arhaငaindāsabha 几乎相同（包含度 0.93） |
| 017 | vajirabuddhiṭīkānissaya（文件题记） | chaṅtaimū | 文本比对推测 | 209:2428 | 0.99 | 0.99 | arhaငaindāsabha（0.94，0.99） | 0.76 | old/vinaya/tika/vajirabuddhiṭīkānissaya.md（0.627 / 0.885） | 不上传：与 WikiPali channel arhaငaindāsabha 几乎相同（包含度 0.94） |
| 018 | vimativinodanīṭīkā (pa) | arhaṅindāsabhamū | 文本比对推测 | 210:3 | 1.00 | 1.00 | arhaငaindāsabha（0.57，1.00） | 0.94 | tika_vi_05（0.919 / 0.900） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.94） |
| 019 | vimativinodanīṭīkā (du) | arhaṅindāsabha | 截图确认 | 210:1658 | 0.99 | 0.99 | arhaငaindāsabha（0.88，0.99） | 0.96 | tika_vi_06（0.938 / 0.931） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） |
| 019 | vimativinodanīṭīkā (du) | arhaṅindāsabha | 截图确认 | 210:1779 | 0.99 | 0.99 | arhaငaindāsabha（0.88，0.99） | 0.96 | tika_vi_06（0.938 / 0.931） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） |
| 019 | vimativinodanīṭīkā (du) | arhaṅindāsabha | 截图确认 | 210:2431 | 1.00 | 1.00 | arhaငaindāsabha（0.90，1.00） | 0.96 | tika_vi_06（0.938 / 0.931） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） |
| 019 | vimativinodanīṭīkā (du) | arhaṅindāsabha | 截图确认 | 210:2792 | 0.99 | 0.99 | arhaငaindāsabha（0.86，0.99） | 0.96 | tika_vi_06（0.938 / 0.931） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） |
| 028 | sīlakkhandhavaggapāḷi | neraṅmū | 文本比对推测 | 93:3 | 0.58 | 无同版本 | Bhāsāṭīkā-ဘာသာဋီကာ（0.40，0.58） | 0.93 | mula_di_01（0.921 / 0.958） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.93） |
| 029 | mahāvaggapāḷi(sut) | neraṅmū | 截图确认 | 94:3 | 0.28 | 无同版本 | Bhāsāṭīkā-ဘာသာဋီကာ（0.36，0.28） | 0.94 | mula_di_02（0.927 / 0.953） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.94） |
| 030 | pāthikavaggapāḷi | 未知 | 未知 | 95:3 | 0.26 | 无同版本 | Bhāsāṭīkā-ဘာသာဋီကာ（0.40，0.26） | 0.93 | mula_di_03（0.923 / 0.953） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.93） |
| 031 | sīlakkhandhavaggaṭṭhakathā | bhāṭīmū | 文本比对推测 | 103:3 | 0.97 | 0.97 | Bhāsāṭīkā-ဘာသာဋီကာ（0.79，0.97） | 0.98 | attha_di_01（0.951 / 0.942） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.98） |
| 032 | mahāvaggaṭṭhakathā（最相近 attha_di_02，包含度 0.68） | bhāṭīmū | 文本比对推测 | 104:3 | 0.98 | 0.98 | Bhāsāṭīkā-ဘာသာဋီကာ（0.77，0.98） | 0.93 | attha_di_02（0.676 / 0.971） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.93） |
| 033 | pāthikavaggaṭṭhakathā | bhāṭī? | 文本比对推测（相近，未确认） | 105:3 | 0.39 | 无同版本 | Bhāsāṭīkā-ဘာသာဋီကာ（0.47，0.39） | 0.97 | attha_di_03（0.968 / 0.960） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.97） |
| 037 | sīlakkhandhavaggaabhinavaṭīkā (pa) | ñoṅram | 截图确认 | 188:3 | 0.99 | 0.99 | နိဿယ（0.91，0.99） | 0.97 | tika_di_01_02（0.953 / 0.925） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.97） |
| 038 | sīlakkhandhavaggaabhinavaṭīkā (du) | ñoṅram | 截图确认 | 189:3 | 0.97 | 0.97 | နိဿယ（0.86，0.97） | 0.97 | tika_di_01_03（0.949 / 0.931） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.97） |
| 039 | mūlapaṇṇāsapāḷi | 未知 | 未知 | 164:3 | 0.61 | 无同版本 | Sujanābhivaṃsa-သုဇနာဘိဝံသ（0.58，0.61） | 0.90 | mula_ma_01（0.898 / 0.936） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.90） |
| 040 | majjhimapaṇṇāsapāḷi | sāsanāremū | 文本比对推测 | 165:3 | 0.11 | 0.11 | နိဿယ（0.58，0.11） | 0.91 | mula_ma_02（0.903 / 0.936） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.91） |
| 041 | uparipaṇṇāsapāḷi | 未知 | 未知 | 166:3 | 0.58 | 无同版本 | sāsanāre-သာသနာရေး（0.45，0.58） | 0.90 | mula_ma_03（0.892 / 0.932） | 2. WikiPali 有这本书，但没有这个版本 |
| 042 | mūlapaṇṇāsaaṭṭhakathā (pa) | miuthimū | 文本比对推测 | 130:3 | 0.99 | 0.99 | miuthi-မိုးထိ（0.59，0.99） | 0.85 | attha_ma_01_01（0.830 / 0.854） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） |
| 043 | mūlapaṇṇāsaaṭṭhakathā (du) | miuthimū | 文本比对推测 | 130:3 | 0.99 | 0.99 | miuthi-မိုးထိ（0.45，0.99） | 0.86 | attha_ma_01_02（0.837 / 0.843） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） |
| 044 | majjhimapaṇṇāsaaṭṭhakathā（最相近 attha_ma_02，包含度 0.49） | miuthimū | 文本比对推测 | 131:3 | 0.99 | 0.99 | miuthi-မိုးထိ（0.58，0.99） | 0.88 | attha_ma_02（0.861 / 0.494） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） |
| 045 | uparipaṇṇāsaaṭṭhakathā | miuthimū | 文本比对推测 | 132:3 | 0.98 | 0.98 | နိဿယ（0.89，0.98） | 0.92 | attha_ma_03（0.905 / 0.905） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.92） |
| 049 | sagāthāvaggasaṃyuttapāḷi | sāsanāremū? | 文本比对推测（相近，未确认） | 167:3 | 0.51 | 无同版本 | နိဿယ（0.58，0.51） | 0.97 | mula_sa_01（0.972 / 0.971） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.97） |
| 050 | nidānavaggasaṃyuttapāḷi | 未知 | 未知 | 168:3 | 0.64 | 无同版本 | sāsanāre-သာသနာရေး（0.43，0.64） | 0.95 | mula_sa_02（0.941 / 0.963） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.95） |
| 051 | khandhavaggasaṃyuttapāḷi | 未知 | 未知 | 169:3 | 0.36 | 无同版本 | sāsanāre-သာသနာရေး（0.45，0.36） | 0.90 | mula_sa_03（0.893 / 0.922） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.90） |
| 052 | saḷāyatanavaggasaṃyuttapāḷi | sāsanāremū? | 文本比对推测（相近，未确认） | 170:3 | 0.55 | 无同版本 | sāsanāre-သာသနာရေး（0.55，0.55） | 0.94 | mula_sa_04（0.935 / 0.954） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.94） |
| 053 | mahāvaggasaṃyuttapāḷi | sāsanāremū? | 文本比对推测（相近，未确认） | 171:3 | 0.63 | 无同版本 | sāsanāre-သာသနာရေး（0.47，0.63） | 0.93 | mula_sa_05（0.920 / 0.950） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.93） |
| 054 | sagāthāvaggaaṭṭhakathā（最相近 attha_sa_01，包含度 0.53） | miuthimū | 文本比对推测 | 133:3 | 0.99 | 0.99 | miuthi-မိုးထိ（0.86，0.99） | 0.78 | attha_sa_01（0.529 / 0.919） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） |
| 055 | nidānavaggaaṭṭhakathā | miuthimū | 文本比对推测 | 134:3 | 0.99 | 0.99 | miuthi-မိုးထိ（0.90，0.99） | 0.95 | attha_sa_02（0.938 / 0.940） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.95） |
| 056 | khandhavaggaaṭṭhakathā | miuthi | 文本比对推测 | 135:3 | 0.97 | 0.97 | miuthi-မိုးထိ（0.87，0.97） | 0.92 | attha_sa_03（0.915 / 0.913） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.92） |
| 057 | saḷāyatanavaggaaṭṭhakathā | miuthi | 文本比对推测 | 136:3 | 0.98 | 0.98 | miuthi-မိုးထိ（0.84，0.98） | 0.91 | attha_sa_04（0.897 / 0.900） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.91） |
| 058 | mahāvaggaaṭṭhakathā | miuthi | 文本比对推测 | 137:3 | 0.96 | 0.96 | miuthi-မိုးထိ（0.81，0.96） | 0.91 | attha_sa_05（0.901 / 0.903） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.91） |
| 064 | ekakanipātapāḷi | 未知 | 未知 | 84:3 | 0.58 | 无同版本 | sāsanāre-သာသနာရေး（0.27，0.58） | 0.89 | mula_an_01（0.882 / 0.883） | 2. WikiPali 有这本书，但没有这个版本 |
| 065 | dukanipātapāḷi | bākarāmū | 文本比对推测 | 85:3 | 0.60 | 无同版本 | sāsanāre-သာသနာရေး（0.39，0.60） | 0.93 | mula_an_02（0.926 / 0.934） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.93） |
| 066 | tikanipātapāḷi | bākarāmū? | 文本比对推测（相近，未确认） | 86:3 | 0.64 | 无同版本 | sāsanāre-သာသနာရေး（0.42，0.64） | 0.92 | mula_an_03（0.905 / 0.922） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.92） |
| 067 | catukkanipātapāḷi | bākarāmū | 文本比对推测 | 87:3 | 0.53 | 无同版本 | sāsanāre-သာသနာရေး（0.40，0.53） | 0.90 | mula_an_04（0.893 / 0.913） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.90） |
| 068 | pañcakanipātapāḷi | bākarāmū? | 文本比对推测（相近，未确认） | 88:3 | 0.64 | 无同版本 | sāsanāre-သာသနာရေး（0.42，0.64） | 0.90 | mula_an_05（0.889 / 0.918） | 2. WikiPali 有这本书，但没有这个版本 |
| 069 | chakkanipātapāḷi | bākarāmū | 文本比对推测 | 89:3 | 0.64 | 无同版本 | sāsanāre-သာသနာရေး（0.36，0.64） | 0.91 | mula_an_06（0.900 / 0.923） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.91） |
| 070 | sattakanipātapāḷi | bākarāmū | 文本比对推测 | 90:3 | 0.72 | 无同版本 | sāsanāre-သာသနာရေး（0.40，0.72） | 0.93 | mula_an_07（0.926 / 0.947） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.93） |
| 071 | aṭṭhakanipātapāḷi | bākarāmū | 文本比对推测 | 91:3 | 0.63 | 无同版本 | sāsanāre-သာသနာရေး（0.40，0.63） | 0.92 | mula_an_08（0.904 / 0.942） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.92） |
| 072 | navakanipātapāḷi | bākarāmū? | 文本比对推测（相近，未确认） | 92:3 | 0.69 | 无同版本 | sāsanāre-သာသနာရေး（0.40，0.69） | 0.92 | mula_an_09（0.908 / 0.938） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.92） |
| 073 | dasakanipātapāḷi | bākarāmū | 文本比对推测 | 82:3 | 0.57 | 无同版本 | sāsanāre-သာသနာရေး（0.43，0.57） | 0.92 | mula_an_10（0.912 / 0.945） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.92） |
| 074 | ekādasakanipātapāḷi | bākarāmū | 文本比对推测 | 83:3 | 0.49 | 无同版本 | sāsanāre-သာသနာရေး（0.42，0.49） | 0.92 | mula_an_11（0.915 / 0.921） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.92） |
| 075 | ekakanipātaaṭṭhakathā | miuthi | 截图确认 | 99:3 | 0.84 | 0.84 | miuthi-မိုးထိ（0.74，0.84） | 0.92 | attha_an_01（0.908 / 0.930） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.92） |
| 076 | dukādinipātaaṭṭhakathā | miuthi | 截图确认 | 100:3 | 0.99 | 0.99 | miuthi-မိုးထိ（0.94，0.99） | 0.92 | attha_an_02（0.909 / 0.895） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.92） |
| 076 | dukādinipātaaṭṭhakathā | miuthi | 截图确认 | 100:325 | 0.98 | 0.98 | miuthi-မိုးထိ（0.88，0.98） | 0.92 | attha_an_02（0.909 / 0.895） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.92） |
| 076 | dukādinipātaaṭṭhakathā | miuthi | 截图确认 | 100:997 | 0.97 | 0.97 | miuthi-မိုးထိ（0.76，0.97） | 0.92 | attha_an_02（0.909 / 0.895） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.92） |
| 077 | pañcakādinipātaaṭṭhakathā | miuthimū | 文本比对推测 | 101:3 | 0.96 | 0.96 | miuthi-မိုးထိ（0.90，0.96） | 0.90 | attha_an_03（0.885 / 0.888） | 不上传：与 WikiPali channel miuthi-မိုးထိ 几乎相同（包含度 0.90） |
| 077 | pañcakādinipātaaṭṭhakathā | miuthimū | 文本比对推测 | 101:503 | 0.97 | 0.97 | miuthi-မိုးထိ（0.90，0.97） | 0.90 | attha_an_03（0.885 / 0.888） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） |
| 077 | pañcakādinipātaaṭṭhakathā | miuthimū | 文本比对推测 | 101:792 | 0.98 | 0.98 | miuthi-မိုးထိ（0.89，0.98） | 0.90 | attha_an_03（0.885 / 0.888） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） |
| 078 | aṭṭhakādinipātaaṭṭhakathā | miuthimū | 文本比对推测 | 102:3 | 0.96 | 0.96 | miuthi-မိုးထိ（0.92，0.96） | 0.94 | attha_an_04（0.927 / 0.919） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.94） |
| 078 | aṭṭhakādinipātaaṭṭhakathā | miuthimū | 文本比对推测 | 102:275 | 0.95 | 0.95 | miuthi-မိုးထိ（0.94，0.95） | 0.94 | attha_an_04（0.927 / 0.919） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.94） |
| 078 | aṭṭhakādinipātaaṭṭhakathā | miuthimū | 文本比对推测 | 102:409 | 0.91 | 0.91 | miuthi-မိုးထိ（0.93，0.91） | 0.94 | attha_an_04（0.927 / 0.919） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.94） |
| 078 | aṭṭhakādinipātaaṭṭhakathā | miuthimū | 文本比对推测 | 102:706 | 0.96 | 0.96 | miuthi-မိုးထိ（0.91，0.96） | 0.94 | attha_an_04（0.927 / 0.919） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.94） |
| 083 | khuddakapāṭhapāḷi | miuthimū | 文本比对推测 | 154:3 | 0.65 | 0.65 | နိဿယ（0.94，0.65） | 0.96 | mula_ku_01（0.954 / 0.919） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.96） |
| 084 | dhammapadapāḷi | saṅgajāmū | 文本比对推测 | 156:3 | 无 | 无同版本 | — | 0.90 | mula_ku_02（0.884 / 0.888） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.90） |
| 085 | udānapāḷi | miuthimū | 截图确认 | 157:3 | 0.85 | 无同版本 | miuthi-မိုးထိ（0.40，0.85） | 0.92 | mula_ku_03（0.910 / 0.930） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.92） |
| 086 | itivuttakapāḷi（最相近 mula_ku_04_sheet039，包含度 0.64） | miuthimū | 文本比对推测 | 158:3 | 0.69 | 无同版本 | နိဿယ（0.28，0.69） | 0.76 | mula_ku_04_sheet039（0.644 / 0.661） | 2. WikiPali 有这本书，但没有这个版本 |
| 087 | suttanipātapāḷi | miuthimū | 文本比对推测 | 159:3 | 0.58 | 0.58 | နိဿယ（0.96，0.58） | 0.94 | mula_ku_05（0.929 / 0.929） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.94） |
| 088 | vimānavatthupāḷi | miuthimū | 文本比对推测 | 160:3 | 0.96 | 0.96 | နိဿယ（0.84，0.96） | 0.92 | mula_ku_06（0.911 / 0.909） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.92） |
| 089 | petavatthupāḷi | miuthimū | 文本比对推测 | 161:3 | 0.87 | 0.87 | နိဿယ（0.84，0.87） | 0.93 | mula_ku_07（0.921 / 0.917） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.93） |
| 090 | theragāthāpāḷi | miuthimū | 文本比对推测 | 162:3 | 0.92 | 0.92 | နိဿယ（0.83，0.92） | 0.93 | mula_ku_08（0.915 / 0.908） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.93） |
| 091 | therīgāthāpāḷi | miuthimū | 截图确认 | 163:3 | 0.50 | 0.50 | နိဿယ（0.92，0.50） | 0.94 | mula_ku_09（0.926 / 0.922） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.94） |
| 092 | apadānapāḷi (pa) | miuthimū | 文本比对推测 | 143:3 | 0.66 | 0.66 | နိဿယ（0.88，0.66） | 0.90 | mula_ku_10（0.886 / 0.902） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） |
| 093 | apadānapāḷi (du) | miuthimū | 文本比对推测 | 144:3 | 0.51 | 0.51 | နိဿယ（0.94，0.51） | 0.91 | mula_ku_11（0.894 / 0.902） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.91） |
| 093 | apadānapāḷi (du) | miuthimū | 文本比对推测 | 144:6534 | 0.97 | 0.97 | နိဿယ（0.90，0.97） | 0.91 | mula_ku_11（0.894 / 0.902） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.91） |
| 094 | buddhavaṃsapāḷi | miuthimū | 文本比对推测 | 145:3 | 0.99 | 0.99 | နိဿယ（0.90，0.99） | 0.93 | mula_ku_12（0.921 / 0.931） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.93） |
| 095 | cariyāpiṭakapāḷi | miuthimū | 文本比对推测 | 146:3 | 0.52 | 0.52 | နိဿယ（0.89，0.52） | 0.92 | mula_ku_13（0.901 / 0.895） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.92） |
| 096 | jātakapāḷi (pa) | miuthimū | 截图确认 | 148:3 | 0.13 | 无同版本 | နိဿယ-1（0.26，0.13） | 0.89 | mula_ku_14（0.874 / 0.883） | 2. WikiPali 有这本书，但没有这个版本 |
| 097 | jātakapāḷi (du) | miuthimū | 文本比对推测 | 147:3 | 无 | 无同版本 | — | 0.87 | mula_ku_15（0.865 / 0.882） | 1. WikiPali 没有这本书 |
| 098 | mahāniddesapāḷi | miuthimū | 文本比对推测 | 149:3 | 0.45 | 0.45 | miuthi-မိုးထိ（0.89，0.06） | 0.89 | mula_ku_16（0.875 / 0.911） | 3. WikiPali 有这个版本，但完成度低（< 50%） |
| 099 | cūḷaniddesapāḷi | miuthimū | 文本比对推测 | 150:3 | 0.91 | 0.91 | နိဿယ（0.93，0.91） | 0.88 | mula_ku_17（0.868 / 0.901） | 不上传：与 WikiPali channel နိဿယ 几乎相同（包含度 0.93） |
| 100 | paṭisambhidāmaggapāḷi | sāsanāremū? | 文本比对推测（相近，未确认） | 151:3 | 0.64 | 无同版本 | နိဿယ（0.67，0.64） | 0.87 | mula_ku_18（0.862 / 0.892） | 2. WikiPali 有这本书，但没有这个版本 |
| 101 | milindapañhapāḷi | 未知 | 未知 | 152:3 | 0.87 | 无同版本 | နိဿယ（0.48，0.87） | 0.84 | mula_ku_19（0.815 / 0.845） | 2. WikiPali 有这本书，但没有这个版本 |
| 102 | nettippakaraṇapāḷi | miuthimū | 文本比对推测 | 153:3 | 0.98 | 0.98 | နိဿယ（0.93，0.98） | 0.82 | mula_ku_20（0.809 / 0.879） | 不上传：与 WikiPali channel နိဿယ 几乎相同（包含度 0.93） |
| 103 | peṭakopadesapāḷi | miuthimū | 文本比对推测 | 155:3 | 0.99 | 0.99 | နိဿယ（0.92，0.99） | 0.92 | mula_ku_21（0.904 / 0.922） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.92） |
| 104 | khuddakapāṭhaaṭṭhakathā | miuthi | 文本比对推测 | 116:3 | 0.98 | 0.98 | miuthi-မိုးထိ（0.96，0.98） | 0.94 | attha_ku_01（0.931 / 0.919） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.94） |
| 105 | dhammapadaaṭṭhakathā (pa)（最相近 attha_ku_02_01_sheet134，包含度 0.52） | prāsādmū | 文本比对推测 | 122:3 | 0.61 | 0.61 | Sujanābhivaṃsa-သုဇနာဘိဝံသ（0.44，0.58） | 0.84 | attha_ku_02_01_sheet134（0.522 / 0.818） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） |
| 106 | dhammapadaaṭṭhakathā (du)（最相近 attha_ku_02_02_sheet135，包含度 0.45） | prāsādmū | 文本比对推测 | 122:3 | 0.61 | 0.61 | သာရဒဿီ-sāradassī（0.72，0.61） | 0.78 | attha_ku_02_02_sheet135（0.446 / 0.709） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） |
| 107 | udānaaṭṭhakathā（最相近 attha_ku_03，包含度 0.61） | miuthimū | 文本比对推测 | 123:3 | 0.99 | 0.99 | miuthi-မိုးထိ（0.91，0.99） | 0.83 | attha_ku_03（0.614 / 0.920） | 不上传：与 WikiPali channel miuthi-မိုးထိ 几乎相同（包含度 0.91） |
| 109 | suttanipātaaṭṭhakathā (pa)（最相近 attha_ku_05_01，包含度 0.68） | miuthimū | 文本比对推测 | 125:3 | 0.66 | 0.66 | miuthi-မိုးထိ（0.65，0.66） | 0.81 | attha_ku_05_01（0.683 / 0.916） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） |
| 110 | suttanipātaaṭṭhakathā (du)（最相近 attha_ku_05_02，包含度 0.51） | miuthimū | 文本比对推测 | 125:3 | 0.66 | 0.66 | miuthi-မိုးထိ（0.60，0.66） | 0.93 | attha_ku_05_02（0.910 / 0.507） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.93） |
| 111 | vimānavatthuaṭṭhakathā（最相近 attha_ku_06，包含度 0.78） | miuthimū | 文本比对推测 | 126:3 | 0.92 | 0.92 | miuthi-မိုးထိ（0.92，0.92） | 0.84 | attha_ku_06（0.777 / 0.922） | 不上传：与 WikiPali channel miuthi-မိုးထိ 几乎相同（包含度 0.92） |
| 113 | theragāthāaṭṭhakathānissaya（文件题记） | 未知 | 未知 | 128:3 | 0.89 | 无同版本 | miuthi-မိုးထိ（0.22，0.89） | 0.27 | attha_ku_08_01_sheet146（0.206 / 0.242） | 2. WikiPali 有这本书，但没有这个版本 |
| 114 | theragāthāaṭṭhakathānissaya（文件题记） | 未知 | 未知 | 129:3 | 0.95 | 无同版本 | miuthi-မိုးထိ（0.20，0.95） | 0.35 | attha_ku_08_02_sheet149（0.298 / 0.270） | 2. WikiPali 有这本书，但没有这个版本 |
| 116 | apadānaaṭṭhakathā (pa) | 未知 | 未知 | 107:3 | 0.44 | 无同版本 | — | 0.86 | attha_ku_10（0.855 / 0.852） | 2. WikiPali 有这本书，但没有这个版本 |
| 117 | apadānaaṭṭhakathā (du) | 未知 | 未知 | 107:3 | 0.44 | 无同版本 | Pāmokkha-ပါမောက္ခ（0.23，0.44） | 0.91 | attha_ku_11（0.906 / 0.884） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.91） |
| 118 | buddhavaṃsaaṭṭhakathā（最相近 attha_ku_12，包含度 0.55） | 未知 | 未知 | 108:3 | 0.90 | 无同版本 | Kovidābhivaṃsa-ကောဝိဒါဘိဝံသ（0.48，0.90） | 0.57 | attha_ku_12（0.549 / 0.557） | 2. WikiPali 有这本书，但没有这个版本 |
| 119 | cariyāpiṭakaaṭṭhakathā（最相近 attha_ku_13_sheet150，包含度 0.42） | rhecharāto | 文本比对推测 | 109:3 | 无 | 无同版本 | — | 0.42 | attha_ku_13_sheet150（0.417 / 0.815） | 1. WikiPali 没有这本书 |
| 120 | ekanipātjāt（文件题记） | 未知 | 未知 | 110:4 | 0.99 | 无同版本 | Sujanābhivaṃsa-သုဇနာဘိဝံသ（0.29，0.99） | 0.13 | attha_ku_02_01（0.181 / 0.101） | 2. WikiPali 有这本书，但没有这个版本 |
| 121 | dukanipāṭhaṭṭhakathānissaya（文件题记） | 未知 | 未知 | 111:3 | 0.60 | 无同版本 | Kovidābhivaṃsa-ကောဝိဒါဘိဝံသ（0.41，0.39） | 0.18 | attha_ku_zat_02_sheet510（0.184 / 0.411） | 2. WikiPali 有这本书，但没有这个版本 |
| 122 | catukkanipāt jātnisya（文件题记） | 未知 | 未知 | 112:4 | 无 | 无同版本 | — | 0.00 | attha_ku_02_01（0.231 / 0.051） | 1. WikiPali 没有这本书 |
| 125 | temiyajātakaaṭṭhakathānissaya（文件题记） | dantiuṅ | 文本比对推测 | 115:3 | 0.21 | 0.12 | danatiuna-ဒန့်တိုင်（0.88，0.12） | 0.64 | attha_ku_02_01（0.207 / 0.081） | 3. WikiPali 有这个版本，但完成度低（< 50%） |
| 126 | bhūridattajātakaaṭṭhakathānissaya（文件题记） | dantiuṅ | 文本比对推测 | 117:3 | 0.71 | 0.71 | နိဿယ（0.82，0.71） | 0.65 | attha_ku_zat_07_sheet161（0.207 / 0.686） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） |
| 127 | mahāniddesa aṭṭhakathā(pathamatvai)（文件题记） | 未知 | 未知 | 118:3 | 无 | 无同版本 | — | 0.00 | attha_ku_18_01_sheet164（0.201 / 0.244） | 1. WikiPali 没有这本书 |
| 128 | cūḷaniddesaaṭṭhakathānissaya（文件题记） | 未知 | 未知 | 119:3 | 无 | 无同版本 | — | 0.00 | attha_ku_18_01_sheet164（0.211 / 0.150） | 1. WikiPali 没有这本书 |
| 129 | paṭisambhidāmaggaaṭṭhakathā (pa) | sāsanāre | 截图确认 | 120:3 | 0.99 | 0.99 | sāsanāre-သာသနာရေး（0.66，0.99） | 0.96 | attha_ku_18_01（0.943 / 0.944） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.96） |
| 130 | paṭisambhidāmaggaaṭṭhakathā (du) | sāsanāre | 截图确认 | 120:3 | 0.99 | 0.99 | sāsanāre-သာသနာရေး（0.78，0.99） | 0.96 | attha_ku_18_02（0.944 / 0.946） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.96） |
| 131 | nettippakaraṇaaṭṭhakathā | khyoṅkok | 截图确认 | 121:3 | 0.66 | 0.66 | arhaငasaddhammanandī-အရှင်သဒ္ဓမ္（0.94，0.66） | 0.97 | attha_ku_20（0.884 / 0.819） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） |
| 134 | dhammasaṅgaṇīpāḷi | thanoṅvanmū | 文本比对推测 | 73:3 | 0.15 | 无同版本 | Bhāsāṭīkā-ဘာသာဋီကာ（0.37，0.15） | 0.92 | mula_bi_01（0.896 / 0.885） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.92） |
| 135 | vibhaṅgapāḷi | rājagurumū | 截图确认 | 74:3 | 0.05 | 无同版本 | Bhāsāṭīkā-ဘာသာဋီကာ（0.54，0.05） | 0.88 | mula_bi_02（0.865 / 0.901） | 2. WikiPali 有这本书，但没有这个版本 |
| 136 | dhātukathāpāḷi（最相近 mula_bi_03，包含度 0.67） | bhuṃkyomū? | 文本比对推测（相近，未确认） | 75:3 | 0.04 | 无同版本 | Bhāsāṭīkā-ဘာသာဋီကာ（0.52，0.04） | 0.70 | mula_bi_03（0.673 / 0.830） | 2. WikiPali 有这本书，但没有这个版本 |
| 137 | puggalapaññattipāḷi | bhuṃkyomū | 文本比对推测 | 76:3 | 0.38 | 无同版本 | Bhāsāṭīkā-ဘာသာဋီကာ（0.46，0.38） | 0.89 | mula_bi_04（0.881 / 0.916） | 2. WikiPali 有这本书，但没有这个版本 |
| 138 | kathāvatthupāḷi | rājagurumū | 截图确认 | 77:3 | 0.32 | 无同版本 | Bhāsāṭīkā-ဘာသာဋီကာ（0.48，0.32） | 0.88 | mula_bi_05（0.860 / 0.883） | 2. WikiPali 有这本书，但没有这个版本 |
| 139 | yamakapāḷi (pa)（最相近 mula_bi_06_01，包含度 0.78） | 未知 | 未知 | 78:3 | 无 | 无同版本 | — | 0.79 | mula_bi_06_01（0.779 / 0.841） | 1. WikiPali 没有这本书 |
| 140 | yamakapāḷi (du)（最相近 mula_bi_06_02，包含度 0.79） | 未知 | 未知 | 79:3 | 无 | 无同版本 | — | 0.81 | mula_bi_06_02（0.789 / 0.792） | 1. WikiPali 没有这本书 |
| 141 | yamakapāḷi (ta) | miuthimū | 文本比对推测 | 80:3 | 无 | 无同版本 | — | 0.87 | mula_bi_06_03（0.870 / 0.874） | 1. WikiPali 没有这本书 |
| 142 | paṭṭhān, pāḷitonisya（文件题记） | 未知 | 未知 | 81:3 | 无 | 无同版本 | — | 0.42 | mula_bi_07_01_sheet072（0.294 / 0.108） | 1. WikiPali 没有这本书 |
| 144 | paṭṭhān-pāḷitonisya（文件题记） | 未知 | 未知 | 72:3 | 无 | 无同版本 | — | 0.06 | annya_bi_04（0.275 / 0.013） | 1. WikiPali 没有这本书 |
| 147 | aṭṭhasālinībhāsāṭīkā（文件题记） | bhāṭīmū | 文本比对推测 | 96:4 | 0.94 | 0.94 | Bhāsāṭīkā-ဘာသာဋီကာ（0.82，0.94） | 0.81 | attha_bi_01_sheet178（0.281 / 0.551） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） |
| 148 | vibhaṅgaaṭṭhakathā（最相近 attha_bi_02_sheet182，包含度 0.50） | bhāṭīmū | 文本比对推测 | 97:4 | 0.93 | 0.93 | Bhāsāṭīkā-ဘာသာဋီကာ（0.70，0.93） | 0.78 | attha_bi_02_sheet182（0.501 / 0.617） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） |
| 149 | pa ñcapakriuṇ aṭṭhakathā bhāsāṭīkā（文件题记） | bhāṭī | 文本比对推测 | 98:4 | 0.96 | 0.96 | Bhāsāṭīkā-ဘာသာဋီကာ（0.86，0.96） | 0.79 | attha_bi_03_sheet183（0.280 / 0.723） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） |
| 149 | pa ñcapakriuṇ aṭṭhakathā bhāsāṭīkā（文件题记） | bhāṭī | 文本比对推测 | 98:173 | 0.84 | 0.84 | Bhāsāṭīkā-ဘာသာဋီကာ（0.97，0.84） | 0.79 | attha_bi_03_sheet183（0.280 / 0.723） | 不上传：与 WikiPali channel Bhāsāṭīkā-ဘာသာဋီကာ 几乎相同（包含度 0.97） |
| 149 | pa ñcapakriuṇ aṭṭhakathā bhāsāṭīkā（文件题记） | bhāṭī | 文本比对推测 | 98:474 | 0.97 | 0.97 | Bhāsāṭīkā-ဘာသာဋီကာ（0.89，0.97） | 0.79 | attha_bi_03_sheet183（0.280 / 0.723） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） |
| 149 | pa ñcapakriuṇ aṭṭhakathā bhāsāṭīkā（文件题记） | bhāṭī | 文本比对推测 | 98:1623 | 0.95 | 0.95 | Bhāsāṭīkā-ဘာသာဋီကာ（0.92，0.95） | 0.79 | attha_bi_03_sheet183（0.280 / 0.723） | 不上传：与 WikiPali channel Bhāsāṭīkā-ဘာသာဋီကာ 几乎相同（包含度 0.92） |
| 149 | pa ñcapakriuṇ aṭṭhakathā bhāsāṭīkā（文件题记） | bhāṭī | 文本比对推测 | 98:1880 | 0.92 | 0.92 | Bhāsāṭīkā-ဘာသာဋီကာ（0.96，0.92） | 0.79 | attha_bi_03_sheet183（0.280 / 0.723） | 不上传：与 WikiPali channel Bhāsāṭīkā-ဘာသာဋီကာ 几乎相同（包含度 0.96） |
| 150 | dhammasaṅgaṇīmūlaṭīkā（最相近 tika_bi_01，包含度 0.67） | bhāṭīmū | 文本比对推测 | 172:3 | 0.77 | 0.77 | Bhāsāṭīkā-ဘာသာဋီကာ（0.89，0.77） | 0.96 | tika_bi_01（0.665 / 0.911） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.96） |
| 152 | vibhaṅ mūlaṭīkā（文件题记） | bhāṭīmū | 文本比对推测 | 173:3 | 0.81 | 0.81 | Bhāsāṭīkā-ဘာသာဋီကာ（0.38，0.81） | 0.87 | tika_bi_02_01_sheet209（0.829 / 0.217） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） |
| 154 | pañcapakaraṇamūlaṭīkā（最相近 tika_bi_03_sheet215，包含度 0.45） | bhāṭī | 文本比对推测 | 174:4 | 0.98 | 0.98 | Bhāsāṭīkā-ဘာသာဋီကာ（0.77，0.98） | 0.85 | tika_bi_03_sheet215（0.454 / 0.487） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） |
| 154 | pañcapakaraṇamūlaṭīkā（最相近 tika_bi_03_sheet215，包含度 0.45） | bhāṭī | 文本比对推测 | 174:100 | 0.99 | 0.99 | Bhāsāṭīkā-ဘာသာဋီကာ（0.79，0.99） | 0.85 | tika_bi_03_sheet215（0.454 / 0.487） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） |
| 154 | pañcapakaraṇamūlaṭīkā（最相近 tika_bi_03_sheet215，包含度 0.45） | bhāṭī | 文本比对推测 | 174:201 | 0.94 | 0.94 | Bhāsāṭīkā-ဘာသာဋီကာ（0.33，0.94） | 0.85 | tika_bi_03_sheet215（0.454 / 0.487） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） |
| 154 | pañcapakaraṇamūlaṭīkā（最相近 tika_bi_03_sheet215，包含度 0.45） | bhāṭī | 文本比对推测 | 174:865 | 0.94 | 0.94 | Bhāsāṭīkā-ဘာသာဋီကာ（0.78，0.94） | 0.85 | tika_bi_03_sheet215（0.454 / 0.487） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） |
| 154 | pañcapakaraṇamūlaṭīkā（最相近 tika_bi_03_sheet215，包含度 0.45） | bhāṭī | 文本比对推测 | 174:1059 | 0.98 | 0.98 | Bhāsāṭīkā-ဘာသာဋီကာ（0.82，0.98） | 0.85 | tika_bi_03_sheet215（0.454 / 0.487） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） |
| 156 | visuddhimaggo (pa)（最相近 annya_bi_01_sheet169，包含度 0.53） | prañmū | 文本比对推测 | 64:2 | 0.96 | 0.96 | prañña charāto-ပြည် ဆရာတော်（0.73，0.96） | 0.80 | annya_bi_01_sheet169（0.532 / 0.632） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） |
| 157 | visuddhimaggo (du)（最相近 annya_bi_02_sheet170，包含度 0.59） | prañmū | 文本比对推测 | 65:2 | 0.97 | 0.97 | prañña charāto-ပြည် ဆရာတော်（0.70，0.97） | 0.83 | annya_bi_02_sheet170（0.589 / 0.645） | 4. 其余（WikiPali 已有同版本，完成度 ≥ 50%） |
| 158 | visuddhimaggamahāṭīkā（文件题记） | mahācañ | 文本比对推测 | 66:2 | 0.99 | 0.99 | Mahasi Sayadaw（0.92，0.99） | 0.90 | old/visuddhimagga-mahatika/ဝိသုဒ္ဓိမဂ္ဂမဟာဋီကာနိသျ(1).md（0.905 / 0.911） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.90） |
| 159 | visuddhimaggamahāṭīkā nissaya（文件题记） | mahācañ | 文本比对推测 | 67:2 | 1.00 | 1.00 | Mahasi Sayadaw（0.98，1.00） | 0.92 | old/visuddhimagga-mahatika/ဝိသုဒ္ဓိမဂ္ဂမဟာဋီကာနိသျ(2).md（0.922 / 0.922） | 不上传：与 palimyanmarpitaka 几乎相同（包含度 0.92） |
