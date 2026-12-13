# Five-Star ROI Scoring Rubric / 五星 ROI 评级标准

Every platform in `data/directories.json` is rated from **★☆☆☆☆ (1 star)** to **★★★★★ (5 stars)** using a transparent **Benefit (60%) × Cost & Friction (40%)** framework.

---

## 1. Benefit Dimension (60% Weight) / 收益维度（60%）

| Factor / 维度 | High Score / 高分 | Medium / 中分 | Low or Penalty / 低分或扣分 |
| --- | --- | --- | --- |
| **Domain Rating (DR)** | DR ≥ 70 | DR 40–69 | DR < 30（DR < 15 几乎无拉升作用） |
| **Real Link Attribute** | Verified `dofollow` | Conditional `dofollow` or high-traffic `nofollow` (e.g. GitHub / PH / IH) | Badge-required yet outputs `nofollow` / `ugc nofollow`（重罚） |
| **Organic Traffic & Stability** | Real user discovery traffic & stable URLs | Moderate directory traffic | Dead/404 listing pages or short-lived link farms（直接降为 1 星） |

> **DR3 vs DR4 Note**：Ahrefs DR4 weights organic search traffic more heavily than pure reciprocal link graphs. When a site's DR varies significantly between DR3 and DR4 (e.g., `56–74`), we record the range transparently.

---

## 2. Cost & Submission Friction Dimension (40% Weight) / 成本与难度维度（40%）

| Factor / 维度 | High Score / 极低成本 | Medium / 可接受成本 | Low / 高成本或高摩擦 |
| --- | --- | --- | --- |
| **Pricing / 费用** | 100% Free | Free with footer Badge | Mandatory paywall ($25–$125+, capped at ≤ 2 stars for free-first lists) |
| **Submission Friction / 提交难度** | Simple form / bot-automatable | Signup + badge verification | Strict CAPTCHA / OAuth 2FA / "No AI submission" (manual effort required) |
| **Approval Reliability / 通过率与周期** | Days to 4 weeks, predictable | 4+ weeks free queue | Very low acceptance rate (<10%) or silent listing removal |

---

## 3. Star Tier Definitions / 星级定义

- **★★★★★ (T0 Must-Submit / 必交)**：DR ≥ 70 + 真 `dofollow`（或顶级首发流量如 Product Hunt）+ 免费或挂 Badge 免费。
- **★★★★☆ (T1 High Priority / 高优)**：DR 50–69 + 真 `dofollow` + 免费/挂标免费，或高流量独立开发社区（Show HN / Indie Hackers）。
- **★★★☆☆ (T2 Optional / 可选补充)**：DR 30–49 中梯队 `dofollow` 目录，或 DR 90+ 但 `nofollow` 的品牌档案/开源清单。
- **★★☆☆☆ (T3 Low ROI / 慎交)**：DR < 30 挂标站、实测单向 `nofollow` 的挂标站，或已转为强制付费墙的站点。
- **★☆☆☆☆ (Avoid / 避坑)**：已实测页面 404 失效、DR 极低（如 DR 3–4）还要求首页挂回链、或低性价比强制收费小站。
