"""上传计划（2026-12-19 用户定的原则）：palimyanmarpitaka 全部上传；bio 去掉与 WikiPali / palimyanmarpitaka 几乎相同的，其余上传。

单位：文件 × WikiPali 一级章节（一个文件对应几个章节就有几行）。文件 → 章节、版本归组沿用 work/edition_state.json
（edition_inventory.py 生成；版本按名称主体归并，忽略册次和“မူ”）。
上传顺序（palimyanmarpitaka、bio 各自按此排，章节内按 book:para）：
  1 WikiPali 没有这本书：该章节没有完成度 ≥ MIN_PROGRESS 的缅文 nissaya channel
  2 有这本书，但没有这个版本：章节有 channel，但没有一个被判为与该文件同版本
  3 有这个版本，但完成度低：同版本 channel 的最高完成度 < HALF
  4 其余（WikiPali 已有同版本，完成度 ≥ HALF）
同版本 channel：channel 的推断版本与该文件版本组同名（不含“X?”），或 channel 样本与组内某文件 8 字片段包含度 ≥ COVER。
Bhāsāṭīkā 根本（只注约 20–30% 的巴利句子）：channel 完成度 ≥ BHASA_MULA_FULL 按 1.0 计；义注的 Bhāsāṭīkā 是全注，不调整。
bio 不上传（报告 5.6 判定质量优于 palimyanmarpitaka 的 bio 例外，一律上传）：
  与 palimyanmarpitaka 几乎相同：bio 被同章节全部 palimyanmarpitaka 文件合起来包含 ≥ NEAR_SAME
      （reports/bio_vs_pmp_union.tsv，analysis/bio_pmp_union.py 生成）；
  与 WikiPali 几乎相同：某个完成度 ≥ HALF 的 channel 样本被该 bio 文件包含 ≥ NEAR_SAME。
palimyanmarpitaka 同章节同版本的重复录入（用户定，2026-12-19）：同一章节、同一版本组（版本确定，不含未知和“X?”）有几个文件时，
  按 md 文件大小从大到小，与已选文件重复的暂不上传，其余上传（分册互不重复，都上传）。
  重复：两文件 8 字片段包含度（任一方向）≥ DUP；两个都是带版本后缀的本子（多为分册）时要 ≥ DUP_SHEETS（网站重复上传）。
  （reports/pmp_pair_overlap.tsv，analysis/pmp_pair_overlap.py 生成）
输入：work/edition_state.json、reports/wikipali_nissaya_progress.tsv、reports/bio_vs_pmp_union.tsv、reports/pmp_pair_overlap.tsv、
     reports/bio_vs_pmp_choice.tsv（质量结论，写入备注）、work/wikipali/books.json
输出：reports/upload_plan.tsv、reports/上传计划.md、bio/README.md、palimyanmarpitaka/README.md
用法：python3 -I analysis/edition_inventory.py && python3 -I analysis/bio_pmp_union.py && python3 -I analysis/pmp_pair_overlap.py
     && python3 -I analysis/upload_plan.py
"""
import collections
import csv
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from catalog_roman import roman  # noqa: E402
from edition_inventory import COVER, MIN_PROGRESS, NOT_IN_WIKIPALI, gkey, key  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
HALF = 0.5
BHASA_MULA_FULL = 0.2   # Bhāsāṭīkā 根本只注约 20–30% 的巴利句子：完成度达到此值即视为全本
NEAR_SAME = 0.90        # bio “几乎相同”的包含度
SAME_TEXT = 0.75
# 用户指定基础本优先的章节（2026-12-20）：章节 → 原因
PREFER_BASE = {"78:3": "双论 sheet 本大量省略重复句式，难对齐", "79:3": "双论 sheet 本大量省略重复句式，难对齐",
               "80:3": "双论 sheet 本大量省略重复句式，难对齐"}
# 用户直接指定批次的文件（2026-12-20，优先于上面的自动规则）：文件 → 批次
FORCE_TIER = {f: 1 for f in ["mula_vi_01_pakhokku", "mula_vi_01_bhurakyi", "mula_vi_02_bhurakyi", "mula_vi_03_sheet006",
                             "mula_vi_03_sheet007", "mula_vi_04_sheet009", "mula_vi_04_sheet010", "mula_vi_05_sheet012"]}
FORCE_TIER.update({f"mula_vi_0{k}_bhasatika": 4 for k in range(1, 6)})   # 律藏根本：bhāsāṭīkā 第 4 批，其他 sheet 本第 1 批
DUP = 0.35              # 同章节同版本：两文件包含度（任一方向）达到此值算重复录入
DUP_SHEETS = 0.8        # 两个都是带版本后缀的本子（多为分册，共用套语）时的重复门槛
TIERS = {1: "WikiPali 没有这本书", 2: "WikiPali 有这本书，但没有这个版本", 3: "WikiPali 有这个版本，但完成度低（< 50%）",
         4: "其余（WikiPali 已有同版本，完成度 ≥ 50%）"}
# 卷号（不是版本名的一部分）：(ပ) (ဒု) (တ) (စ) (စတု) (ပဉ္စ) (ဆ) (သတ္တ) … (ပထမတွဲ)
VOL = re.compile(r"\s*\((?:ပ|ဒု|တ|စ|စတု|ပဉ္စ|ပဉ္စမ|ဆ|ဆဋ္ဌ|သတ္တ|အဋ္ဌ|နဝ|ဒသ|ပထမ|ဒုတိယ|တတိယ|စတုတ္ထ)?(?:တွဲ)?\)")


def no_vol(v):
    """版本名去卷号：ဦးဗုဓ် (ဒု) → ဦးဗုဓ်；မိုးထိမူ (ပ)? → မိုးထိမူ?"""
    return VOL.sub("", v).strip()


def tsv(p):
    return list(csv.DictReader(open(ROOT / p, encoding="utf-8"), delimiter="\t"))


def fid_of(f):
    """文件路径 → 简称：bio 001 / mula_vi_01_sheet123"""
    n = f.split("/")[-1].rsplit(".", 1)[0]
    return f"bio {n}" if f.startswith("bio/") else n


def main():
    st = json.loads((ROOT / "work/edition_state.json").read_text(encoding="utf-8"))
    pmp = {b["id"]: b for b in json.loads((ROOT / "palimyanmarpitaka/nissaya_downloads.json").read_text(encoding="utf-8"))["books"]}
    wbooks = {f"{b['book']}:{b['paragraph']}": b for b in json.loads((ROOT / "work/wikipali/books.json").read_text(encoding="utf-8"))}
    union = {x["bio"]: float(x["bio⊂pmp并集"]) for x in tsv("reports/bio_vs_pmp_union.tsv")}
    choice, better = {}, set()
    for x in tsv("reports/bio_vs_pmp_choice.tsv"):
        if x["建议取"] == "bio":
            better.add(f"bio {x['bio']}")
        n = []
        if x["建议取"] == "bio":
            n.append(f"报告 5.6：bio {x['bio']} 质量优于 {x['palimyanmarpitaka']}")
        if x["大段漏文（用另一方补）"]:
            n.append(f"{x['palimyanmarpitaka']} / bio {x['bio']} 大段漏文：{x['大段漏文（用另一方补）']}")
        if n:
            choice[x["palimyanmarpitaka"]] = choice[f"bio {x['bio']}"] = "；".join(n)

    # 版本未知的文本：bio 与基础本互相包含度 ≥ SAME_TEXT 的视为同一文本；同一典籍的分册（书名只差册次）归为一组
    same_text = {}
    for x in tsv("reports/bio_vs_pmp.tsv"):
        if x["名次"] == "1" and x["目标"].startswith("pmp/") and min(float(x["bio⊂目标"]), float(x["目标⊂bio"])) >= SAME_TEXT:
            same_text[x["bio"]] = x["目标"][4:]

    def unknown_key(v):
        m = re.match(r"版本未知（(?:bio )?(.+)）", v)
        fid = m.group(1) if m else v
        fid = same_text.get(fid, fid)
        t = pmp.get(fid, {}).get("title")
        return "版本未知（" + (re.sub(r"\s*\([^()]*\)$", "", t) if t else fid) + "）"

    chap = collections.defaultdict(list)
    for x in tsv("reports/wikipali_nissaya_progress.tsv"):
        if x["channel"]:
            chap[f"{x['book']}:{x['para']}"].append((x["channel"], x["channel名"], float(x["progress"] or 0)))
    label = {(c, e): v.replace("（据 channel 名）", "") for c, e, v in st["chan_label"]}
    chscore = collections.defaultdict(dict)
    for c, e, f, v in st["chscore"]:
        chscore[(c, e)][f] = v

    def title(ent):
        my = ""
        for f in st["cand"][ent]:
            b = pmp.get(fid_of(f))
            if b:
                base = pmp.get(b.get("edition_of", b["id"]))
                my = base["title"] if base else re.sub(r"\s*\((?:[^()]|\([^()]*\))*\)$", "", b["title"])
                break
        return wbooks.get(ent, {}).get("toc", ""), my

    rows, skipped = [], []
    for ent in sorted(st["cand"], key=lambda e: tuple(map(int, e.split(":")))):
        is_mula = any(fid_of(f).startswith("mula_") for f in st["cand"][ent])
        raw = {c: p for c, _, p in chap.get(ent, [])}
        chs = [(c, n, 1.0 if is_mula and p >= BHASA_MULA_FULL and key(label.get((c, ent), "")) == "ဘာသာဋီကာ" else p)
               for c, n, p in chap.get(ent, []) if p >= MIN_PROGRESS]
        groups = collections.defaultdict(list)
        for f, (v, why) in st["cand"][ent].items():
            groups[gkey(v) if not v.startswith("版本未知") else unknown_key(v)].append((f, v, why))
        chs_show = "; ".join(f"{n or '（无名）'} {raw[c]:.2f}{'（Bhāsāṭīkā 根本，视为全本）' if p != raw[c] else ''}→{label.get((c, ent), '版本未定')}"
                             for c, n, p in sorted(chs, key=lambda z: -z[2])) or "无"
        pl, my = title(ent)
        for g, items in groups.items():
            files = [f for f, _, _ in items]
            same = [(c, n, p) for c, n, p in chs
                    if ((c, ent) in label and not label[(c, ent)].endswith("?") and not g.startswith("版本未知")
                        and not g.endswith("?") and key(label[(c, ent)]) == g)
                    or max((chscore[(c, ent)].get(f, 0) for f in files), default=0) >= COVER]
            same_p = max((p for _, _, p in same), default=0.0)
            tier = 1 if not chs else 2 if not same else 3 if same_p < HALF else 4
            for f, v, why in sorted(items):
                fid = fid_of(f)
                ver = "未知" if g.startswith("版本未知") else no_vol(v)
                ver = ("未知（相近：" + ver.rstrip("?") + "）") if ver.endswith("?") else ver
                note = [choice[fid]] if fid in choice else []
                if same:
                    c, n, p = max(same, key=lambda z: z[2])
                    note.insert(0, f"WikiPali 同版本 channel：{n or '（无名）'} {raw[c]:.2f}")
                r = dict(ent=ent, g=g, pl=pl, my=my, fid=fid, ver=ver, why=why.split("：")[-1], tier=tier, same_p=same_p,
                         cov=max(raw.values(), default=0.0), chs=chs_show, src="bio" if f.startswith("bio/") else "palimyanmarpitaka")
                r["base"] = r["src"] == "palimyanmarpitaka" and "edition_of" not in pmp.get(fid, {})   # 基础本：另传 pmp-base-* channel
                wp = [(chscore[(c, ent)].get(f, 0), n, raw[c]) for c, n, p in chs]
                r["wp"] = max(wp) if wp else None
                if r["src"] == "bio":
                    u = union.get(fid[4:], 0.0)
                    r["union"] = u
                    near_w = [(n, chscore[(c, ent)].get(f, 0)) for c, n, p in chs
                              if raw[c] >= HALF and chscore[(c, ent)].get(f, 0) >= NEAR_SAME]
                    if fid in better:
                        note.append(f"质量优于 palimyanmarpitaka，照传（被同章节 palimyanmarpitaka 包含 {u:.2f}）")
                    elif u >= NEAR_SAME:
                        r["skip"] = f"与 palimyanmarpitaka 几乎相同（包含度 {u:.2f}）"
                    elif near_w:
                        n, sc = max(near_w, key=lambda z: z[1])
                        r["skip"] = f"与 WikiPali channel {n or '（无名）'} 几乎相同（包含度 {sc:.2f}）"
                    else:
                        note.append(f"被同章节 palimyanmarpitaka 包含 {u:.2f}")
                r["note"] = "；".join(note)
                (skipped if r.get("skip") else rows).append(r)

    # palimyanmarpitaka 同章节同版本的重复录入：按 md 大小从大到小，与已选文件重复的暂不上传
    ov = {}
    for x in tsv("reports/pmp_pair_overlap.tsv"):
        ov[(x["文件A"], x["文件B"])] = (float(x["A⊂B"]), float(x["B⊂A"]))
        ov[(x["文件B"], x["文件A"])] = (float(x["B⊂A"]), float(x["A⊂B"]))

    def size(f):
        return (ROOT / "palimyanmarpitaka/NsyMd" / f"{f}.md").stat().st_size

    def dup(a, b):
        x = max(ov.get((a, b), (0, 0)))
        both_sheets = "edition_of" in pmp.get(a, {}) and "edition_of" in pmp.get(b, {})
        return x >= (DUP_SHEETS if both_sheets else DUP)

    grp = collections.defaultdict(list)
    for r in rows:
        if r["src"] == "palimyanmarpitaka" and not r["g"].startswith("版本未知") and not r["g"].endswith("?"):
            grp[(r["ent"], r["g"], r["base"])].append(r)          # 基础本与带版本本子分别上传到不同 channel，互不算重复
    for rs in grp.values():
        kept = []
        for r in sorted(rs, key=lambda r: -size(r["fid"])):
            hit = next((k for k in kept if dup(r["fid"], k["fid"])), None)
            if hit:
                a, b = ov[(r["fid"], hit["fid"])]
                r["skip"] = (f"同章节同版本重复：上传较大的 {hit['fid']}（{size(hit['fid']) / 2 ** 20:.1f} MB，本文件 {size(r['fid']) / 2 ** 20:.1f} MB；"
                             f"本文件⊂它 {a:.2f}，它⊂本文件 {b:.2f}）")
                hit.setdefault("dups", []).append(r["fid"])
            else:
                kept.append(r)
        for k in kept:
            if k.get("dups"):
                k["note"] = "；".join(x for x in [k["note"], "同章节同版本的 " + "、".join(k["dups"]) + " 暂不上传（重复）"] if x)
    pskip = [r for r in rows if r.get("skip")]
    rows = [r for r in rows if not r.get("skip")]
    # palimyanmarpitaka 基础本另外排（用户定，2026-12-20）：同一章节有带版本的本子（sheet）要上传时，sheet 优先，
    # 基础本移到最后一批；只有基础本的章节，基础本按原批次。
    last = max(TIERS)
    has_sheet = {r["ent"] for r in rows if r["src"] == "palimyanmarpitaka" and not r["base"]} - set(PREFER_BASE)
    for r in rows:                                    # 用户指定基础本优先的章节：sheet 本移到最后一批
        if r["src"] == "palimyanmarpitaka" and not r["base"] and r["ent"] in PREFER_BASE and r["tier"] < last:
            r["note"] = "；".join(x for x in [f"原属第 {r['tier']} 批；此章用户指定基础本优先（{PREFER_BASE[r['ent']]}），sheet 本移到最后一批", r["note"]] if x)
            r["moved"], r["tier"] = r["tier"], last
    for r in rows:
        if r["src"] == "palimyanmarpitaka" and r["base"] and r["ent"] in has_sheet and r["tier"] < last:
            r["note"] = "；".join(x for x in [f"原属第 {r['tier']} 批；同章节有带版本的本子，基础本移到最后一批", r["note"]] if x)
            r["moved"], r["tier"] = r["tier"], last
    # 同一章节在同一批里有几个 sheet 版本：只留文件较大的版本（同版本分册合计）在本批，其余移到最后一批
    byb = collections.defaultdict(lambda: collections.defaultdict(list))
    for r in rows:
        if r["src"] == "palimyanmarpitaka" and not r["base"] and r["tier"] < last:
            byb[(r["ent"], r["tier"])][r["g"]].append(r)
    for (ent, t), eds in byb.items():
        if len(eds) < 2:
            continue
        tot = {g: sum(size(r["fid"]) for r in rs) for g, rs in eds.items()}
        top = max(tot, key=tot.get)
        keep = "、".join(r["fid"] for r in eds[top])
        for g, rs in eds.items():
            if g == top:
                continue
            for r in rs:
                r["tier"] = last
                r["moved"] = t
                r["note"] = "；".join(x for x in [f"原属第 {t} 批；同章节第 {t} 批已有较大的另一版本 {keep}（{tot[top] / 2 ** 20:.1f} MB，"
                                                  f"本版本 {tot[g] / 2 ** 20:.1f} MB），移到最后一批", r["note"]] if x)
    for r in rows:                                    # 用户直接指定的批次，最后施加
        t = FORCE_TIER.get(r["fid"])
        if t and r["tier"] != t:
            r["note"] = "；".join(x for x in [f"用户指定第 {t} 批（自动规则为第 {r['tier']} 批）",
                                              re.sub(r"原属第 \d 批；[^；]*；?", "", r["note"])] if x)
            r["tier"] = t
    pskip.sort(key=lambda r: (r["tier"], tuple(map(int, r["ent"].split(":"))), r["fid"]))
    rows.sort(key=lambda r: (r["src"] != "palimyanmarpitaka", r["tier"], tuple(map(int, r["ent"].split(":"))), r["fid"]))
    with open(ROOT / "reports/upload_plan.tsv", "w", encoding="utf-8") as f:
        f.write("来源\t顺序\t序号\t文件\tbook:para\t书名\t版本罗马化\t版本\t版本依据\t缅文名\tWikiPali最高完成度\t同版本完成度\tWikiPali现有channel→版本\t备注\n")
        for src in ("palimyanmarpitaka", "bio"):
            for i, r in enumerate((r for r in rows if r["src"] == src), 1):
                f.write("\t".join(map(str, [src + ("-base" if r.get("base") else ""), r["tier"], i, r["fid"], r["ent"], r["pl"], roman(r["ver"]), r["ver"], r["why"], r["my"],
                                            f"{r['cov']:.2f}", f"{r['same_p']:.2f}", r["chs"], r["note"]])) + "\n")
            if src == "palimyanmarpitaka":
                for r in pskip:
                    f.write("\t".join(map(str, ["palimyanmarpitaka" + ("-base" if r.get("base") else "") + "（暂不上传）", r["tier"], "", r["fid"], r["ent"], r["pl"], roman(r["ver"]), r["ver"],
                                                r["why"], r["my"], f"{r['cov']:.2f}", f"{r['same_p']:.2f}", r["chs"], r["skip"]])) + "\n")
        for r in skipped:
            f.write("\t".join(map(str, ["bio（不上传）", r["tier"], "", r["fid"], r["ent"], r["pl"], roman(r["ver"]), r["ver"], r["why"], r["my"],
                                        f"{r['cov']:.2f}", f"{r['same_p']:.2f}", r["chs"], r["skip"]])) + "\n")

    def table(rs, extra=False):
        head = ["序号", "文件", "book:para", "书名", "版本罗马化", "缅文名", "WikiPali 最高完成度"] + \
               (["WikiPali 现有 channel → 版本"] if extra else []) + ["版本", "备注"]
        out = ["| " + " | ".join(head) + " |", "|" + "|".join("-" for _ in head) + "|"]
        for i, r in enumerate(rs, 1):
            cells = [i, r["fid"] + ("（base）" if r.get("base") else ""), r["ent"], r["pl"], roman(r["ver"]), r["my"], "无" if r["cov"] < MIN_PROGRESS else f"{r['cov']:.2f}"] + \
                    (["<br>".join(r["chs"].split("; "))] if extra else []) + [f"**{r['ver']}**" if r["ver"] == "未知" else r["ver"], r.get("skip") or r["note"]]
            out.append("| " + " | ".join(str(c).replace("|", "/") for c in cells) + " |")
        return "\n".join(out)

    stat = collections.Counter((r["src"], r["tier"]) for r in rows)
    md = ["# 上传计划（bio / palimyanmarpitaka → WikiPali）", "",
          "由 `analysis/upload_plan.py` 生成；明细见 `reports/upload_plan.tsv`。版本结论来自 `reports/text_edition_final.tsv`"
          "（证据：段落释文对照 > 截图 > 20 字片段），WikiPali 完成度为一级章节缅文 nissaya channel 的完成度。", "",
          "## 原则（2026-12-19）", "",
          "- **palimyanmarpitaka 全部对齐后上传**，顺序：",
          *[f"  {k}. {v}" for k, v in TIERS.items()],
          f"- **bio 不全部上传**：与 palimyanmarpitaka 或 WikiPali 现有文本几乎相同的不传，其余上传，顺序同上。"
          "报告 5.6 判定质量优于 palimyanmarpitaka 的 bio（`reports/bio_vs_pmp_choice.tsv` 建议取 bio）一律上传。",
          f"  - 与 palimyanmarpitaka 几乎相同：bio 被同章节全部 palimyanmarpitaka 文件合起来包含 ≥ {NEAR_SAME}（8 字片段，`reports/bio_vs_pmp_union.tsv`）。",
          f"  - 与 WikiPali 几乎相同：某个完成度 ≥ {HALF:.0%} 的 channel 样本被该 bio 文件包含 ≥ {NEAR_SAME}。",
          f"- **palimyanmarpitaka 同章节同版本有几个文件时**，每一批里只传文件较大的：按 md 大小从大到小，与已选文件重复的暂不上传"
          f"（8 字片段包含度任一方向 ≥ {DUP}；两个都是带版本后缀的本子时 ≥ {DUP_SHEETS}，`reports/pmp_pair_overlap.tsv`），"
          "分册之间不重复，都上传。版本未知或未确认的不合并。",
          f"- **palimyanmarpitaka 同一章节在同一批里有几个 sheet 版本时**，只留文件较大的版本（同版本分册大小合计）在本批，其余移到最后一批（第 {max(TIERS)} 批），备注注明原属第几批。",
          "- **palimyanmarpitaka 基础本（无版本后缀，网站标签 မူလနိဿယ）与带版本的本子分开上传**：来源记为 `palimyanmarpitaka-base`，"
          "上传到 `pmp-base-` 前缀的 channel（2026-12-20 用户定）。基础本是改编过的通俗本，带版本的本子逐页照印本录入；两者不算同版本重复。"
          "同一章节有带版本的本子时 sheet 优先，基础本移到最后一批；只有基础本的章节，基础本按原批次。同一批里几个 sheet 版本只留较大的，其余移到最后一批。",
          "- 单位：文件 × WikiPali 一级章节；一个文件对应几个章节就有几行。同一顺序内按 book:para 排。",
          f"- “WikiPali 没有这本书”：该章节没有完成度 ≥ {MIN_PROGRESS} 的缅文 nissaya channel。"
          f"“同版本”：channel 的推断版本与该文件同名（不含“X?”），或 channel 样本与同版本某文件 8 字片段包含度 ≥ {COVER}。",
          f"- Bhāsāṭīkā 根本只注约 20–30% 的巴利句子，其 channel 完成度 ≥ {BHASA_MULA_FULL} 视为全本；义注的 Bhāsāṭīkā 是全注，不调整。",
          "- 版本：不含卷号；不知道的标“未知”；与某版本相近但未确认的标“未知（相近：X）”。", "",
          "## 统计", "", "| 顺序 | palimyanmarpitaka | bio |", "|-|-|-|"]
    for t in TIERS:
        md.append(f"| {t}. {TIERS[t]} | {stat[('palimyanmarpitaka', t)]} | {stat[('bio', t)]} |")
    md += [f"| 合计 | {sum(v for (s, _), v in stat.items() if s == 'palimyanmarpitaka')} | {sum(v for (s, _), v in stat.items() if s == 'bio')} |", "",
           f"palimyanmarpitaka 暂不上传（同章节同版本重复）：{len(pskip)} 行（{len({r['fid'] for r in pskip})} 个文件），见文末。",
           f"bio 不上传：{len(skipped)} 行（{len({r['fid'] for r in skipped})} 个文件），见文末。",
           "WikiPali books 中没有对应章节、暂不能上传的 palimyanmarpitaka 文件：" + "、".join(f"{k}（{v}）" for k, v in NOT_IN_WIKIPALI.items()) + "。", ""]
    for src in ("palimyanmarpitaka", "bio"):
        md += [f"## {src}", ""]
        for t in TIERS:
            rs = [r for r in rows if r["src"] == src and r["tier"] == t]
            if rs:
                md += [f"### {t}. {TIERS[t]}（{len(rs)}）", "", table(rs, extra=t > 1), ""]
    md += ["## palimyanmarpitaka 暂不上传（同章节同版本重复）", "", table(pskip), ""]
    md += ["## bio 不上传", "", table(sorted(skipped, key=lambda r: (r["fid"], r["ent"]))), ""]
    (ROOT / "reports/上传计划.md").write_text("\n".join(md), encoding="utf-8")
    bio_readme(rows + skipped, union)
    pmp_readme(rows, pskip)
    for (s, t), v in sorted(stat.items()):
        print(s, t, v)
    print("palimyanmarpitaka 暂不上传", len(pskip), "bio 不上传", len(skipped))


def bio_readme(rs, union):
    """bio/README.md：每个 bio 文件的版本、与 WikiPali / palimyanmarpitaka 的比对结果、上传优先级"""
    ed = {x["文件名"].split("/")[-1][:-4]: x for x in tsv("bio/edition_table.tsv")}
    best = {}
    for x in tsv("reports/bio_vs_pmp.tsv"):
        if x["名次"] == "1":
            best[x["bio"]] = f"{x['目标'].removeprefix('pmp/')}（{x['bio⊂目标']} / {x['目标⊂bio']}）"
    by = collections.defaultdict(list)
    for r in rs:
        by[r["fid"][4:]].append(r)
    head = ["文件", "书名", "版本", "版本依据", "WikiPali 章节", "WikiPali 最高完成度", "WikiPali 同版本完成度",
            "与 WikiPali 最接近的 channel（包含度，完成度）", "与 pmp 同章节全部文件（包含度）", "最相近的 pmp 文件（bio⊂pmp / pmp⊂bio）", "上传优先级"]
    out = ["| " + " | ".join(head) + " |", "|" + "|".join("-" for _ in head) + "|"]
    cnt = collections.Counter()
    for n in sorted(ed):
        e = ed[n]
        for r in sorted(by.get(n, []), key=lambda r: tuple(map(int, r["ent"].split(":")))) or [None]:
            if r is None:
                cells = [n, e["书名（罗马）"], e["版本名称（罗马）"], e["版本依据"], "—", "", "", "", f"{union.get(n, 0):.2f}", best.get(n, ""), "无对应章节"]
            else:
                wp = r.get("wp")
                pri = f"不上传：{r['skip']}" if r.get("skip") else f"{r['tier']}. {TIERS[r['tier']]}"
                cnt["不上传" if r.get("skip") else r["tier"]] += 1
                cells = [n, e["书名（罗马）"], e["版本名称（罗马）"], e["版本依据"], r["ent"],
                         "无" if r["cov"] < MIN_PROGRESS else f"{r['cov']:.2f}", f"{r['same_p']:.2f}" if r["same_p"] else "无同版本",
                         f"{wp[1] or '（无名）'}（{wp[0]:.2f}，{wp[2]:.2f}）" if wp and wp[0] else "—",
                         f"{r.get('union', 0):.2f}", best.get(n, ""), pri]
            out.append("| " + " | ".join(str(c).replace("|", "/") for c in cells) + " |")
    md = ["# bio：手工录入的缅文 nissaya", "",
          "本文件由 `analysis/upload_plan.py` 生成，版本结论或比对结果变了要重跑（见 `reports/上传计划.md`）。", "",
          "## 目录", "",
          "| 路径 | 内容 |", "|-|-|",
          "| `NsyData/*.txt` | 原始录入文本，Zawgyi 编码，只读 |",
          "| `NsyUni/*.txt` | 转成 Unicode 的版本（旧转换器，留有转码残留） |",
          "| `NsyMd/*.md` | WikiPali nissaya 格式（`analysis/bio_to_nissaya.py`；参照 NsyData 修正了转码残留） |",
          "| `edition_table.tsv` | 文件版本表（`analysis/file_edition_tables.py`） |", "",
          "## 上传原则", "",
          "palimyanmarpitaka 全部上传；bio 中与 palimyanmarpitaka 或 WikiPali 现有文本几乎相同的不上传，其余按以下顺序上传。"
          "报告 5.6 判定质量优于 palimyanmarpitaka 的 bio（`reports/bio_vs_pmp_choice.tsv` 建议取 bio）一律上传。", "",
          *[f"{k}. {v}" for k, v in TIERS.items()], "",
          f"- 与 pmp 几乎相同：bio 被同一 WikiPali 章节的全部 palimyanmarpitaka 文件合起来包含 ≥ {NEAR_SAME}（8 字片段抽样，`reports/bio_vs_pmp_union.tsv`）。",
          f"- 与 WikiPali 几乎相同：某个完成度 ≥ {HALF:.0%} 的 channel 样本被该 bio 文件包含 ≥ {NEAR_SAME}。",
          f"- 同版本：channel 推断版本与 bio 同名，或 channel 样本与同版本文件包含度 ≥ {COVER}。WikiPali 完成度为一级章节缅文 nissaya channel 的完成度。",
          "- 一个文件对应几个 WikiPali 章节就有几行。", "",
          "## 统计", "", "| 上传优先级 | 行数 |", "|-|-|",
          *[f"| {k}. {v} | {cnt[k]} |" for k, v in TIERS.items()], f"| 不上传 | {cnt['不上传']} |", "",
          "## 文件", "", *out, ""]
    (ROOT / "bio/README.md").write_text("\n".join(md), encoding="utf-8")


def pmp_readme(rs, pskip):
    """palimyanmarpitaka/README.md：每个文件的版本、与 WikiPali / bio 的比对结果、上传顺序"""
    ed = {x["文件名"][4:-5]: x for x in tsv("palimyanmarpitaka/edition_table.tsv")}
    bio_of = collections.defaultdict(list)
    for x in tsv("reports/bio_vs_pmp.tsv"):
        if x["名次"] == "1" and x["目标"].startswith("pmp/"):
            bio_of[x["目标"][4:]].append(f"{x['bio']}（{x['bio⊂目标']} / {x['目标⊂bio']}）")
    by = collections.defaultdict(list)
    for r in rs + pskip:
        if r["src"] == "palimyanmarpitaka":
            by[r["fid"]].append(r)
    head = ["文件", "书名", "版本", "版本依据", "WikiPali 章节", "WikiPali 最高完成度", "WikiPali 同版本完成度",
            "与 WikiPali 最接近的 channel（包含度，完成度）", "对应 bio（bio⊂pmp / pmp⊂bio）", "上传顺序", "备注"]
    out = ["| " + " | ".join(head) + " |", "|" + "|".join("-" for _ in head) + "|"]
    cnt = collections.Counter()
    for n, e in ed.items():                                     # 与 edition_table.tsv 同序
        for r in sorted(by.get(n, []), key=lambda r: tuple(map(int, r["ent"].split(":")))) or [None]:
            if r is None:
                cnt["无"] += 1
                cells = [n, e["书名（罗马）"], e["版本名称（罗马）"], e["版本依据"], "—", "", "", "", "、".join(bio_of.get(n, [])),
                         "暂不能上传（WikiPali 无对应章节）", ""]
            else:
                cnt["暂不上传" if r.get("skip") else r["tier"]] += 1
                wp = r.get("wp")
                cells = [n, e["书名（罗马）"], e["版本名称（罗马）"], e["版本依据"], r["ent"],
                         "无" if r["cov"] < MIN_PROGRESS else f"{r['cov']:.2f}", f"{r['same_p']:.2f}" if r["same_p"] else "无同版本",
                         f"{wp[1] or '（无名）'}（{wp[0]:.2f}，{wp[2]:.2f}）" if wp and wp[0] else "—",
                         "、".join(bio_of.get(n, [])), f"暂不上传（原属第 {r['tier']} 批）" if r.get("skip") else f"{r['tier']}. {TIERS[r['tier']]}",
                         r.get("skip") or r["note"]]
            out.append("| " + " | ".join(str(c).replace("|", "/") for c in cells) + " |")
    # 版本：每个文件归入它最靠前的一批；版本名归并：去掉“မူ”和册次括注，ဘာဋီ = ဘာသာဋီကာ，“未知（相近：X）”算未知
    def norm(v):
        v = re.sub(r"မူ$", "", v.replace("?", "").strip())
        v = re.sub(r"\s*\([^)]*\)$", "", v).strip()          # 册次 (ဒု-ဒု)、(မ)，出版地 (ရန်ကုန်)
        if v.startswith("未知"):
            return "未知"
        v = re.sub(r"မူ$", "", v).strip()
        return re.sub(r"^ဘာဋီ(?=$|-)", "ဘာသာဋီကာ", v)
    vcnt = collections.defaultdict(collections.Counter)
    my_of = {roman(norm(r["ver"])): norm(r["ver"]) for r in rs if r["src"] == "palimyanmarpitaka"}
    for n, e in ed.items():
        rr = by.get(n)
        up = [r for r in rr or [] if not r.get("skip")]
        if up:
            vcnt[norm(rr[0]["ver"])][min(r["tier"] for r in up)] += 1
        elif rr:
            vcnt[norm(rr[0]["ver"])]["skip"] += 1
        else:
            rv = re.sub(r"mū$", "", e["版本名称（罗马）"].replace("?", ""))
            vcnt[my_of.get(rv, rv)]["无"] += 1
    cols = list(TIERS) + ["skip", "无"]
    vtab = ["| 版本 | 罗马化 | 文件数 | " + " | ".join(f"第 {k} 批" for k in TIERS) + " | 暂不上传（重复） | 暂不能上传（无章节） |",
            "|" + "|".join("-" for _ in range(len(cols) + 3)) + "|"]
    for v, c in sorted(vcnt.items(), key=lambda x: (x[0] == "未知", -sum(x[1].values()), roman(x[0]))):
        vtab.append(f"| {v} | {'—' if v == '未知' else roman(v)} | {sum(c.values())} | " + " | ".join(str(c[k] or "") for k in cols) + " |")
    batches = []
    for k, t in TIERS.items():
        vs = sorted(((v, c[k]) for v, c in vcnt.items() if c[k]), key=lambda x: (x[0] == "未知", -x[1], roman(x[0])))
        batches += [f"### 第 {k} 批：{t}（{len(vs)} 个版本，{sum(c for _, c in vs)} 个文件）", "",
                    "、".join(f"{v}（{'未知' if v == '未知' else roman(v)}，{c}）" for v, c in vs), ""]
    md = ["# palimyanmarpitaka：palimyanmarpitaka.blogspot.com 的缅文 nissaya", "",
          "本文件由 `analysis/upload_plan.py` 生成，版本结论或比对结果变了要重跑（见 `reports/上传计划.md`）。", "",
          "## 目录", "",
          "| 路径 | 内容 |", "|-|-|",
          "| `raw/<id>.html` | 全量下载的原始 HTML（2026-12-05，来源 `https://sayadawtejinda.github.io/tipitaka/data/<id>.html`），只读 |",
          "| `NsyMd/<id>.md` | WikiPali nissaya 格式（`analysis/pmp_to_nissaya.py`，`analysis/pmp_md_check.py` 核对） |",
          "| `nissaya_downloads.json` `nissaya_editions.json` | 书目；版本标签、巴利页范围 |",
          "| `edition_table.tsv` | 文件版本表（`analysis/file_edition_tables.py`） |",
          "| `质量评估.md` | 115:3、109:3 与 bio 的质量对比 |", "",
          "无版本后缀的 id 是基础本（网站标签 မူလနိဿယ），`_sheetNNN`、`_bhurakyi` 等是带版本名的本子。"
          "带版本本子有两种页码：`[စာမျက်နှာ-N]` 巴利原文页，`(နိဿယစာအုပ် စာမျက်နှာ N)` nissaya 纸本页。", "",
          "## 上传原则", "",
          "palimyanmarpitaka 全部对齐后上传，按以下顺序：", "",
          *[f"{k}. {v}" for k, v in TIERS.items()], "",
          "同一章节、同一版本有几个文件时（如 214:2162 的 `mula_vi_02` 与 `mula_vi_02_bhurakyi`），每一批里只传文件较大的；"
          f"按 md 大小从大到小，与已选文件重复的标“暂不上传”并注明原因（8 字片段包含度任一方向 ≥ {DUP}，两个都是带版本后缀的本子时 ≥ {DUP_SHEETS}）。"
          "分册之间不重复，都上传。版本未知或未确认的不合并。", "",
          f"同一章节在同一批里有几个 sheet 版本时，只留文件较大的版本（同版本分册大小合计）在本批，其余移到最后一批（第 {max(TIERS)} 批），备注注明原属第几批。", "",
          f"- “WikiPali 没有这本书”：该章节没有完成度 ≥ {MIN_PROGRESS} 的缅文 nissaya channel。",
          f"- 同版本：channel 推断版本与该文件同名（不含“X?”），或 channel 样本与同版本文件 8 字片段包含度 ≥ {COVER}。"
          "WikiPali 完成度为一级章节缅文 nissaya channel 的完成度。",
          f"- Bhāsāṭīkā 根本只注约 20–30% 的巴利句子，其 channel 完成度 ≥ {BHASA_MULA_FULL} 视为全本。",
          "- “对应 bio”：以该文件为最相近目标的 bio 文件及双向包含度（`reports/bio_vs_pmp.tsv`）。bio 的上传判断见 `bio/README.md`。",
          "- 一个文件对应几个 WikiPali 章节就有几行。", "",
          "## 统计", "", "| 上传顺序 | 行数 |", "|-|-|",
          *[f"| {k}. {v} | {cnt[k]} |" for k, v in TIERS.items()], f"| 暂不上传（同章节同版本重复） | {cnt['暂不上传']} |",
          f"| 暂不能上传（WikiPali 无对应章节） | {cnt['无']} |", "",
          "## 版本", "",
          f"共 {len(vcnt)} 个版本（含“未知”）。归并版本名时去掉“မူ”和括注的册次、出版地，ဘာဋီ = ဘာသာဋီကာ，推测的版本（“X?”）算作 X，"
          "“未知（相近：X）”算作未知。每个文件只算一次，归入它要上传的章节中最靠前的一批（一个文件对应几个章节时，各章节的批次可能不同）；"
          "所有章节都因重复暂不上传的，计入“暂不上传（重复）”。", "",
          *vtab, "", *batches,
          "## 文件", "", *out, ""]
    (ROOT / "palimyanmarpitaka/README.md").write_text("\n".join(md), encoding="utf-8")


if __name__ == "__main__":
    main()
