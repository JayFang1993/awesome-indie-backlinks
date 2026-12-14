# Awesome Indie Backlinks — 独立开发 SEO 外链目录母库与五星避坑指南

[English](./README.md) | [简体中文](./README-CN.md) | [五星评级标准](./docs/scoring-rubric.md) | [结构化数据源 JSON](./data/directories.json) | [单项目提交台账模板](./templates/project-backlink-tracker-template.md)

一份面向独立开发者与 AI / SaaS 产品的**实战级 SEO 外链目录评测与提交母库**。

不同于网上动辄几百条却塞满死链和假免费付费墙的表格，本库每一条都按真实提交经验记录：
- **参考 Ahrefs DR 区间**（注明 DR3 与流量加权 DR4 模型波动）
- **真实链接属性**（尽量基于线上 HTML 源码实测 `dofollow` / `nofollow` / `ugc nofollow`）
- **真实提交门槛与成本**（是否需注册、是否需挂页脚 Badge、是否有 CAPTCHA/2FA、是否禁 AI 提交、排队周期、是否已转付费墙）
- **五星 ROI 综合评级**：综合 **收益（权重 + 属性 + 流量，占 60%）** 与 **提交成本/难度（费用 + 验证摩擦 + 通过率，占 40%）** 给出星级，方便新站快速照表提交。

> **最近更新**：`2026-12-14` · **累计实测收录平台**：**49 个**（`★★★★★` 10 · `★★★★☆` 10 · `★★★☆☆` 11 · `★★☆☆☆` 14 · `★☆☆☆☆` 4）

---

## 目录导航

- [一、强烈推荐（★★★★☆ – ★★★★★，T0 / T1 必交梯队）](#一强烈推荐t0--t1-必交梯队)
- [二、可选补充与品牌背书（★★★☆☆，T2 梯队）](#二可选补充与品牌背书t2-梯队)
- [三、低性价比与实测避坑区（★☆☆☆☆ – ★★☆☆☆）](#三低性价比与实测避坑区单向导权--低权--404)
- [四、实测已转为付费墙的站点（避免白花时间注册）](#四实测已转为付费墙的站点)
- [五、如何在自己的多站点项目中复用本母库](#五如何在自己的多站点项目中复用本母库)

---

## 一、强烈推荐（T0 & T1 必交梯队）

DR 50–92、真免费或挂页脚 Badge 换取真 `dofollow` / 强首发流量的最高 ROI 平台，所有新站建议优先打满这一组。

| 推荐星级 | 平台 | 参考 DR | 链接属性 | 费用模式 | 提交要求与周期 | 自动化 | 实测评价与避坑备注 |
| :---: | --- | :---: | :---: | --- | --- | :---: | --- |
| ★★★★★ | [**Product Hunt**](https://www.producthunt.com/posts/new)<br>`producthunt.com` | **90–91** | `条件 dofollow` | 完全免费 | 需注册 · 验证码/2FA · Schedule exact launch day (PT) | 需人工 | 独立开发首发标杆平台：除了高权重外链，更重要的是带来真实种子用户、品牌搜索与几十家二次抓取目录的自然外链。 |
| ★★★★★ | [**Fazier**](https://fazier.com/submit)<br>`fazier.com` | **80–85** | `dofollow` | 免费（需挂 Badge） | 需注册 · 需挂徽章 · 3–5 weeks scheduled launch | 挂标后自动 | 已实测跑通：注册后先发表 3 条有效产品评论解锁 Verify Badge，挂页脚徽章验链后即可免费预约上线日期拿高 DR dofollow。 |
| ★★★★★ | [**AlternativeTo**](https://alternativeto.net/manage-apps/)<br>`alternativeto.net` | **82** | `dofollow` | 完全免费 | 需注册 · 验证码/2FA · 1–4 weeks moderation queue | 需人工 | 高权重且自带大量竞品替代词自然流量。需过人机验证登录，提交时务必关联头部竞品以吃替代搜索词。 |
| ★★★★★ | [**Dang.ai**](https://dang.ai/submit)<br>`dang.ai` | **80–82** | `dofollow` | 免费（需挂 Badge） | 需注册 · 需挂徽章 · 3–4 weeks free queue | 挂标后自动 | 已实测跑通：官网页脚先挂官方 Badge，系统自动验链秒过并进入约 3–4 周免费 dofollow 排期。 |
| ★★★★★ | [**SaaSHub**](https://www.saashub.com/services/submit)<br>`saashub.com` | **76–81** | `dofollow` | 完全免费 | 需注册 · 禁 AI 提交 · 1–2 weeks (faster with domain email) | 需人工 | 顶级真免费 dofollow SaaS 目录。明确禁止 AI 代理自动提交，建议创始人本人用域名邮箱手动提交以加速审核。 |
| ★★★★★ | [**Uneed**](https://www.uneed.best/submit-a-tool)<br>`uneed.best` | **73–77** | `条件 dofollow` | 免费排队 / 付费加速 | 需注册 · Several weeks free queue | 需人工 | DR 77 独立开发发布板（Google OAuth 可直接登录）。2026-12-14 实测：免费队列需排数月，上线日票分 <10 会永久移出免费队列，≥20 才给 dofollow，且部分产品无免费资格。 |
| ★★★★★ | [**TinyLaunch**](https://www.tinylaunch.com/)<br>`tinylaunch.com` | **72–75** | `条件 dofollow` | 免费（需挂 Badge） | 需注册 · 需挂徽章 · 1–3 weeks free queue | 挂标后自动 | 高 DR 独立开发发布板（Google OAuth 可直接登录）。2026-12-13 实测：每账号同一时间仅限 1 个免费排期，且需挂徽章并进前三才给 dofollow。 |
| ★★★★★ | [**TinyShelf**](https://www.tinyshelf.co/)<br>`tinyshelf.co` | **75** | `dofollow` | 免费（需挂 Badge） | 需注册 · 需挂徽章 · Instant AI review | 挂标后自动 | TinyLaunch 官方推荐的姐妹目录站（DR 75），支持 AI 自动填充与即时审核，挂 TinyShelf 页脚徽章即可免费获 dofollow 外链。 |
| ★★★★★ | [**CodeHype**](https://www.codehype.ai/submit)<br>`codehype.ai` | **74** | `dofollow` | 免费（需挂 Badge） | 需注册 · 需挂徽章 · Free queue (~5 months) / Plus $15 | 挂标后自动 | DR 74 发布平台（Google OAuth 可直接登录）。2026-12-14 实测跑通：需挂专属产品官方 SVG 徽章验证所有权即可免费解锁 dofollow，当前免费队列约排 5 个月。 |
| ★★★★★ | [**BetterLaunch**](https://betterlaunch.app/)<br>`betterlaunch.app` | **~70** | `条件 dofollow` | 免费（需挂 Badge） | 需注册 · 需挂徽章 · Fast (days) | 挂标后自动 | 审核快、提供专属 /p/<slug> 详情页。2026-12-13 实测：免费档现要求官网 DR ≥ 10、每账号限 3 个免费产品，且仅周榜前 3 名给 dofollow。 |
| ★★★★☆ | [**Show HN (Hacker News)**](https://news.ycombinator.com/submit)<br>`news.ycombinator.com` | **92** | `条件 dofollow` | 完全免费 | 需注册 · 禁 AI 提交 · Instant (must earn upvotes) | 需人工 | 极高技术社区流量与自然二次外链杠杆（需达到一定点赞门槛才会去掉 nofollow），必须由创始人用真诚技术叙事发帖。 |
| ★★★★☆ | [**Indie Hackers**](https://www.indiehackers.com/products)<br>`indiehackers.com` | **80–81** | `nofollow` | 完全免费 | 需注册 · 验证码/2FA · Instant | 需人工 | 极佳的品牌实体背书与独立开发者曝光阵地（支持建产品主页与公开建造帖），Google 登录需 2FA。 |
| ★★★★☆ | [**Startup Fast**](https://startupfa.st/)<br>`startupfa.st` | **56–74** | `条件 dofollow` | 免费（需挂 Badge） | 需注册 · 需挂徽章 · Fast (days) | 挂标后自动 | 高 DR 发布板，但 2026-12-13 实测免费档需同时满足「挂页脚徽章 + 发布日排名前 3」才给 dofollow。 |
| ★★★★☆ | [**SaaSFame**](https://saasfame.com/)<br>`saasfame.com` | **~72** | `dofollow` | 免费（需挂 Badge） | 需注册 · 需挂徽章 · 1–2 weeks | 需人工 | DR 72 SaaS 目录（Google OAuth 可直接登录）。2026-12-14 实测：免费档提交前强制校验 Ahrefs DR ≥ 10，需永久挂徽章，审核周期最长 180 天。 |
| ★★★★☆ | [**PitchWall (formerly BetaPage)**](https://pitchwall.co/submit)<br>`pitchwall.co` | **70** | `dofollow` | 完全免费 | 需注册 · 验证码/2FA · 30+ days free queue | 需人工 | 原 BetaPage 已更名为 PitchWall（pitchwall.co/submit）。2026-12-13 实测跑通：Free Launch 免费给 DR 70 dofollow 外链（审核 30 天+），仅支持 OAuth 登录（GitHub/Google 等）。 |
| ★★★★☆ | [**SeeWhatNewAI**](https://www.seewhatnewai.com/)<br>`seewhatnewai.com` | **61–63** | `dofollow` | 免费（需挂 Badge） | 需注册 · 需挂徽章 · Fast (days) | 挂标后自动 | DR 61–63 的 AI 工具目录，挂官方徽章即可免费提交，流程顺畅。 |
| ★★★★☆ | [**AIHeron (智鹭 AI 导航)**](https://www.aiheron.com/)<br>`aiheron.com` | **53–57** | `dofollow` | 免费（需挂 Badge） | 需挂徽章 · 1 week | 挂标后自动 | 中文头部 AI 导航站，权重不错且适合面向中文用户的 AI 产品做互链与引流。 |
| ★★★★☆ | [**FWFW**](https://fwfw.app/)<br>`fwfw.app` | **52–55** | `dofollow` | 免费（需挂 Badge） | 需注册 · 需挂徽章 · Fast (days) | 挂标后自动 | 2026-12-13 实测 HTML 源码确认：/item/<slug> 详情页包含 3 条干净的真 dofollow 外链，诚信靠谱。 |
| ★★★★☆ | [**AgentWork.Tools**](https://agentwork.tools/)<br>`agentwork.tools` | **~53** | `dofollow` | 免费（需挂 Badge） | 需注册 · 需挂徽章 · Fast (days) | 挂标后自动 | 垂直 AI 工具目录，参考 DR 约 53，支持轻量文字徽章互链。 |
| ★★★★☆ | [**AIToolHunt**](https://aitoolhunt.co/)<br>`aitoolhunt.co` | **50–52** | `dofollow` | 免费（需挂 Badge） | 需注册 · 需挂徽章 · Fast (days) | 挂标后自动 | DR 50+ 的 AI 工具收录站，挂页脚 Listed 徽章即可免费收录。 |

---

## 二、可选补充与品牌背书（T2 梯队）

DR 30–50 中等权重目录，以及 DR 90+ 但为 `nofollow` 的品牌档案 / 开源生态曝光渠道（用于丰富外链多样性与建立品牌实体信任）。

| 推荐星级 | 平台 | 参考 DR | 链接属性 | 费用模式 | 提交要求与周期 | 自动化 | 实测评价与避坑备注 |
| :---: | --- | :---: | :---: | --- | --- | :---: | --- |
| ★★★☆☆ | [**Gravatar Profile**](https://gravatar.com/profile)<br>`gravatar.com` | **~97** | `nofollow` | 完全免费 | 需注册 · 验证码/2FA · Instant | 需人工 | DR 97 级品牌档案页（外链偏 nofollow，主要做品牌实体信任与外链多样性），注册有「我不是机器人」校验。 |
| ★★★☆☆ | [**GitHub: ikaijua/Awesome-AITools**](https://github.com/ikaijua/Awesome-AITools/pulls)<br>`github.com` | **96** | `nofollow` | 完全免费 | 需注册 · Strict review (~7.5% external PR acceptance rate) | 可全自动 | 6,400+ Star 中英文 AI 工具库，Bot 可全自动提 PR；但 GitHub README 为 nofollow 且外部 PR 实测通过率仅 ~7.5%，仅建议作为生态曝光加餐。 |
| ★★★☆☆ | [**About.me**](https://about.me/signup)<br>`about.me` | **90–92** | `nofollow` | 完全免费 | 需注册 · 验证码/2FA · Instant | 需人工 | DR 90+ 个人/品牌名片页，适合做新站品牌实体背书与外链比例平衡；注册需过验证码。 |
| ★★★☆☆ | [**AIHuntList**](https://aihuntlist.com/)<br>`aihuntlist.com` | **36–60** | `dofollow` | 免费（需挂 Badge） | 需注册 · 需挂徽章 · Fast (days) | 挂标后自动 | 不同第三方库 DR 波动区间较大（常见 36–54），属于中梯队挂标互链站。 |
| ★★★☆☆ | [**AI Finder Plus**](https://aifinderplus.com/)<br>`aifinderplus.com` | **26–58** | `dofollow` | 免费（需挂 Badge） | 需注册 · 需挂徽章 · Fast (days) | 挂标后自动 | 站内标注 26–32、FrogDR 记录 58，口径差异大，适合作为中梯队补充提交。 |
| ★★★☆☆ | [**iuu AI**](https://iuu.ai/)<br>`iuu.ai` | **46–50** | `dofollow` | 免费（需挂 Badge） | 需挂徽章 · 1–2 weeks | 挂标后自动 | DR 46–50 的中等稳定 AI 导航站，适合作为第二梯队补充。 |
| ★★★☆☆ | [**Next Launch**](https://nextlaunch.io/)<br>`nextlaunch.io` | **43–48** | `dofollow` | 免费（需挂 Badge） | 需注册 · 需挂徽章 · Fast (days) | 挂标后自动 | FrogDR 记录 DR 46，挂页脚 Powered-by 徽章可较快免费上线。 |
| ★★★☆☆ | [**ToolListed**](https://www.toollisted.com/)<br>`toollisted.com` | **~45** | `dofollow` | 免费（需挂 Badge） | 需注册 · 需挂徽章 · Fast (days) | 挂标后自动 | DomainRank 记录 DR 45（约 995 引荐域），部分免费工具分数偏低，属中梯队可选站。 |
| ★★★☆☆ | [**LaunchSoar**](https://launchsoar.com/)<br>`launchsoar.com` | **~32** | `dofollow` | 免费（需挂 Badge） | 需注册 · 需挂徽章 · Fast (days) | 挂标后自动 | 偏创作者工具向的新目录站，DomainRank 记录约 DR 32。 |
| ★★★☆☆ | [**Findly.tools**](https://findly.tools/)<br>`findly.tools` | **TBD** | `dofollow` | 免费（需挂 Badge） | 需注册 · 验证码/2FA · 1–2 weeks | 需人工 | 免费提交但带人机验证；公开 DR 暂缺，优先级排在 5 星站之后。 |
| ★★★☆☆ | [**GoodAITools**](https://goodaitools.com/)<br>`goodaitools.com` | **TBD** | `dofollow` | 完全免费 | 需注册 · 验证码/2FA · 1–3 weeks | 需人工 | 细分 AI 目录，带人机验证，优先级排在 DR 70+ 主力站之后。 |

---

## 三、低性价比与实测避坑区（单向导权 / 低权 / 404）

> **重要避坑提示**：官网首页页脚不要无脑堆几十个低权目录 Badge！遇到**详情页已 404**、**要求你挂 `dofollow` 徽章却回给你 `nofollow`**、或 **DR < 20** 的站点，应及时清理，避免首页权重白白流失。

| 推荐星级 | 平台 | 参考 DR | 链接属性 | 费用模式 | 提交要求与周期 | 自动化 | 实测评价与避坑备注 |
| :---: | --- | :---: | :---: | --- | --- | :---: | --- |
| ★★☆☆☆ | [**AI Jet**](https://aijet.cc/)<br>`aijet.cc` | **31–56** | `nofollow` | 免费（需挂 Badge） | 需注册 · 需挂徽章 · Fast (days) | 挂标后自动 | ⚠️ 避坑提醒：2026-12-13 源码实测 /item/videonote 给的是 rel='nofollow'，却要求你页脚挂回链，属于单向导权，不推荐优先提交。 |
| ★★☆☆☆ | [**ToolifyNav**](https://toolifynav.com/)<br>`toolifynav.com` | **~31** | `ugc nofollow` | 免费（需挂 Badge） | 需注册 · 需挂徽章 · Fast (days) | 挂标后自动 | ⚠️ 避坑提醒：2026-12-13 源码实测 /item/videonote 输出 rel='ugc nofollow' 且 DR 仅 ~31，用首页页脚位换取性价比很低。 |
| ★★☆☆☆ | [**Pikkai**](https://pikkai.com/)<br>`pikkai.com` | **21–30** | `dofollow` | 免费（需挂 Badge） | 需注册 · 需挂徽章 · Fast (days) | 挂标后自动 | DR 仅 21–30 却需占首页页脚徽章位，仅适合 DR 0 冷启动初期过渡，后期建议精简。 |
| ★★☆☆☆ | [**Shipstry**](https://shipstry.com/)<br>`shipstry.com` | **~14** | `dofollow` | 免费（需挂 Badge） | 需注册 · 需挂徽章 · Fast (days) | 挂标后自动 | 2026 年新上线小目录（DR ~14），拉升权重作用极小，不建议占用宝贵的官网页脚徽章位。 |
| ★★☆☆☆ | [**SaaS Directory**](https://saasdirectory.dev/)<br>`saasdirectory.dev` | **Unranked / New** | `dofollow` | 免费（需挂 Badge） | 需注册 · 需挂徽章 · Fast (days) | 挂标后自动 | 较新的小型目录站，暂无稳定公开 DR 基准，优先级低。 |
| ★☆☆☆☆ | [**IndexOf.AI**](https://indexof.ai/)<br>`indexof.ai` | **30–48** | 未知 | 免费（需挂 Badge） | 需注册 · 需挂徽章 · Unreliable / listing dropped | 挂标后自动 | 🚨 避坑预警：2026-12-13 实测已提交的 /tool/videonote 返回 HTTP 404（页面失效/被删），切勿盲挂页脚回链白白导权。 |
| ★☆☆☆☆ | [**NewName.ai**](https://newname.ai/)<br>`newname.ai` | **3–4** | `dofollow` | 免费（需挂 Badge） | 需注册 · 需挂徽章 · Fast | 挂标后自动 | DR 仅 3–4 却要求在官网挂回链徽章，对拉升权重几乎零收益且净流出权重，不建议提交。 |
| ★☆☆☆☆ | [**Flux AI Pro**](https://fluxai.pro/)<br>`fluxai.pro` | **Unranked / Low** | `dofollow` | 免费（需挂 Badge） | 需挂徽章 · Direct exchange | 需人工 | 非公开高权目录，偏小站互链，对 DR 拉升作用微弱，不推荐新站泛交。 |

---

## 四、实测已转为付费墙的站点

以下平台在许多过时的「免费外链清单」里仍被标为免费，但已于 **`2026-12-10` 实测确认强制收费或跳转付费订阅墙**，集中列于此帮你省去逐个注册踩坑的时间。

| 推荐星级 | 平台 | 参考 DR | 链接属性 | 费用模式 | 提交要求与周期 | 自动化 | 实测评价与避坑备注 |
| :---: | --- | :---: | :---: | --- | --- | :---: | --- |
| ★★☆☆☆ | [**SideProjectors**](https://www.sideprojectors.com/)<br>`sideprojectors.com` | **71–72** | `dofollow` | 强制付费 | 需注册 · Paid listing | 跳过（付费） | DR 较高（71–72），但 2026-12-10 实测已强制付费；零预算外链策略直接跳过。 |
| ★★☆☆☆ | [**Tap4 AI**](https://tap4.ai/submit)<br>`tap4.ai` | **61–72** | `dofollow` | 强制付费 | 需注册 · 需挂徽章 · 1–2 weeks | 跳过（付费） | 2026-12-13 实测：主动提交已仅剩 $10（4000 credits）付费通道，无免费互链提交入口。 |
| ★★☆☆☆ | [**AI With Me**](https://aiwith.me/submit)<br>`aiwith.me` | **55–68** | `dofollow` | 强制付费 | 需挂徽章 · 1–2 weeks | 跳过（付费） | 2026-12-13 实测：提交页仅剩付费选项（单次 $26.9 或包月 $39.9），已转付费墙。 |
| ★★☆☆☆ | [**OpenTools.ai**](https://opentools.ai/friends/launch-tool)<br>`opentools.ai` | **55–68** | `dofollow` | 强制付费 | 需注册 · Paid subscription | 跳过（付费） | 2026-12-10 实测已转为付费订阅墙（明确要求付费订阅才能提交），从免费清单剔除。 |
| ★★☆☆☆ | [**MicroLaunch**](https://microlaunch.net/submit)<br>`microlaunch.net` | **~65** | `dofollow` | 强制付费 | 需注册 · Paid launch | 跳过（付费） | 2026-12-10 实测提交入口直接跳转 /premium#pricing 付费页，无免费通道。 |
| ★★☆☆☆ | [**Neeed Directory**](https://neeed.directory/)<br>`neeed.directory` | **45–60** | `dofollow` | 强制付费 | 需注册 · Paid review | 跳过（付费） | 2026-12-10 实测已转为付费提交。 |
| ★★☆☆☆ | [**Easy With AI**](https://easywithai.com/submit-tool/)<br>`easywithai.com` | **~58** | `dofollow` | 强制付费 | 免注册直交 · Paid review | 跳过（付费） | 2026-12-10 实测提交按钮已改为收费 $125，相对 DR 70+ 免费目录性价比极低。 |
| ★★☆☆☆ | [**AI Tool Net**](https://www.aitoolnet.com/)<br>`aitoolnet.com` | **~57** | `dofollow` | 强制付费 | 需注册 · Paid review | 跳过（付费） | 不少旧外链清单仍标免费，但 2026-12-10 实测已转强制付费。 |
| ★★☆☆☆ | [**Launching Next**](https://www.launchingnext.com/submit/)<br>`launchingnext.com` | **55–57** | `dofollow` | 强制付费 | 免注册直交 · Paid review | 跳过（付费） | 2026-12-10 实测已转付费提交，从免费池排除。 |
| ★☆☆☆☆ | [**That AI Collection**](https://www.thataicollection.com/)<br>`thataicollection.com` | **TBD** | `dofollow` | 强制付费 | 免注册直交 · Paid review | 跳过（付费） | 2026-12-10 实测强制收费 $25 且权重/流量偏弱，不建议提交。 |

---

## 五、如何在自己的多站点项目中复用本母库

推荐采用 **「1 个公共母库 + N 个业务仓台账」** 的双层管理模式：
1. **公共母库（本仓库）**：只维护平台客观信息（DR、属性、要求、费用、五星评级与避坑记录），修改 `data/directories.json` 后执行 `python3 scripts/generate_docs.py` 自动同步中英双语榜单。
2. **业务项目仓库台账**：在每个具体网站的代码仓中新建 `docs/seo/backlink-submissions.md`（直接复制 [templates/project-backlink-tracker-template.md](./templates/project-backlink-tracker-template.md)），从母库按星级从高到低拉取未提交站点，记录提交时间、使用账号、Badge PR、审核状态、上线详情页与复核日期。
3. **30 天回检清理机制**：外链上线 30 天后抽检一次详情页 HTTP 状态与 `rel` 属性，遇到 404 或单向 `nofollow` 及时移除页脚徽章并同步降级母库星级。

## 欢迎共建

如果你发现了新的高 DR 免费 `dofollow` 目录，或实测某个站点已转付费 / 改 `nofollow` / 跑路，欢迎编辑 `data/directories.json`、运行 `python3 scripts/generate_docs.py` 并提交 PR！详见 [CONTRIBUTING.md](./CONTRIBUTING.md)。

## 开源协议

本仓库内容采用 [CC BY 4.0](./LICENSE) 许可协议，欢迎自由分享、Fork 与引用（注明出处即可）。
