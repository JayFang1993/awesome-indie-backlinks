#!/usr/bin/env python3
"""Validate data/directories.json and regenerate README.md & README-CN.md."""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "directories.json"

LINK_LABELS_EN = {
    "dofollow": "`dofollow`",
    "dofollow_conditional": "`dofollow*`",
    "nofollow": "`nofollow`",
    "ugc_nofollow": "`ugc nofollow`",
    "unknown": "unknown",
}
LINK_LABELS_ZH = {
    "dofollow": "`dofollow`",
    "dofollow_conditional": "`条件 dofollow`",
    "nofollow": "`nofollow`",
    "ugc_nofollow": "`ugc nofollow`",
    "unknown": "未知",
}

PRICING_EN = {
    "free": "Free",
    "free_with_badge": "Free (Badge)",
    "free_queue_paid_fast": "Free queue / Paid fast",
    "paid_only": "Paid only",
}
PRICING_ZH = {
    "free": "完全免费",
    "free_with_badge": "免费（需挂 Badge）",
    "free_queue_paid_fast": "免费排队 / 付费加速",
    "paid_only": "强制付费",
}

AUTO_EN = {
    "full_auto": "Bot auto",
    "badge_then_auto": "Badge + Bot",
    "manual_required": "Manual",
    "excluded_paid": "Skip (Paid)",
}
AUTO_ZH = {
    "full_auto": "可全自动",
    "badge_then_auto": "挂标后自动",
    "manual_required": "需人工",
    "excluded_paid": "跳过（付费）",
}


def star_str(n: int) -> str:
    return "★" * n + "☆" * (5 - n)


def req_summary(req: dict, lang: str) -> str:
    tags = []
    if lang == "en":
        if req.get("registration"):
            tags.append("Signup")
        if req.get("badge_required"):
            tags.append("Footer Badge")
        if req.get("captcha_or_2fa"):
            tags.append("CAPTCHA/2FA")
        if req.get("no_ai_submission"):
            tags.append("No AI Bots")
        if not tags:
            tags.append("Open Form")
    else:
        if req.get("registration"):
            tags.append("需注册")
        if req.get("badge_required"):
            tags.append("需挂徽章")
        if req.get("captcha_or_2fa"):
            tags.append("验证码/2FA")
        if req.get("no_ai_submission"):
            tags.append("禁 AI 提交")
        if not tags:
            tags.append("免注册直交")
    wait = req.get("typical_wait")
    if wait:
        tags.append(wait)
    return " · ".join(tags)


def sort_key(item: dict):
    dr = item.get("dr_max") if item.get("dr_max") is not None else -1
    return (-item["stars"], -dr, item["name"].lower())


def render_table(items: list, lang: str) -> str:
    if lang == "en":
        header = "| Rating | Platform | DR | Link | Pricing | Submission Requirements | Mode | Notes |\n| :---: | --- | :---: | :---: | --- | --- | :---: | --- |"
    else:
        header = "| 推荐星级 | 平台 | 参考 DR | 链接属性 | 费用模式 | 提交要求与周期 | 自动化 | 实测评价与避坑备注 |\n| :---: | --- | :---: | :---: | --- | --- | :---: | --- |"
    rows = [header]
    for it in sorted(items, key=sort_key):
        stars = star_str(it["stars"])
        name_cell = f"[**{it['name']}**]({it['submit_url']})<br>`{it['domain']}`"
        dr_cell = f"**{it['dr_display']}**"
        link_cell = (LINK_LABELS_EN if lang == "en" else LINK_LABELS_ZH)[it["link_type"]]
        price_cell = (PRICING_EN if lang == "en" else PRICING_ZH)[it["pricing"]]
        req_cell = req_summary(it["requirements"], lang)
        auto_cell = (AUTO_EN if lang == "en" else AUTO_ZH)[it["bot_automation"]]
        note_cell = it["notes_en"] if lang == "en" else it["notes_zh"]
        rows.append(f"| {stars} | {name_cell} | {dr_cell} | {link_cell} | {price_cell} | {req_cell} | {auto_cell} | {note_cell} |")
    return "\n".join(rows)


def build_readme_en(data: dict) -> str:
    dirs = data["directories"]
    t_top = [d for d in dirs if d["stars"] >= 4 and d["pricing"] != "paid_only"]
    t_mid = [d for d in dirs if d["stars"] == 3 and d["pricing"] != "paid_only"]
    t_low = [d for d in dirs if d["stars"] <= 2 and d["pricing"] != "paid_only"]
    t_paid = [d for d in dirs if d["pricing"] == "paid_only"]

    counts = {s: sum(1 for d in dirs if d["stars"] == s) for s in range(5, 0, -1)}
    return f"""# Awesome Indie Backlinks — SEO Directory Master List & ROI Ratings

[English](./README.md) | [简体中文](./README-CN.md) | [Scoring Rubric](./docs/scoring-rubric.md) | [Structured JSON](./data/directories.json) | [Project Tracker Template](./templates/project-backlink-tracker-template.md)

A battle-tested, real-world curated repository of **SEO backlink directories, indie launchpads, AI catalogs, and open-source lists** for indie hackers and SaaS founders.

Unlike bloated 500-link spreadsheets full of dead domains and hidden paywalls, every entry here records:
- **Verified Ahrefs DR range** (noting DR3 vs DR4 traffic-weighted variance)
- **Actual link attribute** (`dofollow`, `nofollow`, `ugc nofollow` verified from live HTML where possible)
- **Real submission friction** (signup, footer badge requirement, CAPTCHA/2FA, "No AI submission" rules, queue times)
- **5-Star ROI Rating** balancing **SEO/Traffic Benefit (60%)** vs **Submission Cost & Friction (40%)**

> **Last updated**: `{data['updated_at']}` · **Total audited platforms**: **{len(dirs)}** (`★★★★★` {counts[5]} · `★★★★☆` {counts[4]} · `★★★☆☆` {counts[3]} · `★★☆☆☆` {counts[2]} · `★☆☆☆☆` {counts[1]})

> **Field-tested in production with [VideoNote](https://vidtonote.com/)** — an indie AI SaaS that turns YouTube, Bilibili, TikTok & X videos into timestamped notes, transcripts and mind maps. Every directory here is continuously submitted to, re-checked (HTTP status + live `rel` attribute) and re-rated against VideoNote's real backlink profile, so the ratings reflect what actually happens to a brand-new indie domain — not what a directory's landing page promises.

---

## Quick Navigation

- [1. Top Recommended (★★★★☆ – ★★★★★)](#1-top-recommended-t0--t1) — Start here for maximum DR lift per hour
- [2. Optional & Brand Citation Tier (★★★☆☆)](#2-optional--brand-citation-tier-t2) — Mid-tier directories & high-DR profile/ecosystem links
- [3. Low ROI & Trap Warnings (★☆☆☆☆ – ★★☆☆☆)](#3-low-roi--trap-warnings-free-badge-traps--broken) — Badge-for-nofollow traps, 404 drops & ultra-low DR sites
- [4. Verified Paid-Wall Directories (Excluded from Free Pool)](#4-verified-paid-wall-directories) — Sites often mislabeled "free" in older lists
- [5. How to Use This Repo for Your Own Sites](#5-how-to-use-this-repo-for-your-own-sites)

---

## 1. Top Recommended (T0 & T1)

High-ROI platforms (DR 50–99) that are genuinely free or offer verified `dofollow` value in exchange for a clean footer badge.

{render_table(t_top, "en")}

---

## 2. Optional & Brand Citation Tier (T2)

Useful secondary directories (DR 30–50), developer ecosystems (GitHub awesome lists, package registries, extension stores) and high-DR `nofollow` brand/entity citations for link-profile diversity.

{render_table(t_mid, "en")}

---

## 3. Low ROI & Trap Warnings (Free Badge Traps & Broken)

> **Warning**: Don't overcrowd your homepage footer with badges from low-DR sites, `nofollow`-only directories, or platforms that silently drop/404 your listing.

{render_table(t_low, "en")}

---

## 4. Verified Paid-Wall Directories

These directories frequently appear in "free directory" blog posts, but were **verified as paid-only** during live submissions (`2026-12-10` – `2026-12-29`). Listed here so you don't waste time registering.

{render_table(t_paid, "en")}

---

## 5. How to Use This Repo for Your Own Sites

1. **Maintain one master directory list here** (`data/directories.json` → run `python3 scripts/generate_docs.py` to regenerate both READMEs).
2. **Keep one submission tracker per product repo** using [templates/project-backlink-tracker-template.md](./templates/project-backlink-tracker-template.md) (e.g., a `docs/seo/` tracker file), recording submission date, submission method, badge PR, approval status, live URL, and next audit date.
3. **Prioritize in order**: `★★★★★` (all) → `★★★★☆` (verified `dofollow`) → selective `★★★☆☆`. Audit live backlinks 30 days after launch to prune any `404` or `nofollow` badge traps.

## Contributing

Found a new free high-DR directory, or noticed a site switched to paid / `nofollow` / `404`? Edit `data/directories.json`, run `python3 scripts/generate_docs.py`, and open a Pull Request! See [CONTRIBUTING.md](./CONTRIBUTING.md).

## License

Licensed under [CC BY 4.0](./LICENSE) — free to share, fork, and adapt with attribution.
"""


def build_readme_zh(data: dict) -> str:
    dirs = data["directories"]
    t_top = [d for d in dirs if d["stars"] >= 4 and d["pricing"] != "paid_only"]
    t_mid = [d for d in dirs if d["stars"] == 3 and d["pricing"] != "paid_only"]
    t_low = [d for d in dirs if d["stars"] <= 2 and d["pricing"] != "paid_only"]
    t_paid = [d for d in dirs if d["pricing"] == "paid_only"]

    counts = {s: sum(1 for d in dirs if d["stars"] == s) for s in range(5, 0, -1)}
    return f"""# Awesome Indie Backlinks — 独立开发 SEO 外链目录母库与五星避坑指南

[English](./README.md) | [简体中文](./README-CN.md) | [五星评级标准](./docs/scoring-rubric.md) | [结构化数据源 JSON](./data/directories.json) | [单项目提交台账模板](./templates/project-backlink-tracker-template.md)

一份面向独立开发者与 AI / SaaS 产品的**实战级 SEO 外链目录评测与提交母库**。

不同于网上动辄几百条却塞满死链和假免费付费墙的表格，本库每一条都按真实提交经验记录：
- **参考 Ahrefs DR 区间**（注明 DR3 与流量加权 DR4 模型波动）
- **真实链接属性**（尽量基于线上 HTML 源码实测 `dofollow` / `nofollow` / `ugc nofollow`）
- **真实提交门槛与成本**（是否需注册、是否需挂页脚 Badge、是否有 CAPTCHA/2FA、是否禁 AI 提交、排队周期、是否已转付费墙）
- **五星 ROI 综合评级**：综合 **收益（权重 + 属性 + 流量，占 60%）** 与 **提交成本/难度（费用 + 验证摩擦 + 通过率，占 40%）** 给出星级，方便新站快速照表提交。

> **最近更新**：`{data['updated_at']}` · **累计实测收录平台**：**{len(dirs)} 个**（`★★★★★` {counts[5]} · `★★★★☆` {counts[4]} · `★★★☆☆` {counts[3]} · `★★☆☆☆` {counts[2]} · `★☆☆☆☆` {counts[1]}）

> **全部基于 [VideoNote](https://vidtonote.com/) 真实产品持续实测** —— VideoNote 是一款独立开发的 AI SaaS，可将 YouTube、Bilibili、TikTok、X 视频一键转为带时间戳的 AI 笔记、逐字稿与思维导图。本库每个目录都以 VideoNote 为真实样本持续提交、回检（HTTP 状态 + 线上 `rel` 属性）并按其真实外链表现重新评级，反映的是一个全新独立站真实会遇到的结果，而不是目录落地页上的宣传承诺。

---

## 目录导航

- [一、强烈推荐（★★★★☆ – ★★★★★，T0 / T1 必交梯队）](#一强烈推荐t0--t1-必交梯队)
- [二、可选补充与品牌背书（★★★☆☆，T2 梯队）](#二可选补充与品牌背书t2-梯队)
- [三、低性价比与实测避坑区（★☆☆☆☆ – ★★☆☆☆）](#三低性价比与实测避坑区单向导权--低权--404)
- [四、实测已转为付费墙的站点（避免白花时间注册）](#四实测已转为付费墙的站点)
- [五、如何在自己的多站点项目中复用本母库](#五如何在自己的多站点项目中复用本母库)

---

## 一、强烈推荐（T0 & T1 必交梯队）

DR 50–99、真免费或挂页脚 Badge 换取真 `dofollow` / 强首发流量的最高 ROI 平台，所有新站建议优先打满这一组。

{render_table(t_top, "zh")}

---

## 二、可选补充与品牌背书（T2 梯队）

DR 30–50 中等权重目录、开发者生态（GitHub Awesome 列表、包管理器、扩展商店），以及 DR 90+ 但为 `nofollow` 的品牌档案 / 实体背书渠道（用于丰富外链多样性与建立品牌实体信任）。

{render_table(t_mid, "zh")}

---

## 三、低性价比与实测避坑区（单向导权 / 低权 / 404）

> **重要避坑提示**：官网首页页脚不要无脑堆几十个低权目录 Badge！遇到**详情页已 404**、**要求你挂 `dofollow` 徽章却回给你 `nofollow`**、或 **DR < 20** 的站点，应及时清理，避免首页权重白白流失。

{render_table(t_low, "zh")}

---

## 四、实测已转为付费墙的站点

以下平台在许多过时的「免费外链清单」里仍被标为免费，但已于 **`2026-12-10` – `2026-12-29` 实测确认强制收费或跳转付费订阅墙**，集中列于此帮你省去逐个注册踩坑的时间。

{render_table(t_paid, "zh")}

---

## 五、如何在自己的多站点项目中复用本母库

推荐采用 **「1 个公共母库 + N 个业务仓台账」** 的双层管理模式：
1. **公共母库（本仓库）**：只维护平台客观信息（DR、属性、要求、费用、五星评级与避坑记录），修改 `data/directories.json` 后执行 `python3 scripts/generate_docs.py` 自动同步中英双语榜单。
2. **业务项目仓库台账**：在每个具体网站的代码仓中新建一份 `docs/seo/` 外链台账（直接复制 [templates/project-backlink-tracker-template.md](./templates/project-backlink-tracker-template.md)），从母库按星级从高到低拉取未提交站点，记录提交时间、提交方式、Badge PR、审核状态、上线详情页与复核日期。
3. **30 天回检清理机制**：外链上线 30 天后抽检一次详情页 HTTP 状态与 `rel` 属性，遇到 404 或单向 `nofollow` 及时移除页脚徽章并同步降级母库星级。

## 欢迎共建

如果你发现了新的高 DR 免费 `dofollow` 目录，或实测某个站点已转付费 / 改 `nofollow` / 跑路，欢迎编辑 `data/directories.json`、运行 `python3 scripts/generate_docs.py` 并提交 PR！详见 [CONTRIBUTING.md](./CONTRIBUTING.md)。

## 开源协议

本仓库内容采用 [CC BY 4.0](./LICENSE) 许可协议，欢迎自由分享、Fork 与引用（注明出处即可）。
"""


def main():
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    seen_ids = set()
    for d in data["directories"]:
        assert d["id"] not in seen_ids, f"Duplicate id: {d['id']}"
        seen_ids.add(d["id"])
        assert 1 <= d["stars"] <= 5, f"Invalid stars for {d['id']}"

    en = build_readme_en(data)
    zh = build_readme_zh(data)

    if "--check" in sys.argv:
        ok = True
        if (ROOT / "README.md").read_text(encoding="utf-8") != en:
            print("README.md is out of date with data/directories.json")
            ok = False
        if (ROOT / "README-CN.md").read_text(encoding="utf-8") != zh:
            print("README-CN.md is out of date with data/directories.json")
            ok = False
        sys.exit(0 if ok else 1)

    (ROOT / "README.md").write_text(en, encoding="utf-8")
    (ROOT / "README-CN.md").write_text(zh, encoding="utf-8")
    print(f"Generated README.md & README-CN.md for {len(data['directories'])} directories.")


if __name__ == "__main__":
    main()
