"""把 bio / palimyanmarpitaka 中 WikiPali 缺的 nissaya 分三批上传，生成计划表。

单位：WikiPali 一级章节（books 的 book:paragraph）× 版本组（同 edition_inventory.py 的归并规则）。
WikiPali 覆盖度：该章节缅文 nissaya channel 的最高完成度（reports/wikipali_nissaya_progress.tsv，一级章节）。
某版本组“WikiPali 已有同版本”：该章节有 channel 被判为同一版本（edition_inventory 的推断，不含“X?”），
     或该 channel 样本与组内某文件 8 字片段包含度 ≥ COVER；取这些 channel 的最高完成度为“同版本完成度”。
Bhāsāṭīkā 根本（ဘာသာဋီကာ，只注约 20–30% 的巴利句子）：channel 完成度 ≥ BHASA_MULA_FULL 视为全本（按 1.0 计）；
     义注的 Bhāsāṭīkā 是全注，不做此调整。
分批：
  跳过   同版本完成度 ≥ HALF（WikiPali 已有该版本且基本完整）
  第一批 章节覆盖度 < HALF（含 WikiPali 完全没有）：每章节选一个版本（主版本）
  第二批 章节覆盖度 ≥ HALF，但 WikiPali 现有版本与之不同：每章节选一个版本（主版本）
  第三批 其余未收录的版本（第一、二批章节里主版本以外的版本）
  例外：WikiPali 有 Bhāsāṭīkā 根本 channel 的章节（Bhāsāṭīkā 只注 20–30%，需要一个全注本），
       不论覆盖度，选一个 palimyanmarpitaka 有的、非 Bhāsāṭīkā 版本作主版本，放第一批。
主版本优先级：WikiPali 已有同版本但不全（补全）> 版本已知 > bio 与 palimyanmarpitaka 基础本都有（可互校）> 文件多。
底本：组内有 palimyanmarpitaka 基础本时用基础本或对应 bio（按 reports/bio_vs_pmp_choice.tsv 的“建议取”），
     同组的带标签本子列为校对参考；否则用 bio 或带标签本子本身。
版本未知的文本：bio 与基础本互相包含度 ≥ SAME_TEXT（reports/bio_vs_pmp.tsv）视为同一文本，同一典籍的分册归为一组。
输入：work/edition_state.json（edition_inventory.py 生成）、reports/bio_vs_pmp_choice.tsv、work/wikipali/books.json
输出：reports/upload_plan.tsv、reports/上传计划.md
用法：python3 -I analysis/edition_inventory.py && python3 -I analysis/upload_plan.py
"""
import collections
import csv
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from catalog_roman import roman  # noqa: E402
from edition_inventory import COVER, NOT_IN_WIKIPALI, gkey, key  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
HALF = 0.5
BHASA_MULA_FULL = 0.2   # Bhāsāṭīkā 根本只注约 20–30% 的巴利句子：完成度达到此值即视为全本
SAME_TEXT = 0.75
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
    choice = {x["palimyanmarpitaka"]: x for x in tsv("reports/bio_vs_pmp_choice.tsv")}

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

    # 章节覆盖度：全部缅文 nissaya channel（不设最低完成度）
    chap = collections.defaultdict(list)
    for x in tsv("reports/wikipali_nissaya_progress.tsv"):
        if x["channel"]:
            chap[f"{x['book']}:{x['para']}"].append((x["channel"], x["channel名"], float(x["progress"] or 0)))
    label = {(c, e): v.replace("（据 channel 名）", "") for c, e, v in st["chan_label"]}
    chscore = collections.defaultdict(dict)
    for c, e, f, v in st["chscore"]:
        chscore[(c, e)][f] = v

    plan = []          # [批次, 章节, 组名, 版本显示, 依据, 底本, 参考, 同版本完成度, 备注]
    skipped = []
    for ent in sorted(st["cand"], key=lambda e: tuple(map(int, e.split(":")))):
        is_mula = any(fid_of(f).startswith("mula_") for f in st["cand"][ent])
        raw = {c: p for c, _, p in chap.get(ent, [])}
        chs = [(c, n, 1.0 if is_mula and p >= BHASA_MULA_FULL and key(label.get((c, ent), "")) == "ဘာသာဋီကာ" else p)
               for c, n, p in chap.get(ent, [])]
        cov = max((p for _, _, p in chs), default=0.0)
        bhasa = is_mula and any(p > 0 and key(label.get((c, ent), "")) == "ဘာသာဋီကာ" for c, _, p in chap.get(ent, []))
        groups = collections.defaultdict(list)
        for f, (v, why) in st["cand"][ent].items():
            groups[gkey(v) if not v.startswith("版本未知") else unknown_key(v)].append((f, v, why))
        cands = []
        for g, items in groups.items():
            files = [f for f, _, _ in items]
            same = [(c, n, p) for c, n, p in chs
                    if ((c, ent) in label and not label[(c, ent)].endswith("?") and not g.startswith("版本未知")
                        and not g.endswith("?") and key(label[(c, ent)]) == g)
                    or max((chscore[(c, ent)].get(f, 0) for f in files), default=0) >= COVER]
            same_p = max((p for _, _, p in same), default=0.0)
            names = sorted({no_vol(v) for _, v, _ in items})
            if g.startswith("版本未知"):
                ver = "未知"
            elif g.endswith("?"):
                ver = "未知（相近：" + " / ".join(n.rstrip("?") for n in names) + "）"
            else:
                ver = " / ".join(names)
            why = "；".join(sorted({w.split("：")[-1] for _, _, w in items}))
            # 底本与参考
            bases = sorted(f for f in files if f.startswith("palimyanmarpitaka/") and "edition_of" not in pmp.get(fid_of(f), {}))
            bios = sorted(f for f in files if f.startswith("bio/"))
            sheets = sorted(f for f in files if f.startswith("palimyanmarpitaka/") and f not in bases)
            note = []
            if bases:
                main_src = []
                for b in bases:
                    c = choice.get(fid_of(b))
                    if c and c["建议取"] == "bio":
                        main_src.append(f"bio {c['bio']}")
                        note.append(f"bio {c['bio']} 质量优于 {fid_of(b)}")
                    else:
                        main_src.append(fid_of(b))
                    if c and c["大段漏文（用另一方补）"]:
                        note.append(f"{fid_of(b)}/bio {c['bio']} 大段漏文互补：{c['大段漏文（用另一方补）']}")
                src = "、".join(main_src)
                refs = [fid_of(f) for f in bios if f"bio {fid_of(f)[4:]}" not in main_src] + [fid_of(f) for f in bases if fid_of(f) not in main_src] + [fid_of(f) for f in sheets]
            elif bios:
                src, refs = "、".join(fid_of(f) for f in bios), [fid_of(f) for f in sheets]
            else:
                src, refs = "、".join(fid_of(f) for f in sheets), []
            both = bool(bases and bios)
            has_pmp = any(f.startswith("palimyanmarpitaka/") for f in files)
            origin = "两者" if has_pmp and bios else ("bio" if bios else "palimyanmarpitaka")
            if 0 < same_p < HALF:
                note.insert(0, f"补全 WikiPali 同版本 channel（{max(same, key=lambda z: z[2])[1]}，{same_p:.2f}）")
            rec = dict(ent=ent, g=g, ver=ver, origin=origin, has_pmp=has_pmp, why=why, src=src, refs="、".join(refs), same_p=same_p,
                       note="；".join(note), nfiles=len(files),
                       prio=(0 < same_p < HALF, ver != "未知" and not ver.startswith("未知（"), both, len(files)))
            if same_p >= HALF:
                skipped.append(rec)
            else:
                cands.append(rec)
        if not cands:
            continue
        cands.sort(key=lambda r: r["prio"], reverse=True)
        first = 1 if cov < HALF else 2
        if bhasa:
            pick = [r for r in cands if r["has_pmp"] and r["g"] != "ဘာသာဋီကာ"]
            if pick:
                cands.remove(pick[0])
                cands.insert(0, pick[0])
                pick[0]["note"] = "；".join(x for x in ["WikiPali 只有 Bhāsāṭīkā 根本（只注 20–30%），补一个全注本", pick[0]["note"]] if x)
                first = 1
        for i, r in enumerate(cands):
            r["batch"] = first if i == 0 else 3
            r["cov"] = cov
            rawmax = max(raw.values(), default=0.0)
            r["cov_show"] = f"{rawmax:.2f}" + ("（Bhāsāṭīkā 根本，视为全本）" if cov != rawmax else "")
            r["chs"] = "; ".join(f"{n or '（无名）'} {raw[c]:.2f}{'（Bhāsāṭīkā 根本，视为全本）' if p != raw[c] else ''}→{label.get((c, ent), '版本未定')}"
                                 for c, n, p in sorted(chs, key=lambda z: -z[2]) if p > 0) or "无"
            plan.append(r)

    def title(ent, r):
        w = wbooks.get(ent, {})
        my = ""
        for f in st["cand"][ent]:
            b = pmp.get(fid_of(f))
            if b:
                base = pmp.get(b.get("edition_of", b["id"]))
                my = base["title"] if base else re.sub(r"\s*\((?:[^()]|\([^()]*\))*\)$", "", b["title"])
                break
        return w.get("toc", ""), my

    with open(ROOT / "reports/upload_plan.tsv", "w", encoding="utf-8") as f:
        f.write("批次\t序号\tbook:para\t书名\t版本罗马化\t缅文名\tWikiPali覆盖度\tWikiPali现有channel→版本\t版本\t版本依据\t来源\t底本\t校对参考\t备注\n")
        tables, stats = {}, {}
        for b in (1, 2, 3):
            rows = [r for r in plan if r["batch"] == b]
            stats[b] = (len(rows), len({r["ent"] for r in rows}), sum(r["ver"] == "未知" or r["ver"].startswith("未知（") for r in rows))
            head = ["序号", "book:para", "书名", "版本罗马化", "缅文名", "WikiPali 覆盖度", "版本", "来源", "底本", "校对参考", "备注"]
            if b == 2:
                head.insert(6, "WikiPali 现有版本")
            out = ["| " + " | ".join(head) + " |", "|" + "|".join("-" for _ in head) + "|"]
            for i, r in enumerate(rows, 1):
                pl, my = title(r["ent"], r)
                f.write("\t".join(map(str, [b, i, r["ent"], pl, roman(r["ver"]), my, r["cov_show"], r["chs"], r["ver"], r["why"],
                                            r["origin"], r["src"], r["refs"], r["note"]])) + "\n")
                cells = [i, r["ent"], pl, roman(r["ver"]), my, "无" if r["cov"] == 0 else r["cov_show"], f"**{r['ver']}**" if r["ver"] == "未知" else r["ver"],
                         r["origin"], r["src"], r["refs"], r["note"]]
                if b == 2:
                    cells.insert(6, "<br>".join(r["chs"].split("; ")))
                out.append("| " + " | ".join(str(c).replace("|", "/") for c in cells) + " |")
            tables[b] = "\n".join(out)

    md = ["# 上传计划（bio / palimyanmarpitaka → WikiPali）", "",
          "由 `analysis/upload_plan.py` 生成；明细见 `reports/upload_plan.tsv`。版本结论来自 `reports/text_edition_final.tsv`（证据：段落释文对照 > 截图 > 20 字片段），"
          "WikiPali 覆盖度为一级章节缅文 nissaya channel 的最高完成度。", "",
          "## 规则", "",
          f"- 单位：WikiPali 一级章节 × 版本（版本名忽略册次和“မူ”归并）。",
          f"- **第一批**：WikiPali 没有缅文 nissaya，或最高完成度 < {HALF:.0%}。每个章节先上一个版本。",
          f"- **第二批**：WikiPali 已有（完成度 ≥ {HALF:.0%}），但版本与 bio / palimyanmarpitaka 的不同。每个章节先上一个版本。",
          "- **第三批**：其余 WikiPali 未收录的版本，即第一、二批章节中主版本以外的版本。",
          f"- 不上传：WikiPali 已有同一版本且完成度 ≥ {HALF:.0%}。",
          f"- Bhāsāṭīkā 根本只注约 20–30% 的巴利句子，WikiPali 上其 channel 完成度 ≥ {BHASA_MULA_FULL} 即视为全本（章节按已有处理，表中标“视为全本”）；义注的 Bhāsāṭīkā 是全注，不做调整。",
          "- 例外：WikiPali 有 Bhāsāṭīkā 根本 channel 的章节，不论覆盖度，都选一个 palimyanmarpitaka 有的非 Bhāsāṭīkā 版本放第一批（Bhāsāṭīkā 只注 20–30%，需要一个全注本；备注中注明）。",
          "- 每章节的主版本按以下顺序选：能补全 WikiPali 已有的同版本 channel > 版本已知 > bio 和 palimyanmarpitaka 都有（可互校）> 文件多。",
          "- 底本：有 palimyanmarpitaka 基础本的，默认用基础本；报告 5.6 判 bio 更好的（131、138、141、019）用 bio。另一方和同版本的带标签本子作校对参考，大段漏文用另一方补。",
          "- 来源：palimyanmarpitaka / bio / 两者（该版本两个来源都有文本，底本之外的一方列在校对参考）。",
          "- 版本：不含卷号（(ပ)、(ဒု) 等）；不知道的标“未知”；与某版本相近但未确认的标“未知（相近：X）”。", "",
          "## 统计", "",
          "| 批次 | 版本条目 | 章节 | 其中版本未知 |", "|-|-|-|-|"]
    for b in (1, 2, 3):
        md.append(f"| 第{'一二三'[b - 1]}批 | {stats[b][0]} | {stats[b][1]} | {stats[b][2]} |")
    md += ["", f"不上传（WikiPali 已有同版本，完成度 ≥ {HALF:.0%}）：{len(skipped)} 个版本条目。",
           "WikiPali books 中没有对应章节、暂不能上传的：" + "、".join(f"{k}（{v}）" for k, v in NOT_IN_WIKIPALI.items()) + "。", ""]
    names = {1: f"第一批：WikiPali 没有或覆盖度 < {HALF:.0%}", 2: "第二批：WikiPali 已有，但版本不同", 3: "第三批：其他版本"}
    for b in (1, 2, 3):
        md += [f"## {names[b]}", "", tables[b], ""]
    (ROOT / "reports/上传计划.md").write_text("\n".join(md), encoding="utf-8")
    for b in (1, 2, 3):
        print(f"第{b}批：{stats[b][0]} 条，{stats[b][1]} 章节，未知 {stats[b][2]}")
    print("跳过", len(skipped))


if __name__ == "__main__":
    main()
