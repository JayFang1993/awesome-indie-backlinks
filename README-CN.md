# Awesome Indie Backlinks — 独立开发 SEO 外链目录母库与五星避坑指南

[English](./README.md) | [简体中文](./README-CN.md) | [五星评级标准](./docs/scoring-rubric.md) | [结构化数据源 JSON](./data/directories.json) | [单项目提交台账模板](./templates/project-backlink-tracker-template.md)

一份面向独立开发者与 AI / SaaS 产品的**实战级 SEO 外链目录评测与提交母库**。

不同于网上动辄几百条却塞满死链和假免费付费墙的表格，本库每一条都按真实提交经验记录：
- **参考 Ahrefs DR 区间**（注明 DR3 与流量加权 DR4 模型波动）
- **真实链接属性**（尽量基于线上 HTML 源码实测 `dofollow` / `nofollow` / `ugc nofollow`）
- **真实提交门槛与成本**（是否需注册、是否需挂页脚 Badge、是否有 CAPTCHA/2FA、是否禁 AI 提交、排队周期、是否已转付费墙）
- **五星 ROI 综合评级**：综合 **收益（权重 + 属性 + 流量，占 60%）** 与 **提交成本/难度（费用 + 验证摩擦 + 通过率，占 40%）** 给出星级，方便新站快速照表提交。

> **最近更新**：`2027-01-02` · **累计实测收录平台**：**112 个**（`★★★★★` 16 · `★★★★☆` 19 · `★★★☆☆` 31 · `★★☆☆☆` 33 · `★☆☆☆☆` 13）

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

| 推荐星级 | 平台 | 参考 DR | 链接属性 | 费用模式 | 提交要求与周期 | 自动化 | 实测评价与避坑备注 |
| :---: | --- | :---: | :---: | --- | --- | :---: | --- |
| ★★★★★ | [**GitLab**](https://gitlab.com/users/sign_up)<br>`gitlab.com` | **92** | `dofollow` | 完全免费 | 需注册 · 验证码/2FA · Instant | 需人工 | 2026-12-31 实测：公开项目 README 中的链接为纯 `dofollow`。注册/登录有 Cloudflare 人机校验，需人工完成账号创建。 |
| ★★★★★ | [**Read the Docs**](https://app.readthedocs.org)<br>`readthedocs.org` | **92** | `dofollow` | 完全免费 | 需注册 · Instant after first build | 需人工 | 2026-12-31 实测：托管文档页内的外链为纯 `dofollow`。通过 GitHub App 登录并导入带文档的公开仓库即可。 |
| ★★★★★ | [**Dev.to**](https://dev.to/new)<br>`dev.to` | **91** | `dofollow` | 完全免费 | 需注册 · Instant publish | 可全自动 | 2026-12-24 两篇文章实测：正文上下文链接仅 `rel="noopener noreferrer"`，纯 `dofollow`、无需挂标。务必写真实工程实践文章，忌硬广。 |
| ★★★★★ | [**Product Hunt**](https://www.producthunt.com/posts/new)<br>`producthunt.com` | **90–91** | `条件 dofollow` | 完全免费 | 需注册 · 验证码/2FA · Schedule exact launch day (PT) | 需人工 | 独立开发首发标杆平台：除了高权重外链，更重要的是带来真实种子用户、品牌搜索与几十家二次抓取目录的自然外链。 |
| ★★★★★ | [**Slashdot Software**](https://slashdot.org/software/vendors/new)<br>`slashdot.org` | **90** | `dofollow` | 完全免费 | 需注册 · 验证码/2FA · Manual review | 需人工 | DR 90 免费 `dofollow` 软件目录（与 SourceForge 同一基础设施）。厂商注册页有 Cloudflare 校验，需创始人手动提交。 |
| ★★★★★ | [**Fazier**](https://fazier.com/submit)<br>`fazier.com` | **86** | `dofollow` | 免费（需挂 Badge） | 需注册 · 需挂徽章 · 3–5 weeks scheduled launch | 挂标后自动 | 2026-12-31 实测：上线后已被 Ahrefs 收录为 DR 86 纯 `dofollow` 外链。流程：注册后先发表 3 条有效产品评论解锁 Verify Badge，挂页脚徽章验链后即可免费预约上线日期。 |
| ★★★★★ | [**Twelve.tools**](https://twelve.tools/)<br>`twelve.tools` | **86** | `dofollow` | 免费（需挂 Badge） | 需注册 · 需挂徽章 · Days (badge check) | 挂标后自动 | 2026-12-26 实测：详情页 3 条外链仅 `rel="noopener"`，纯 `dofollow`。精选每日工具目录，先在页脚挂官方浅色徽章再提交。 |
| ★★★★★ | [**AlternativeTo**](https://alternativeto.net/manage-apps/)<br>`alternativeto.net` | **82** | `dofollow` | 完全免费 | 需注册 · 验证码/2FA · 1–4 weeks moderation queue | 需人工 | 高权重且自带大量竞品替代词自然流量。需过人机验证登录，提交时务必关联头部竞品以吃替代搜索词。 |
| ★★★★★ | [**Dang.ai**](https://dang.ai/submit)<br>`dang.ai` | **80–82** | `dofollow` | 免费（需挂 Badge） | 需注册 · 需挂徽章 · 3–4 weeks free queue | 挂标后自动 | 已实测跑通：官网页脚先挂官方 Badge，系统自动验链秒过并进入约 3–4 周免费 dofollow 排期。 |
| ★★★★★ | [**Findly.tools**](https://findly.tools/)<br>`findly.tools` | **82** | `dofollow` | 免费（需挂 Badge） | 需注册 · 需挂徽章 · ~1 week (auto-publishes after badge re-verification) | 挂标后自动 | 2026-12-29 实测：DR 82。首页挂官方徽章并被后台检测到后，免费档给 1 条 `dofollow`（部署后记得清 CDN 缓存）；$29 一次性可免挂标。 |
| ★★★★★ | [**Uneed**](https://www.uneed.best/submit-a-tool)<br>`uneed.best` | **73–77** | `条件 dofollow` | 免费排队 / 付费加速 | 需注册 · Several weeks free queue | 需人工 | DR 77 独立开发发布板（Google OAuth 可直接登录）。2026-12-14 实测：免费队列需排数月，上线日票分 <10 会永久移出免费队列，≥20 才给 dofollow，且部分产品无免费资格。 |
| ★★★★★ | [**TinyLaunch**](https://www.tinylaunch.com/)<br>`tinylaunch.com` | **72–75** | `条件 dofollow` | 免费（需挂 Badge） | 需注册 · 需挂徽章 · 1–3 weeks free queue | 挂标后自动 | 高 DR 独立开发发布板（Google OAuth 可直接登录）。2026-12-13 实测：每账号同一时间仅限 1 个免费排期，且需挂徽章并进前三才给 dofollow。 |
| ★★★★★ | [**TinyShelf**](https://www.tinyshelf.co/)<br>`tinyshelf.co` | **75** | `dofollow` | 免费（需挂 Badge） | 需注册 · 需挂徽章 · Instant AI review | 挂标后自动 | TinyLaunch 官方推荐的姐妹目录站（DR 75），支持 AI 自动填充与即时审核，挂 TinyShelf 页脚徽章即可免费获 dofollow 外链。 |
| ★★★★★ | [**CodeHype**](https://www.codehype.ai/submit)<br>`codehype.ai` | **74** | `dofollow` | 免费（需挂 Badge） | 需注册 · 需挂徽章 · Free queue (~5 months) / Plus $15 | 挂标后自动 | DR 74 发布平台（Google OAuth 可直接登录）。2026-12-14 实测跑通：需挂专属产品官方 SVG 徽章验证所有权即可免费解锁 dofollow，当前免费队列约排 5 个月。 |
| ★★★★★ | [**BetterLaunch**](https://betterlaunch.app/)<br>`betterlaunch.app` | **~70** | `条件 dofollow` | 免费（需挂 Badge） | 需注册 · 需挂徽章 · Fast (days) | 挂标后自动 | 审核快、提供专属 /p/<slug> 详情页。2026-12-13 实测：免费档现要求官网 DR ≥ 10、每账号限 3 个免费产品，且仅周榜前 3 名给 dofollow。 |
| ★★★★★ | [**Codeberg**](https://codeberg.org/repo/create)<br>`codeberg.org` | **78+** | `dofollow` | 完全免费 | 需注册 · Instant | 可全自动 | 非营利 FOSS 代码托管平台，几乎零垃圾内容。镜像一个开源仓库（SDK / CLI / MCP Server）并填写 Website 字段，实测纯 `dofollow`、无需挂标。 |
| ★★★★☆ | [**Show HN (Hacker News)**](https://news.ycombinator.com/submit)<br>`news.ycombinator.com` | **92** | `条件 dofollow` | 完全免费 | 需注册 · 禁 AI 提交 · Instant (must earn upvotes) | 需人工 | 极高技术社区流量与自然二次外链杠杆（需达到一定点赞门槛才会去掉 nofollow），必须由创始人用真诚技术叙事发帖。 |
| ★★★★☆ | [**SaaSHub**](https://www.saashub.com/services/submit)<br>`saashub.com` | **83** | `dofollow` | 完全免费 | 需注册 · 禁 AI 提交 · 1–2 weeks (indexed by Ahrefs ~1 week after going live) | 需人工 | 2027-01-02 实测：免费收录上线后默认 `nofollow`；用产品官方域名邮箱完成所有者验证/认领后，产品详情页 `Visit website` 链接变为纯 `dofollow`（`rel=""`），DR 83。仍明确禁止 AI 自动化提交，须创始人本人手动提交。 |
| ★★★★☆ | [**Glama MCP Registry**](https://glama.ai/mcp/servers)<br>`glama.ai` | **82** | `ugc nofollow` | 完全免费 | 需注册 · 1–3 days indexing | 可全自动 | 超大 MCP Server 收录库（`ugc nofollow`）。仓库补 `Dockerfile` + `glama.json` 可拿 A 级质量分；Glama 收录是 99k Star 的 punkpeye/awesome-mcp-servers 的硬性前置条件。 |
| ★★★★☆ | [**Indie Hackers**](https://www.indiehackers.com/products)<br>`indiehackers.com` | **80–81** | `nofollow` | 完全免费 | 需注册 · 验证码/2FA · Instant | 需人工 | 极佳的品牌实体背书与独立开发者曝光阵地（支持建产品主页与公开建造帖），Google 登录需 2FA。 |
| ★★★★☆ | [**Startup Fast**](https://startupfa.st/)<br>`startupfa.st` | **56–74** | `条件 dofollow` | 免费（需挂 Badge） | 需注册 · 需挂徽章 · Fast (days) | 挂标后自动 | 高 DR 发布板，但 2026-12-13 实测免费档需同时满足「挂页脚徽章 + 发布日排名前 3」才给 dofollow。 |
| ★★★★☆ | [**mcpservers.org**](https://mcpservers.org/submit)<br>`mcpservers.org` | **73** | 未知 | 完全免费 | 免注册直交 · ~4 days review | 可全自动 | 免费 MCP Server 目录；提交约 4 天上线，Ahrefs 一天内即收录外链。出链属性待复核。 |
| ★★★★☆ | [**PeerPush**](https://peerpush.com/submit)<br>`peerpush.com` | **72** | `dofollow` | 完全免费 | 需注册 · 验证码/2FA · Free queue | 需人工 | 免费 `dofollow` 发布站；输入 URL 后触发人机安全校验，需创始人本人手动提交。 |
| ★★★★☆ | [**SaaSFame**](https://saasfame.com/)<br>`saasfame.com` | **~72** | `dofollow` | 免费（需挂 Badge） | 需注册 · 需挂徽章 · Up to 180-day free review queue | 需人工 | DR 72 SaaS 目录（Google OAuth 登录）。2026-12-29 复测：免费档提交前实时调 Ahrefs 校验 DR ≥ 10，需永久挂页脚徽章（撤标会下架），审核最长 180 天；DR < 10 的新站无法走免费档。 |
| ★★★★☆ | [**SideProjectors**](https://www.sideprojectors.com/)<br>`sideprojectors.com` | **50–72** | `dofollow` | 完全免费 | 需注册 · ~4 days manual review | 可全自动 | 2026-12-28 纠正：免费项目展示可正常提交（此前“强制付费”为误判定价页）。上线项目页 HTTP 200，出链为纯 `dofollow`，无需挂标；2013 年运营至今的干净独立项目展示站。 |
| ★★★★☆ | [**PitchWall (formerly BetaPage)**](https://pitchwall.co/submit)<br>`pitchwall.co` | **70** | `dofollow` | 完全免费 | 需注册 · 验证码/2FA · 30+ days free queue | 需人工 | 原 BetaPage 已更名为 PitchWall（pitchwall.co/submit）。2026-12-13 实测跑通：Free Launch 免费给 DR 70 dofollow 外链（审核 30 天+），仅支持 OAuth 登录（GitHub/Google 等）。 |
| ★★★★☆ | [**SeeWhatNewAI**](https://www.seewhatnewai.com/)<br>`seewhatnewai.com` | **61–63** | `dofollow` | 免费（需挂 Badge） | 需注册 · 需挂徽章 · Fast (days) | 挂标后自动 | DR 61–63 的 AI 工具目录，挂官方徽章即可免费提交，流程顺畅。 |
| ★★★★☆ | [**Startup Ranking**](https://www.startupranking.com/startup/create/url-validation)<br>`startupranking.com` | **62** | `dofollow` | 完全免费 | 需注册 · 验证码/2FA · Manual review | 需人工 | 免费 `dofollow` 创业公司资料页；URL 校验步骤有 Cloudflare 校验，需手动提交。 |
| ★★★★☆ | [**FWFW**](https://fwfw.app/)<br>`fwfw.app` | **52–55** | `dofollow` | 免费（需挂 Badge） | 需注册 · 需挂徽章 · Fast (days) | 挂标后自动 | 2026-12-13 实测 HTML 源码确认：/item/<slug> 详情页包含 3 条干净的真 dofollow 外链，诚信靠谱。 |
| ★★★★☆ | [**AgentWork.Tools**](https://agentwork.tools/)<br>`agentwork.tools` | **~53** | `dofollow` | 免费（需挂 Badge） | 需注册 · 需挂徽章 · Fast (days) | 挂标后自动 | 垂直 AI 工具目录，参考 DR 约 53，支持轻量文字徽章互链。 |
| ★★★★☆ | [**AIToolHunt**](https://aitoolhunt.co/)<br>`aitoolhunt.co` | **50–52** | `dofollow` | 免费（需挂 Badge） | 需注册 · 需挂徽章 · Fast (days) | 挂标后自动 | DR 50+ 的 AI 工具收录站，挂页脚 Listed 徽章即可免费收录。 |
| ★★★★☆ | [**Grok Build Directory (formerly Cursor Directory)**](https://grok-build.directory/)<br>`grok-build.directory` | **~70+** | `dofollow` | 完全免费 | 需注册 · Instant | 可全自动 | 2026-12-20 实测：插件详情页 Homepage 锚点直链官网，无 `nofollow`。最适合 MCP Server、Agent 插件与开发者工具。 |
| ★★★★☆ | [**Insidr.ai**](https://www.insidr.ai/submit-tools/)<br>`insidr.ai` | **~60+** | 未知 | 完全免费 | 免注册直交 · Editorial review | 可全自动 | 2026-12-31 实测：免费提交表单，免注册、无需挂徽章；上线前需人工编辑审核。 |
| ★★★★☆ | [**llms-txt-hub (llmstxthub.com)**](https://github.com/thedaviddias/llms-txt-hub/pulls)<br>`llmstxthub.com` | **TBD (site) · GitHub 96** | `dofollow` | 完全免费 | 需注册 · Same-day to a few days | 可全自动 | 实测：PR 当天合并，llmstxthub.com 生成的详情页含 3 条仅 `rel="noopener noreferrer"` 的纯 `dofollow` 外链。前提是站点已发布 `/llms.txt`（顺带加成 GEO / AI 搜索）。 |
| ★★★★☆ | [**Startup Buffer**](https://startupbuffer.com/site/submit)<br>`startupbuffer.com` | **~55+** | 未知 | 完全免费 | 免注册直交 · Review queue | 可全自动 | 2026-12-31 实测：2015 年上线的老牌创业目录，免费提交表单，免注册、无需挂徽章。 |

---

## 二、可选补充与品牌背书（T2 梯队）

DR 30–50 中等权重目录、开发者生态（GitHub Awesome 列表、包管理器、扩展商店），以及 DR 90+ 但为 `nofollow` 的品牌档案 / 实体背书渠道（用于丰富外链多样性与建立品牌实体信任）。

| 推荐星级 | 平台 | 参考 DR | 链接属性 | 费用模式 | 提交要求与周期 | 自动化 | 实测评价与避坑备注 |
| :---: | --- | :---: | :---: | --- | --- | :---: | --- |
| ★★★☆☆ | [**Chrome Web Store**](https://chrome.google.com/webstore/devconsole)<br>`chromewebstore.google.com` | **99** | `ugc nofollow` | 完全免费 | 需注册 · 验证码/2FA · 1–7 days review | 需人工 | 如果有浏览器扩展：支持 / 隐私链接为 `ugc nofollow`；用发布者账号在 Google Search Console 验证域名可开通“官方网站”标识，品牌实体信号强。 |
| ★★★☆☆ | [**Gravatar Profile**](https://gravatar.com/profile)<br>`gravatar.com` | **~97** | `nofollow` | 完全免费 | 需注册 · 验证码/2FA · Instant | 需人工 | DR 97 级品牌档案页（外链偏 nofollow，主要做品牌实体信任与外链多样性），注册有「我不是机器人」校验。 |
| ★★★☆☆ | [**GitHub: BehiSecc/awesome-claude-skills**](https://github.com/BehiSecc/awesome-claude-skills/pulls)<br>`github.com` | **96** | `nofollow` | 完全免费 | 需注册 · Weeks | 可全自动 | Claude Agent Skills 列表（约 10.5k Star）。条目应指向包含真实 `SKILL.md` 的公开仓库。 |
| ★★★☆☆ | [**GitHub: eudk/awesome-ai-tools**](https://github.com/eudk/awesome-ai-tools/pulls)<br>`github.com` | **96** | `nofollow` | 完全免费 | 需注册 · Weeks | 可全自动 | 精选 AI 工具列表。贡献规范禁止在描述中写价格 / 免费额度，且分类内需按字母序插入。 |
| ★★★☆☆ | [**GitHub: ikaijua/Awesome-AITools**](https://github.com/ikaijua/Awesome-AITools/pulls)<br>`github.com` | **96** | `nofollow` | 完全免费 | 需注册 · Strict review (~7.5% external PR acceptance rate) | 可全自动 | 6,400+ Star 中英文 AI 工具库；GitHub README 为 nofollow，外部 PR 通过率仅 ~7.5%。实测：无冲突的干净 PR 约 12 天后（2026-12-22）被关闭未合并，仅作生态曝光加餐。 |
| ★★★☆☆ | [**GitHub: mahseema/awesome-ai-tools**](https://github.com/mahseema/awesome-ai-tools/pulls)<br>`github.com` | **96** | `nofollow` | 完全免费 | 需注册 · Weeks | 可全自动 | 热门 AI 工具列表（约 6.7k Star）。在正确分类下写一句精炼描述；PR 可能排队数周。 |
| ★★★☆☆ | [**GitHub: punkpeye/awesome-mcp-servers**](https://github.com/punkpeye/awesome-mcp-servers/pulls)<br>`github.com` | **96** | `nofollow` | 完全免费 | 需注册 · Weeks (large backlog) | 可全自动 | 最大的 MCP 列表（约 99k Star）。机器人检查要求先有 Glama 收录徽章、emoji 分类标签与合规命名，人工审核积压较长。 |
| ★★★☆☆ | [**GitHub: Sagargupta16/awesome-mcp-servers**](https://github.com/Sagargupta16/awesome-mcp-servers/pulls)<br>`github.com` | **96** | `nofollow` | 完全免费 | 需注册 · ~1 day | 可全自动 | 实测：MCP Server PR 约 1 天合并。GitHub README 出链为 `nofollow`，定位生态曝光。 |
| ★★★☆☆ | [**GitHub: TensorBlock/awesome-mcp-servers**](https://github.com/TensorBlock/awesome-mcp-servers/issues)<br>`github.com` | **96** | `nofollow` | 完全免费 | 需注册 · ~1 day | 可全自动 | 实测：提交 Issue 由维护者转为 PR 约 1 天合并，并同步展示到 tensorblock.co/mcp。 |
| ★★★☆☆ | [**GitHub: YSGStudyHards/Awesome-Tools**](https://github.com/YSGStudyHards/Awesome-Tools)<br>`github.com` | **96** | `ugc nofollow` | 完全免费 | 需注册 · Usually merged within days | 可全自动 | 2026-12-31 实测：1.2k+ Star，维护者几乎每日合并在线工具/中文工具类 PR，适合开发者与效率工具曝光。 |
| ★★★☆☆ | [**npm**](https://docs.npmjs.com/creating-and-publishing-unscoped-public-packages)<br>`npmjs.com` | **93** | 未知 | 完全免费 | 需注册 · 验证码/2FA · Instant | 可全自动 | 发布真正有用的包（SDK / CLI / MCP Server）并设置 `homepage` 与 `repository`，会自动镜像到 jsDelivr / unpkg / Socket / Snyk 带来额外实体提及；切忌发垃圾包。 |
| ★★★☆☆ | [**Trustpilot**](https://business.trustpilot.com/)<br>`business.trustpilot.com` | **93** | 未知 | 完全免费 | 需注册 · 验证码/2FA · Instant after domain-email verification | 需人工 | 品牌信任实体而非外链收割。商家注册需产品域名邮箱激活 + reCAPTCHA，先开通域名邮箱。 |
| ★★★☆☆ | [**About.me**](https://about.me/signup)<br>`about.me` | **90–92** | `nofollow` | 完全免费 | 需注册 · 验证码/2FA · Instant | 需人工 | DR 90+ 个人/品牌名片页，适合做新站品牌实体背书与外链比例平衡；注册需过验证码。 |
| ★★★☆☆ | [**Hashnode**](https://hashnode.com/)<br>`hashnode.com` | **87** | `ugc nofollow` | 完全免费 | 需注册 · Instant publish | 可全自动 | 高权重开发者博客，适合二次分发工程文章；出链为 `nofollow` / UGC，定位为品牌背书与引流，而非拉 DR。 |
| ★★★☆☆ | [**SourceForge**](https://sourceforge.net/software/vendors/new)<br>`sourceforge.net` | **87** | 未知 | 完全免费 | 需注册 · 验证码/2FA · Manual review | 需人工 | 与 Slashdot Software 同一基础设施；提交流程触发 Cloudflare 人机验证，仅能手动提交。 |
| ★★★☆☆ | [**Wellfound (formerly AngelList Talent)**](https://wellfound.com/recruit/signup)<br>`wellfound.com` | **86** | 未知 | 完全免费 | 需注册 · Instant after verification | 需人工 | 高权重创业公司主页；公司注册需使用产品域名的工作邮箱。 |
| ★★★☆☆ | [**Peerlist**](https://peerlist.io/)<br>`peerlist.io` | **77** | 未知 | 完全免费 | 需注册 · Instant | 需人工 | 开发者 / 创作者社区：项目页与个人主页都可链接到官网。出链属性仍在复核，适合作品牌资料多样性与 Launchpad 曝光。 |
| ★★★☆☆ | [**Webwiki**](https://www.webwiki.com/info/add-website.html)<br>`webwiki.com` | **77** | 未知 | 完全免费 | 验证码/2FA · Manual review | 需人工 | 老牌网站点评目录；添加网站页有 Cloudflare 校验，出链属性待上线后核验。 |
| ★★★☆☆ | [**FutureTools**](https://www.futuretools.io/submit-a-tool)<br>`futuretools.io` | **69** | `nofollow` | 完全免费 | 验证码/2FA · Curated (no guarantee) | 需人工 | Matt Wolfe 的高流量精选 AI 目录：免费、免登录、无徽章，仅提交时有验证码；`nofollow`，但入选后引流价值高。 |
| ★★★☆☆ | [**AIHuntList**](https://aihuntlist.com/)<br>`aihuntlist.com` | **36–60** | `dofollow` | 免费（需挂 Badge） | 需注册 · 需挂徽章 · Fast (days) | 挂标后自动 | 不同第三方库 DR 波动区间较大（常见 36–54），属于中梯队挂标互链站。 |
| ★★★☆☆ | [**AI Finder Plus**](https://aifinderplus.com/)<br>`aifinderplus.com` | **26–58** | `dofollow` | 免费（需挂 Badge） | 需注册 · 需挂徽章 · Fast (days) | 挂标后自动 | 站内标注 26–32、FrogDR 记录 58，口径差异大，适合作为中梯队补充提交。 |
| ★★★☆☆ | [**Firsto**](https://firsto.co/projects/submit)<br>`firsto.co` | **57** | `条件 dofollow` | 完全免费 | 需注册 · 验证码/2FA · Weekly launch cycle | 需人工 | 免费周榜发布，出链 `dofollow` / `nofollow` 混合。登录有 Cloudflare Turnstile 校验，仅能手动提交。 |
| ★★★☆☆ | [**iuu AI**](https://iuu.ai/)<br>`iuu.ai` | **46–50** | `dofollow` | 免费（需挂 Badge） | 需挂徽章 · 1–2 weeks | 挂标后自动 | DR 46–50 的中等稳定 AI 导航站，适合作为第二梯队补充。 |
| ★★★☆☆ | [**Next Launch**](https://nextlaunch.io/)<br>`nextlaunch.io` | **43–48** | `dofollow` | 免费（需挂 Badge） | 需注册 · 需挂徽章 · Fast (days) | 挂标后自动 | FrogDR 记录 DR 46，挂页脚 Powered-by 徽章可较快免费上线。 |
| ★★★☆☆ | [**ToolListed**](https://www.toollisted.com/)<br>`toollisted.com` | **~45** | `dofollow` | 免费（需挂 Badge） | 需注册 · 需挂徽章 · Fast (days) | 挂标后自动 | DomainRank 记录 DR 45（约 995 引荐域），部分免费工具分数偏低，属中梯队可选站。 |
| ★★★☆☆ | [**Shipyard HQ**](https://shipyardhq.dev/)<br>`shipyardhq.dev` | **36** | `dofollow` | 完全免费 | 需注册 · Instant | 可全自动 | 2026-12-28 实测：产品页 HTTP 200，`Visit website` 仅 `rel="noopener noreferrer"`，免费档即纯 `dofollow`、无需挂标；投入低、链接干净。 |
| ★★★☆☆ | [**LaunchSoar**](https://launchsoar.com/)<br>`launchsoar.com` | **~32** | `dofollow` | 免费（需挂 Badge） | 需注册 · 需挂徽章 · Fast (days) | 挂标后自动 | 偏创作者工具向的新目录站，DomainRank 记录约 DR 32。 |
| ★★★☆☆ | [**vibeapps.dev**](https://vibeapps.dev/submit)<br>`vibeapps.dev` | **31** | `dofollow` | 完全免费 | 需注册 · Instant | 需人工 | Convex 开源社区作品展示站，出链纯 `dofollow`。注意：Clerk SSO 回调（Google / GitHub）后会话可能无法同步到 /submit，建议用常规浏览器手动登录。 |
| ★★★☆☆ | [**Crunchbase**](https://www.crunchbase.com/add-new)<br>`crunchbase.com` | **83+** | 未知 | 完全免费 | 需注册 · 验证码/2FA · Manual review | 需人工 | 公司资料实体信号。`/add-new` 创建公司页对自动化有 Cloudflare WAF 拦截，需在常用浏览器手动创建。 |
| ★★★☆☆ | [**F6S**](https://www.f6s.com/)<br>`f6s.com` | **80+** | 未知 | 完全免费 | 需注册 · Manual review | 需人工 | 创业公司资料平台；仅支持邮箱 + 密码注册（无 OAuth），可手动建一份资料补充实体覆盖。 |
| ★★★☆☆ | [**GoodAITools**](https://goodaitools.com/)<br>`goodaitools.com` | **TBD** | `dofollow` | 完全免费 | 需注册 · 验证码/2FA · 1–3 weeks | 需人工 | 细分 AI 目录，带人机验证，优先级排在 DR 70+ 主力站之后。 |

---

## 三、低性价比与实测避坑区（单向导权 / 低权 / 404）

> **重要避坑提示**：官网首页页脚不要无脑堆几十个低权目录 Badge！遇到**详情页已 404**、**要求你挂 `dofollow` 徽章却回给你 `nofollow`**、或 **DR < 20** 的站点，应及时清理，避免首页权重白白流失。

| 推荐星级 | 平台 | 参考 DR | 链接属性 | 费用模式 | 提交要求与周期 | 自动化 | 实测评价与避坑备注 |
| :---: | --- | :---: | :---: | --- | --- | :---: | --- |
| ★★☆☆☆ | [**GitHub: marcelscruz/dev-resources**](https://github.com/marcelscruz/dev-resources/pulls)<br>`github.com` | **96** | `nofollow` | 完全免费 | 需注册 · Bot review | 可全自动 | 严格只收纯开发者编程资源（devresourc.es），自动审核机器人会关闭消费级 SaaS 与子功能类 PR；超范围不要提。 |
| ★★☆☆☆ | [**GitHub: travisvn/awesome-claude-skills**](https://github.com/travisvn/awesome-claude-skills/pulls)<br>`github.com` | **96** | `nofollow` | 完全免费 | 需注册 · Strict review | 需人工 | 贡献规范极严：<10 Star 的仓库自动关闭、不收 SaaS 类 skill、禁止 AI 辅助 PR。 |
| ★★☆☆☆ | [**StackShare**](https://stackshare.io/)<br>`stackshare.io` | **79** | 未知 | 完全免费 | 需注册 · Manual review | 需人工 | 避坑：`/submit` 其实是名为 @submit 的用户主页；真实入口“List a Tool”仅支持 GitHub 登录且偏研发技术栈，仅开发者工具值得提交。 |
| ★★☆☆☆ | [**Siteefy**](https://siteefy.com/submit-tool)<br>`siteefy.com` | **77** | `条件 dofollow` | 免费排队 / 付费加速 | 需注册 · Free path ~25 min of Q&A | 需人工 | 避坑：$39 即时发布仍为 `nofollow`，`dofollow` 需 $199/年 Boost；免费通道要答 10 个社区问题（约 25 分钟）且依旧 `nofollow`。 |
| ★★☆☆☆ | [**AIHeron (智鹭 AI 导航)**](https://www.aiheron.com/)<br>`aiheron.com` | **53–57** | `dofollow` | 免费（需挂 Badge） | 需挂徽章 · 1 week | 挂标后自动 | 2026-12-29 实测：提交并挂互链 16 天后站内搜索仍 0 收录；确认能稳定上线前不建议占用页脚徽章位。 |
| ★★☆☆☆ | [**AI Jet**](https://aijet.cc/)<br>`aijet.cc` | **31–56** | `nofollow` | 免费（需挂 Badge） | 需注册 · 需挂徽章 · Fast (days) | 挂标后自动 | ⚠️ 避坑提醒：2026-12-13 源码实测 /item/videonote 给的是 rel='nofollow'，却要求你页脚挂回链，属于单向导权，不推荐优先提交。 |
| ★★☆☆☆ | [**LaunchBoosts**](https://launchboosts.com/)<br>`launchboosts.com` | **43** | `nofollow` | 完全免费 | 需注册 · Hours (review) | 可全自动 | 免费档 `nofollow`、无需挂标（Google OAuth 登录）。可作快速曝光，别指望拉 DR。 |
| ★★☆☆☆ | [**resource.fyi**](https://resource.fyi/account/submit)<br>`resource.fyi` | **31** | `nofollow` | 免费排队 / 付费加速 | 需注册 · ~44-day free queue | 需人工 | 免费档 `nofollow`，排队约 44 天且需完成社区互评。2026-12 实测：表单全部填完后前端提交按钮仍为禁用状态（bug）。 |
| ★★☆☆☆ | [**ToolifyNav**](https://toolifynav.com/)<br>`toolifynav.com` | **~31** | `ugc nofollow` | 免费（需挂 Badge） | 需注册 · 需挂徽章 · Fast (days) | 挂标后自动 | ⚠️ 避坑提醒：2026-12-13 源码实测 /item/videonote 输出 rel='ugc nofollow' 且 DR 仅 ~31，用首页页脚位换取性价比很低。 |
| ★★☆☆☆ | [**Pikkai**](https://pikkai.com/)<br>`pikkai.com` | **21–30** | `dofollow` | 免费（需挂 Badge） | 需注册 · 需挂徽章 · Fast (days) | 挂标后自动 | DR 仅 21–30 却需占首页页脚徽章位，仅适合 DR 0 冷启动初期过渡，后期建议精简。 |
| ★★☆☆☆ | [**AISO Tools**](https://aisotools.com/)<br>`aisotools.com` | **28** | `nofollow` | 完全免费 | 免注册直交 · Instant publish | 可全自动 | 免注册即时免费上线；出链为 `rel="nofollow noopener"`，定位 AI 搜索可见度而非权重传递。 |
| ★★☆☆☆ | [**Shipstry**](https://shipstry.com/)<br>`shipstry.com` | **~14** | `dofollow` | 免费（需挂 Badge） | 需注册 · 需挂徽章 · Fast (days) | 挂标后自动 | 2026 年新上线小目录（DR ~14），拉升权重作用极小，不建议占用宝贵的官网页脚徽章位。 |
| ★★☆☆☆ | [**AIToolsClub**](https://aitoolsclub.com/)<br>`aitoolsclub.com` | **TBD** | 未知 | 完全免费 | 需注册 · Review queue | 需人工 | 2026-12-31 实测：免费提交，但仅接受公司域名邮箱，Gmail / Outlook / Yahoo 等邮箱会被拒绝。 |
| ★★☆☆☆ | [**directory.llmstxt.cloud**](https://directory.llmstxt.cloud/)<br>`llmstxt.cloud` | **TBD** | 未知 | 完全免费 | 验证码/2FA · Manual | 需人工 | 免费 llms.txt 目录；提交页有 Cloudflare Turnstile 人机校验，仅能手动提交。 |
| ★★☆☆☆ | [**OpenHunts**](https://openhunts.com/)<br>`openhunts.com` | **TBD** | 未知 | 免费排队 / 付费加速 | 需注册 · ~60 weeks free queue | 需人工 | 2026-12-24 实测：免费发布队列约 60 周（排到 2028 年），不付费加速的话直接跳过。 |
| ★★☆☆☆ | [**SaaS Directory**](https://saasdirectory.dev/)<br>`saasdirectory.dev` | **Unranked / New** | `dofollow` | 免费（需挂 Badge） | 需注册 · 需挂徽章 · Fast (days) | 挂标后自动 | 较新的小型目录站，暂无稳定公开 DR 基准，优先级低。 |
| ★★☆☆☆ | [**ToolPilot.ai**](https://www.toolpilot.ai/)<br>`toolpilot.ai` | **TBD** | 未知 | 免费（需挂 Badge） | 需挂徽章 · Review after badge check | 挂标后自动 | 2026-12-31 实测：免费档现强制要求在站点挂反向链接徽章才会审核，仅在接受互链时考虑。 |
| ★☆☆☆☆ | [**GitHub: appcypher/awesome-mcp-servers**](https://github.com/appcypher/awesome-mcp-servers)<br>`github.com` | **96** | `nofollow` | 完全免费 | 需注册 · Archived | 需人工 | 2026-12-20 实测：仓库已归档（只读），无法再提交 PR。 |
| ★☆☆☆☆ | [**GitHub: ComposioHQ/awesome-claude-skills**](https://github.com/ComposioHQ/awesome-claude-skills)<br>`github.com` | **96** | `nofollow` | 完全免费 | 需注册 · Closed to outside PRs | 需人工 | 2026-12-26 实测：自 2026-10 起限制外部创建 PR（无权限），暂不可提交。 |
| ★☆☆☆☆ | [**GitHub: steven2358/awesome-generative-ai**](https://github.com/steven2358/awesome-generative-ai)<br>`github.com` | **96** | `ugc nofollow` | 完全免费 | 需注册 · 禁 AI 提交 · Manual PRs only | 需人工 | 2026-12-31 实测：自 2026-11-20 起维护者禁止自动化/机器人生成的 PR，仅考虑人工撰写的 PR。 |
| ★☆☆☆☆ | [**IndexOf.AI**](https://indexof.ai/)<br>`indexof.ai` | **30–48** | 未知 | 免费（需挂 Badge） | 需注册 · 需挂徽章 · Unreliable / listing dropped | 挂标后自动 | 🚨 避坑预警：2026-12-13 实测已提交的 /tool/videonote 返回 HTTP 404（页面失效/被删），切勿盲挂页脚回链白白导权。 |
| ★☆☆☆☆ | [**make.rs**](https://make.rs/)<br>`make.rs` | **40** | `ugc nofollow` | 完全免费 | 需注册 · Registrations paused | 需人工 | 2026-12-28 实测：注册页提示“新注册暂停”，且站内出链本就是 `ugc nofollow`。 |
| ★☆☆☆☆ | [**NewName.ai**](https://newname.ai/)<br>`newname.ai` | **3–4** | `dofollow` | 免费（需挂 Badge） | 需注册 · 需挂徽章 · Fast | 挂标后自动 | DR 仅 3–4 却要求在官网挂回链徽章，对拉升权重几乎零收益且净流出权重，不建议提交。 |
| ★☆☆☆☆ | [**DevHunt**](https://devhunt.org/)<br>`devhunt.org` | **TBD** | `nofollow` | 免费排队 / 付费加速 | 需注册 · Free queue → 2031 | 需人工 | 避坑（2026-12-24）：免费队列已排到 2031 年且免费档为 `nofollow`；`dofollow` 需付费 $49。 |
| ★☆☆☆☆ | [**Flux AI Pro**](https://fluxai.pro/)<br>`fluxai.pro` | **Unranked / Low** | `dofollow` | 免费（需挂 Badge） | 需挂徽章 · Direct exchange | 需人工 | 非公开高权目录，偏小站互链，对 DR 拉升作用微弱，不推荐新站泛交。 |
| ★☆☆☆☆ | [**Futurepedia**](https://www.futurepedia.io/submit-tool)<br>`futurepedia.io` | **TBD** | 未知 | 完全免费 | 免注册直交 · Submit page 404 | 需人工 | 2026-12-31 实测：公开的 `/submit-tool` 页面自 2026-12 起返回 404，暂无可用提交入口。 |
| ★☆☆☆☆ | [**llmstxt.site**](https://llmstxt.site/)<br>`llmstxt.site` | **TBD** | 未知 | 完全免费 | 免注册直交 · Broken | 需人工 | 2026-12-26 实测：提交接口返回“后端配额超限”错误，无法提交。 |
| ★☆☆☆☆ | [**PulseMCP**](https://www.pulsemcp.com/submit)<br>`pulsemcp.com` | **TBD** | 未知 | 完全免费 | 免注册直交 · Paused | 需人工 | 2026-12-20 实测：手动提交自 2026-09 起暂停，恢复前不要投入时间。 |
| ★☆☆☆☆ | [**Smithery**](https://smithery.ai/)<br>`smithery.ai` | **TBD** | 未知 | 完全免费 | 需注册 · Discontinued | 需人工 | 2026-12-20 实测：已停止服务——MCP Proxy 于 10 月 31 日关停并入 Arcade，请从 MCP 提交清单中移除。 |

---

## 四、实测已转为付费墙的站点

以下平台在许多过时的「免费外链清单」里仍被标为免费，但已于 **`2026-12-10` – `2026-12-29` 实测确认强制收费或跳转付费订阅墙**，集中列于此帮你省去逐个注册踩坑的时间。

| 推荐星级 | 平台 | 参考 DR | 链接属性 | 费用模式 | 提交要求与周期 | 自动化 | 实测评价与避坑备注 |
| :---: | --- | :---: | :---: | --- | --- | :---: | --- |
| ★★☆☆☆ | [**Tap4 AI**](https://tap4.ai/submit)<br>`tap4.ai` | **61–72** | `dofollow` | 强制付费 | 需注册 · 需挂徽章 · 1–2 weeks | 跳过（付费） | 2026-12-13 实测：主动提交已仅剩 $10（4000 credits）付费通道，无免费互链提交入口。 |
| ★★☆☆☆ | [**AI With Me**](https://aiwith.me/submit)<br>`aiwith.me` | **55–68** | `dofollow` | 强制付费 | 需挂徽章 · 1–2 weeks | 跳过（付费） | 2026-12-13 实测：提交页仅剩付费选项（单次 $26.9 或包月 $39.9），已转付费墙。 |
| ★★☆☆☆ | [**OpenTools.ai**](https://opentools.ai/friends/launch-tool)<br>`opentools.ai` | **55–68** | `dofollow` | 强制付费 | 需注册 · Paid subscription | 跳过（付费） | 2026-12-31 复测：提交仍需付费订阅，从免费清单剔除。 |
| ★★☆☆☆ | [**AITools.inc**](https://aitools.inc/)<br>`aitools.inc` | **66** | 未知 | 强制付费 | 需注册 · 24–48h after payment | 跳过（付费） | 2026-12-29 实测：已转纯付费，Stripe 一次性 $129，无免费入口。 |
| ★★☆☆☆ | [**MicroLaunch**](https://microlaunch.net/submit)<br>`microlaunch.net` | **~65** | `dofollow` | 强制付费 | 需注册 · Paid launch | 跳过（付费） | 2026-12-24 复测：仍仅有付费发布套餐，提交入口依旧跳转 /premium#pricing。 |
| ★★☆☆☆ | [**Neeed Directory**](https://neeed.directory/)<br>`neeed.directory` | **45–60** | `dofollow` | 强制付费 | 需注册 · Paid review | 跳过（付费） | 2026-12-10 实测已转为付费提交。 |
| ★★☆☆☆ | [**Easy With AI**](https://easywithai.com/submit-tool/)<br>`easywithai.com` | **~58** | `dofollow` | 强制付费 | 免注册直交 · Paid review | 跳过（付费） | 2026-12-31 复测：提交仍强制收费 $125，无免费通道，相对 DR 70+ 免费目录性价比极低。 |
| ★★☆☆☆ | [**AI Tool Net**](https://www.aitoolnet.com/)<br>`aitoolnet.com` | **~57** | `dofollow` | 强制付费 | 需注册 · Paid review | 跳过（付费） | 不少旧外链清单仍标免费，但 2026-12-10 实测已转强制付费。 |
| ★★☆☆☆ | [**Launching Next**](https://www.launchingnext.com/submit/)<br>`launchingnext.com` | **55–57** | `dofollow` | 强制付费 | 验证码/2FA · Paid review / long free backlog | 跳过（付费） | 2026-12-24 复测：付费加速为主，提交页还加了 Cloudflare Turnstile 人机校验；从免费池排除。 |
| ★★☆☆☆ | [**AIxploria**](https://www.aixploria.com/)<br>`aixploria.com` | **TBD** | 未知 | 强制付费 | 免注册直交 · Paid review | 跳过（付费） | 2026-12-31 实测：仅付费（$99 / $299），从免费清单剔除。 |
| ★★☆☆☆ | [**BetaList**](https://betalist.com/submit)<br>`betalist.com` | **TBD** | 未知 | 强制付费 | 需注册 · Paid review / long free backlog | 跳过（付费） | 2026-12-24 实测：无可用免费通道，仅付费发布审核；免费积压基本不可用。 |
| ★★☆☆☆ | [**MCP Market**](https://mcpmarket.com/submit)<br>`mcpmarket.com` | **TBD** | 未知 | 强制付费 | 需注册 · Paid listing | 跳过（付费） | 2026-12-20 实测：仅付费提交（$29 一次性），无免费档。 |
| ★★☆☆☆ | [**MCP.so**](https://mcp.so/submit)<br>`mcp.so` | **TBD** | 未知 | 强制付费 | 需注册 · Paid listing | 跳过（付费） | 2026-12-20 实测：仅付费提交（$69 / $99），尽管常被列入“免费 MCP 目录”。 |
| ★★☆☆☆ | [**ToolAI.io**](https://toolai.io/)<br>`toolai.io` | **TBD** | 未知 | 强制付费 | 免注册直交 · Paid review | 跳过（付费） | 2026-12-31 实测：仅付费，一次性收费 $49，不建议提交。 |
| ★★☆☆☆ | [**ToolDirectory.AI**](https://www.tooldirectory.ai/)<br>`tooldirectory.ai` | **TBD** | 未知 | 强制付费 | 免注册直交 · Paid review | 跳过（付费） | 2026-12-31 实测：提交需支付 $9.99，无免费通道，不建议提交。 |
| ★★☆☆☆ | [**TopAI.tools**](https://topai.tools/submit)<br>`topai.tools` | **TBD** | 未知 | 强制付费 | 免注册直交 · Paid review | 跳过（付费） | 2026-12-31 实测：仅支持付费提交（$47 Fast Track / $229 Featured），从免费清单剔除。 |
| ★☆☆☆☆ | [**That AI Collection**](https://www.thataicollection.com/)<br>`thataicollection.com` | **TBD** | `dofollow` | 强制付费 | 免注册直交 · Paid review | 跳过（付费） | 2026-12-31 复测：官网收录强制一次性收费 $25，配套 GitHub 仓库 `ai-collection` 关闭外部 PR，无免费通道，不建议提交。 |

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
