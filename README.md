# Awesome Indie Backlinks — SEO Directory Master List & ROI Ratings

[English](./README.md) | [简体中文](./README-CN.md) | [Scoring Rubric](./docs/scoring-rubric.md) | [Structured JSON](./data/directories.json) | [Project Tracker Template](./templates/project-backlink-tracker-template.md)

A battle-tested, real-world curated repository of **SEO backlink directories, indie launchpads, AI catalogs, and open-source lists** for indie hackers and SaaS founders.

Unlike bloated 500-link spreadsheets full of dead domains and hidden paywalls, every entry here records:
- **Verified Ahrefs DR range** (noting DR3 vs DR4 traffic-weighted variance)
- **Actual link attribute** (`dofollow`, `nofollow`, `ugc nofollow` verified from live HTML where possible)
- **Real submission friction** (signup, footer badge requirement, CAPTCHA/2FA, "No AI submission" rules, queue times)
- **5-Star ROI Rating** balancing **SEO/Traffic Benefit (60%)** vs **Submission Cost & Friction (40%)**

> **Last updated**: `2026-12-30` · **Total audited platforms**: **99** (`★★★★★` 14 · `★★★★☆` 17 · `★★★☆☆` 30 · `★★☆☆☆` 27 · `★☆☆☆☆` 11)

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

| Rating | Platform | DR | Link | Pricing | Submission Requirements | Mode | Notes |
| :---: | --- | :---: | :---: | --- | --- | :---: | --- |
| ★★★★★ | [**Dev.to**](https://dev.to/new)<br>`dev.to` | **91** | `dofollow` | Free | Signup · Instant publish | Bot auto | Field-tested 2026-12-24 on two articles: in-body contextual links carry only `rel="noopener noreferrer"` — pure `dofollow`, zero badge. Write genuine engineering write-ups, not ads. |
| ★★★★★ | [**Product Hunt**](https://www.producthunt.com/posts/new)<br>`producthunt.com` | **90–91** | `dofollow*` | Free | Signup · CAPTCHA/2FA · Schedule exact launch day (PT) | Manual | Gold standard launchpad for initial users, brand searches, and downstream scraper backlinks. Needs real founder account and launch prep. |
| ★★★★★ | [**Slashdot Software**](https://slashdot.org/software/vendors/new)<br>`slashdot.org` | **90** | `dofollow` | Free | Signup · CAPTCHA/2FA · Manual review | Manual | DR 90 free `dofollow` software listing (shares infrastructure with SourceForge). Vendor signup is behind a Cloudflare check — founder must submit manually. |
| ★★★★★ | [**Twelve.tools**](https://twelve.tools/)<br>`twelve.tools` | **86** | `dofollow` | Free (Badge) | Signup · Footer Badge · Days (badge check) | Badge + Bot | Field-tested 2026-12-26: live detail page carries 3 links with only `rel="noopener"` — pure `dofollow`. Curated daily tools directory; add the official light badge to your footer first. |
| ★★★★★ | [**Fazier**](https://fazier.com/submit)<br>`fazier.com` | **80–85** | `dofollow` | Free (Badge) | Signup · Footer Badge · 3–5 weeks scheduled launch | Badge + Bot | Verified live: leave 3 genuine product comments to unlock Verify Badge, then pick a free launch date for a high-DR dofollow listing. |
| ★★★★★ | [**AlternativeTo**](https://alternativeto.net/manage-apps/)<br>`alternativeto.net` | **82** | `dofollow` | Free | Signup · CAPTCHA/2FA · 1–4 weeks moderation queue | Manual | Huge organic search traffic for '[competitor] alternatives' queries. Requires CAPTCHA login and linking relevant competitor products. |
| ★★★★★ | [**Dang.ai**](https://dang.ai/submit)<br>`dang.ai` | **80–82** | `dofollow` | Free (Badge) | Signup · Footer Badge · 3–4 weeks free queue | Badge + Bot | Verified live: add footer badge first, automated badge check passes immediately, enters ~3-4 week free dofollow queue. |
| ★★★★★ | [**Findly.tools**](https://findly.tools/)<br>`findly.tools` | **82** | `dofollow` | Free (Badge) | Signup · Footer Badge · ~1 week (auto-publishes after badge re-verification) | Badge + Bot | Field-tested 2026-12-29: DR 82. Free tier grants 1 `dofollow` link once the official badge is detected on your homepage (purge CDN cache after deploying it); $29 one-time removes the badge requirement. |
| ★★★★★ | [**Uneed**](https://www.uneed.best/submit-a-tool)<br>`uneed.best` | **73–77** | `dofollow*` | Free queue / Paid fast | Signup · Several weeks free queue | Manual | DR 77 indie launchpad (Google OAuth works). Verified 2026-12-14: free line waits months, needs launch-day upvote score >=10 to stay published (otherwise permanently removed from free line) and >=20 for dofollow; some products are ineligible for free line. |
| ★★★★★ | [**TinyLaunch**](https://www.tinylaunch.com/)<br>`tinylaunch.com` | **72–75** | `dofollow*` | Free (Badge) | Signup · Footer Badge · 1–3 weeks free queue | Badge + Bot | High-DR indie launch board (Google OAuth works smoothly). Verified 2026-12-13: free tier allows 1 active free launch per account at a time and requires badge + Top 3 ranking for dofollow. |
| ★★★★★ | [**TinyShelf**](https://www.tinyshelf.co/)<br>`tinyshelf.co` | **75** | `dofollow` | Free (Badge) | Signup · Footer Badge · Instant AI review | Badge + Bot | Sister directory promoted by TinyLaunch (DR 75). Offers AI autofill, instant review, and a free dofollow backlink when embedding the TinyShelf badge. |
| ★★★★★ | [**CodeHype**](https://www.codehype.ai/submit)<br>`codehype.ai` | **74** | `dofollow` | Free (Badge) | Signup · Footer Badge · Free queue (~5 months) / Plus $15 | Badge + Bot | DR 74 launch platform (Google OAuth works). Verified 2026-12-14: requires embedding the per-product official SVG badge to unlock free dofollow launch; free queue currently schedules ~5 months out. |
| ★★★★★ | [**BetterLaunch**](https://betterlaunch.app/)<br>`betterlaunch.app` | **~70** | `dofollow*` | Free (Badge) | Signup · Footer Badge · Fast (days) | Badge + Bot | Fast submission with dedicated /p/<slug> page. Verified 2026-12-13: free tier now requires verified DR >= 10, caps at 3 free products/account, and only grants dofollow if Top 3 in launch week. |
| ★★★★★ | [**Codeberg**](https://codeberg.org/repo/create)<br>`codeberg.org` | **78+** | `dofollow` | Free | Signup · Instant | Bot auto | Nonprofit FOSS Git forge with almost zero spam. Mirror an open-source repo (SDK, CLI, MCP server) and set its Website field — field-tested pure `dofollow`, zero badge. |
| ★★★★☆ | [**Show HN (Hacker News)**](https://news.ycombinator.com/submit)<br>`news.ycombinator.com` | **92** | `dofollow*` | Free | Signup · No AI Bots · Instant (must earn upvotes) | Manual | Massive developer traffic & natural blog backlinks if it resonates. Requires genuine technical story; zero promotional fluff. |
| ★★★★☆ | [**SaaSHub**](https://www.saashub.com/services/submit)<br>`saashub.com` | **83** | `dofollow*` | Free | Signup · No AI Bots · 1–2 weeks (indexed by Ahrefs ~1 week after going live) | Manual | Reality check 2026-12: free listing goes live as `nofollow` by default. Claim the product page with an email on your own domain to unlock `dofollow`. Explicitly forbids AI-agent submission — submit manually as the founder. |
| ★★★★☆ | [**Glama MCP Registry**](https://glama.ai/mcp/servers)<br>`glama.ai` | **82** | `ugc nofollow` | Free | Signup · 1–3 days indexing | Bot auto | Huge MCP server index (`ugc nofollow`). Add a `Dockerfile` + `glama.json` to reach an A-grade quality score — a Glama listing is a hard prerequisite for the 99k-star punkpeye/awesome-mcp-servers list. |
| ★★★★☆ | [**Indie Hackers**](https://www.indiehackers.com/products)<br>`indiehackers.com` | **80–81** | `nofollow` | Free | Signup · CAPTCHA/2FA · Instant | Manual | Strong brand entity signal + indie founder community exposure. Login via Google OAuth 2FA. |
| ★★★★☆ | [**Startup Fast**](https://startupfa.st/)<br>`startupfa.st` | **56–74** | `dofollow*` | Free (Badge) | Signup · Footer Badge · Fast (days) | Badge + Bot | High-DR launch board, but verified 2026-12-13 that free tier requires displaying their badge AND ranking Top 3 on launch day for a dofollow backlink. |
| ★★★★☆ | [**mcpservers.org**](https://mcpservers.org/submit)<br>`mcpservers.org` | **73** | unknown | Free | Open Form · ~4 days review | Bot auto | Free MCP server directory; listing went live ~4 days after submission and links were picked up by Ahrefs within a day. Link attribute audit pending. |
| ★★★★☆ | [**PeerPush**](https://peerpush.com/submit)<br>`peerpush.com` | **72** | `dofollow` | Free | Signup · CAPTCHA/2FA · Free queue | Manual | Free `dofollow` launch listing; entering your URL triggers a human security check, so the founder must submit manually. |
| ★★★★☆ | [**SaaSFame**](https://saasfame.com/)<br>`saasfame.com` | **~72** | `dofollow` | Free (Badge) | Signup · Footer Badge · Up to 180-day free review queue | Manual | DR 72 SaaS directory (Google OAuth). Re-verified 2026-12-29: the free plan runs a live Ahrefs DR >= 10 check before you can submit, verifies a permanent footer badge (removing it gets you delisted), and reviews within up to 180 days. Brand-new domains (DR < 10) cannot use the free tier. |
| ★★★★☆ | [**SideProjectors**](https://www.sideprojectors.com/)<br>`sideprojectors.com` | **50–72** | `dofollow` | Free | Signup · ~4 days manual review | Bot auto | Correction 2026-12-28: free project listing works (earlier 'paid-only' result was a pricing-page false positive). Live project page returns HTTP 200 with a pure `dofollow` outbound link; zero badge. Long-running (since 2013), spam-free indie showcase. |
| ★★★★☆ | [**PitchWall (formerly BetaPage)**](https://pitchwall.co/submit)<br>`pitchwall.co` | **70** | `dofollow` | Free | Signup · CAPTCHA/2FA · 30+ days free queue | Manual | BetaPage rebranded to PitchWall (pitchwall.co/submit). Verified 2026-12-13: Free Launch gives a DR 70 dofollow backlink with 30+ day review wait; OAuth login only (GitHub/Google/Microsoft/Discord). |
| ★★★★☆ | [**SeeWhatNewAI**](https://www.seewhatnewai.com/)<br>`seewhatnewai.com` | **61–63** | `dofollow` | Free (Badge) | Signup · Footer Badge · Fast (days) | Badge + Bot | Solid DR 61-63 AI directory with straightforward badge-based free submission. |
| ★★★★☆ | [**Startup Ranking**](https://www.startupranking.com/startup/create/url-validation)<br>`startupranking.com` | **62** | `dofollow` | Free | Signup · CAPTCHA/2FA · Manual review | Manual | Free `dofollow` startup profile; the URL-validation step is behind a Cloudflare check — submit manually. |
| ★★★★☆ | [**FWFW**](https://fwfw.app/)<br>`fwfw.app` | **52–55** | `dofollow` | Free (Badge) | Signup · Footer Badge · Fast (days) | Badge + Bot | Live HTML verified: /item/<slug> renders 3 clean dofollow links with no nofollow attribute. |
| ★★★★☆ | [**AgentWork.Tools**](https://agentwork.tools/)<br>`agentwork.tools` | **~53** | `dofollow` | Free (Badge) | Signup · Footer Badge · Fast (days) | Badge + Bot | Focused AI tools directory with ~DR 53; accepts clean text badge in footer. |
| ★★★★☆ | [**AIToolHunt**](https://aitoolhunt.co/)<br>`aitoolhunt.co` | **50–52** | `dofollow` | Free (Badge) | Signup · Footer Badge · Fast (days) | Badge + Bot | DR 50+ AI tool listing site with straightforward badge verification. |
| ★★★★☆ | [**Grok Build Directory (formerly Cursor Directory)**](https://grok-build.directory/)<br>`grok-build.directory` | **~70+** | `dofollow` | Free | Signup · Instant | Bot auto | Field-tested 2026-12-20: plugin page homepage anchor links straight to your site with no `nofollow`. Best fit for MCP servers, agent plugins and dev tools. |
| ★★★★☆ | [**llms-txt-hub (llmstxthub.com)**](https://github.com/thedaviddias/llms-txt-hub/pulls)<br>`llmstxthub.com` | **TBD (site) · GitHub 96** | `dofollow` | Free | Signup · Same-day to a few days | Bot auto | Field-tested: PR merged the same day; the generated llmstxthub.com detail page carries 3 links with only `rel="noopener noreferrer"` — pure `dofollow`. Requires your site to publish `/llms.txt` (bonus GEO / AI-search signal). |

---

## 2. Optional & Brand Citation Tier (T2)

Useful secondary directories (DR 30–50), developer ecosystems (GitHub awesome lists, package registries, extension stores) and high-DR `nofollow` brand/entity citations for link-profile diversity.

| Rating | Platform | DR | Link | Pricing | Submission Requirements | Mode | Notes |
| :---: | --- | :---: | :---: | --- | --- | :---: | --- |
| ★★★☆☆ | [**Chrome Web Store**](https://chrome.google.com/webstore/devconsole)<br>`chromewebstore.google.com` | **99** | `ugc nofollow` | Free | Signup · CAPTCHA/2FA · 1–7 days review | Manual | If you ship a browser extension: support & privacy links are `ugc nofollow`. Verify your domain in Google Search Console with the publisher account to unlock the 'Official website' badge. Big brand / entity signal. |
| ★★★☆☆ | [**Gravatar Profile**](https://gravatar.com/profile)<br>`gravatar.com` | **~97** | `nofollow` | Free | Signup · CAPTCHA/2FA · Instant | Manual | DR 97 brand entity profile (nofollow/UGC, good for brand trust & link diversity). Blocked by CAPTCHA on signup. |
| ★★★☆☆ | [**GitHub: BehiSecc/awesome-claude-skills**](https://github.com/BehiSecc/awesome-claude-skills/pulls)<br>`github.com` | **96** | `nofollow` | Free | Signup · Weeks | Bot auto | Claude Agent Skills list (~10.5k stars). Point the entry at a public repo containing a real `SKILL.md`. |
| ★★★☆☆ | [**GitHub: eudk/awesome-ai-tools**](https://github.com/eudk/awesome-ai-tools/pulls)<br>`github.com` | **96** | `nofollow` | Free | Signup · Weeks | Bot auto | Curated AI tools list. Contribution rules forbid pricing / free-quota claims in descriptions and require alphabetical order within a section. |
| ★★★☆☆ | [**GitHub: ikaijua/Awesome-AITools**](https://github.com/ikaijua/Awesome-AITools/pulls)<br>`github.com` | **96** | `nofollow` | Free | Signup · Strict review (~7.5% external PR acceptance rate) | Bot auto | 6.4k+ stars bilingual AI list, but GitHub README links are nofollow and the maintainer rejects >92% of external PRs. Field test: a clean, conflict-free PR was closed unmerged after ~12 days (2026-12-22). |
| ★★★☆☆ | [**GitHub: mahseema/awesome-ai-tools**](https://github.com/mahseema/awesome-ai-tools/pulls)<br>`github.com` | **96** | `nofollow` | Free | Signup · Weeks | Bot auto | Popular AI tools list (~6.7k stars). One concise line in the right category; pending PRs can sit for weeks. |
| ★★★☆☆ | [**GitHub: punkpeye/awesome-mcp-servers**](https://github.com/punkpeye/awesome-mcp-servers/pulls)<br>`github.com` | **96** | `nofollow` | Free | Signup · Weeks (large backlog) | Bot auto | The largest MCP list (~99k stars). A bot check requires a Glama listing badge, an emoji category tag and a valid name before review; expect a long review backlog. |
| ★★★☆☆ | [**GitHub: Sagargupta16/awesome-mcp-servers**](https://github.com/Sagargupta16/awesome-mcp-servers/pulls)<br>`github.com` | **96** | `nofollow` | Free | Signup · ~1 day | Bot auto | Field-tested: MCP server PR merged within ~1 day. GitHub README links are `nofollow` — ecosystem exposure. |
| ★★★☆☆ | [**GitHub: TensorBlock/awesome-mcp-servers**](https://github.com/TensorBlock/awesome-mcp-servers/issues)<br>`github.com` | **96** | `nofollow` | Free | Signup · ~1 day | Bot auto | Field-tested: submission issue was converted to a PR and merged in ~1 day; the entry also syndicates to tensorblock.co/mcp. |
| ★★★☆☆ | [**npm**](https://docs.npmjs.com/creating-and-publishing-unscoped-public-packages)<br>`npmjs.com` | **93** | unknown | Free | Signup · CAPTCHA/2FA · Instant | Bot auto | Publish a genuinely useful package (SDK, CLI, MCP server) with `homepage` and `repository` set; it is auto-mirrored to jsDelivr / unpkg / Socket / Snyk for extra entity mentions. Don't publish spam packages. |
| ★★★☆☆ | [**Trustpilot**](https://business.trustpilot.com/)<br>`business.trustpilot.com` | **93** | unknown | Free | Signup · CAPTCHA/2FA · Instant after domain-email verification | Manual | Brand trust entity rather than a link play. Business signup requires an email on your product domain plus reCAPTCHA — set up domain email first. |
| ★★★☆☆ | [**About.me**](https://about.me/signup)<br>`about.me` | **90–92** | `nofollow` | Free | Signup · CAPTCHA/2FA · Instant | Manual | High-authority profile citation page for founder/brand trust; CAPTCHA during signup. |
| ★★★☆☆ | [**Hashnode**](https://hashnode.com/)<br>`hashnode.com` | **87** | `ugc nofollow` | Free | Signup · Instant publish | Bot auto | High-DR developer blog for repurposing engineering write-ups; outbound links are `nofollow`/UGC, so treat it as brand citation & referral traffic rather than DR lift. |
| ★★★☆☆ | [**SourceForge**](https://sourceforge.net/software/vendors/new)<br>`sourceforge.net` | **87** | unknown | Free | Signup · CAPTCHA/2FA · Manual review | Manual | Same infrastructure as Slashdot Software; submission triggers a Cloudflare human check — manual only. |
| ★★★☆☆ | [**Wellfound (formerly AngelList Talent)**](https://wellfound.com/recruit/signup)<br>`wellfound.com` | **86** | unknown | Free | Signup · Instant after verification | Manual | High-DR startup company profile; company signup requires a work email on your own domain. |
| ★★★☆☆ | [**Peerlist**](https://peerlist.io/)<br>`peerlist.io` | **77** | unknown | Free | Signup · Instant | Manual | Builder community: both the project page and the maker profile can link to your site. Link attribute still being audited — good for brand profile diversity and Launchpad exposure. |
| ★★★☆☆ | [**Webwiki**](https://www.webwiki.com/info/add-website.html)<br>`webwiki.com` | **77** | unknown | Free | CAPTCHA/2FA · Manual review | Manual | Long-running website review directory; the add-website page sits behind a Cloudflare check. Link attribute to be verified after listing. |
| ★★★☆☆ | [**FutureTools**](https://www.futuretools.io/submit-a-tool)<br>`futuretools.io` | **69** | `nofollow` | Free | CAPTCHA/2FA · Curated (no guarantee) | Manual | High-traffic curated AI directory by Matt Wolfe: free, no login, no badge; only a CAPTCHA on submit. `nofollow`, but valuable referral traffic if accepted. |
| ★★★☆☆ | [**AIHuntList**](https://aihuntlist.com/)<br>`aihuntlist.com` | **36–60** | `dofollow` | Free (Badge) | Signup · Footer Badge · Fast (days) | Badge + Bot | DR fluctuates widely across trackers (36-54 common). Reasonable mid-tier badge exchange. |
| ★★★☆☆ | [**AI Finder Plus**](https://aifinderplus.com/)<br>`aifinderplus.com` | **26–58** | `dofollow` | Free (Badge) | Signup · Footer Badge · Fast (days) | Badge + Bot | Wide DR variance between site copy (26-32) and FrogDR (58); decent optional mid-tier listing. |
| ★★★☆☆ | [**Firsto**](https://firsto.co/projects/submit)<br>`firsto.co` | **57** | `dofollow*` | Free | Signup · CAPTCHA/2FA · Weekly launch cycle | Manual | Free weekly launch with mixed `dofollow`/`nofollow` outbound links. Login is gated by Cloudflare Turnstile — manual submission only. |
| ★★★☆☆ | [**iuu AI**](https://iuu.ai/)<br>`iuu.ai` | **46–50** | `dofollow` | Free (Badge) | Footer Badge · 1–2 weeks | Badge + Bot | Steady mid-tier DR 46-50 AI directory; simple text link exchange. |
| ★★★☆☆ | [**Next Launch**](https://nextlaunch.io/)<br>`nextlaunch.io` | **43–48** | `dofollow` | Free (Badge) | Signup · Footer Badge · Fast (days) | Badge + Bot | Tracked at DR 46 on FrogDR. Quick badge-exchange indie launch directory. |
| ★★★☆☆ | [**ToolListed**](https://www.toollisted.com/)<br>`toollisted.com` | **~45** | `dofollow` | Free (Badge) | Signup · Footer Badge · Fast (days) | Badge + Bot | DomainRank shows DR 45 (~995 referring domains), though some secondary checkers report lower scores. |
| ★★★☆☆ | [**Shipyard HQ**](https://shipyardhq.dev/)<br>`shipyardhq.dev` | **36** | `dofollow` | Free | Signup · Instant | Bot auto | Field-tested 2026-12-28: product page HTTP 200, `Visit website` link carries only `rel="noopener noreferrer"` — pure `dofollow` on the free tier, zero badge. Low effort, clean link. |
| ★★★☆☆ | [**LaunchSoar**](https://launchsoar.com/)<br>`launchsoar.com` | **~32** | `dofollow` | Free (Badge) | Signup · Footer Badge · Fast (days) | Badge + Bot | Creator-oriented tool directory around DR 32 on DomainRank. |
| ★★★☆☆ | [**vibeapps.dev**](https://vibeapps.dev/submit)<br>`vibeapps.dev` | **31** | `dofollow` | Free | Signup · Instant | Manual | Open-source Convex community showcase with pure `dofollow` outbound links. Caveat: the Clerk SSO callback (Google/GitHub) may fail to sync the session back to /submit — use a normal browser session. |
| ★★★☆☆ | [**Crunchbase**](https://www.crunchbase.com/add-new)<br>`crunchbase.com` | **83+** | unknown | Free | Signup · CAPTCHA/2FA · Manual review | Manual | Company-profile entity signal. The `/add-new` create-company flow is blocked by a Cloudflare WAF for automation — create it manually in your everyday browser. |
| ★★★☆☆ | [**F6S**](https://www.f6s.com/)<br>`f6s.com` | **80+** | unknown | Free | Signup · Manual review | Manual | Startup profile platform; email + password signup only (no OAuth). Worth a manual profile for entity coverage. |
| ★★★☆☆ | [**GoodAITools**](https://goodaitools.com/)<br>`goodaitools.com` | **TBD** | `dofollow` | Free | Signup · CAPTCHA/2FA · 1–3 weeks | Manual | Niche AI directory gated by CAPTCHA; secondary priority after DR 70+ sites. |

---

## 3. Low ROI & Trap Warnings (Free Badge Traps & Broken)

> **Warning**: Don't overcrowd your homepage footer with badges from low-DR sites, `nofollow`-only directories, or platforms that silently drop/404 your listing.

| Rating | Platform | DR | Link | Pricing | Submission Requirements | Mode | Notes |
| :---: | --- | :---: | :---: | --- | --- | :---: | --- |
| ★★☆☆☆ | [**GitHub: marcelscruz/dev-resources**](https://github.com/marcelscruz/dev-resources/pulls)<br>`github.com` | **96** | `nofollow` | Free | Signup · Bot review | Bot auto | Strictly developer/programming resources only (devresourc.es). An automated review bot closes consumer SaaS and sub-feature PRs — don't send off-scope PRs. |
| ★★☆☆☆ | [**GitHub: travisvn/awesome-claude-skills**](https://github.com/travisvn/awesome-claude-skills/pulls)<br>`github.com` | **96** | `nofollow` | Free | Signup · Strict review | Manual | Strict contribution rules: repos with <10 stars are auto-closed, SaaS-backed skills are rejected, and AI-assisted PRs are forbidden. |
| ★★☆☆☆ | [**StackShare**](https://stackshare.io/)<br>`stackshare.io` | **79** | unknown | Free | Signup · Manual review | Manual | Pitfall: `/submit` is actually a user profile named @submit; the real 'List a Tool' entry only supports GitHub login and targets dev-stack tools. Only worth it for developer tools. |
| ★★☆☆☆ | [**Siteefy**](https://siteefy.com/submit-tool)<br>`siteefy.com` | **77** | `dofollow*` | Free queue / Paid fast | Signup · Free path ~25 min of Q&A | Manual | Pitfall: $39 instant publish is still `nofollow`; `dofollow` requires a $199/yr Boost. The free path asks you to answer 10 community questions (~25 min) and still yields `nofollow`. |
| ★★☆☆☆ | [**AIHeron (智鹭 AI 导航)**](https://www.aiheron.com/)<br>`aiheron.com` | **53–57** | `dofollow` | Free (Badge) | Footer Badge · 1 week | Badge + Bot | Reality check 2026-12-29: 16 days after submission (with reciprocal link in place) the product was still not indexed in on-site search. Don't spend a footer slot on it until listings are confirmed live. |
| ★★☆☆☆ | [**AI Jet**](https://aijet.cc/)<br>`aijet.cc` | **31–56** | `nofollow` | Free (Badge) | Signup · Footer Badge · Fast (days) | Badge + Bot | CAUTION: Live HTML audit (2026-12-13) confirmed /item/videonote links are rel='noopener noreferrer nofollow' despite requiring a footer badge. |
| ★★☆☆☆ | [**LaunchBoosts**](https://launchboosts.com/)<br>`launchboosts.com` | **43** | `nofollow` | Free | Signup · Hours (review) | Bot auto | Free tier is `nofollow` with zero badge (Google OAuth). Fine as a quick exposure listing; don't expect DR lift. |
| ★★☆☆☆ | [**resource.fyi**](https://resource.fyi/account/submit)<br>`resource.fyi` | **31** | `nofollow` | Free queue / Paid fast | Signup · ~44-day free queue | Manual | Free tier is `nofollow` with a ~44-day queue plus mandatory community peer reviews. Observed 2026-12: the frontend submit button stayed disabled even with all fields complete. |
| ★★☆☆☆ | [**ToolifyNav**](https://toolifynav.com/)<br>`toolifynav.com` | **~31** | `ugc nofollow` | Free (Badge) | Signup · Footer Badge · Fast (days) | Badge + Bot | CAUTION: Live HTML audit (2026-12-13) confirmed /item/videonote outputs rel='ugc nofollow'. Low SEO ROI for a footer badge slot. |
| ★★☆☆☆ | [**Pikkai**](https://pikkai.com/)<br>`pikkai.com` | **21–30** | `dofollow` | Free (Badge) | Signup · Footer Badge · Fast (days) | Badge + Bot | Lower DR (21-30) while asking for a sitewide footer badge. Only worth it for brand-new DR 0 sites. |
| ★★☆☆☆ | [**AISO Tools**](https://aisotools.com/)<br>`aisotools.com` | **28** | `nofollow` | Free | Open Form · Instant publish | Bot auto | Instant free publish without signup; outbound link is `rel="nofollow noopener"`. Positioned for AI-search visibility rather than link equity. |
| ★★☆☆☆ | [**Shipstry**](https://shipstry.com/)<br>`shipstry.com` | **~14** | `dofollow` | Free (Badge) | Signup · Footer Badge · Fast (days) | Badge + Bot | Very new 2026 directory (~DR 14). Minimal DR lift; avoid crowding your footer for low-DR badges. |
| ★★☆☆☆ | [**directory.llmstxt.cloud**](https://directory.llmstxt.cloud/)<br>`llmstxt.cloud` | **TBD** | unknown | Free | CAPTCHA/2FA · Manual | Manual | Free llms.txt directory; submit page is gated by Cloudflare Turnstile — manual only. |
| ★★☆☆☆ | [**OpenHunts**](https://openhunts.com/)<br>`openhunts.com` | **TBD** | unknown | Free queue / Paid fast | Signup · ~60 weeks free queue | Manual | Reality check 2026-12-24: the free launch queue was ~60 weeks long (booked into 2028). Skip unless you pay for fast-track. |
| ★★☆☆☆ | [**SaaS Directory**](https://saasdirectory.dev/)<br>`saasdirectory.dev` | **Unranked / New** | `dofollow` | Free (Badge) | Signup · Footer Badge · Fast (days) | Badge + Bot | Small newer directory with no established public DR baseline yet. |
| ★☆☆☆☆ | [**GitHub: appcypher/awesome-mcp-servers**](https://github.com/appcypher/awesome-mcp-servers)<br>`github.com` | **96** | `nofollow` | Free | Signup · Archived | Manual | Verified 2026-12-20: repository is archived (read-only); PRs are no longer possible. |
| ★☆☆☆☆ | [**GitHub: ComposioHQ/awesome-claude-skills**](https://github.com/ComposioHQ/awesome-claude-skills)<br>`github.com` | **96** | `nofollow` | Free | Signup · Closed to outside PRs | Manual | Verified 2026-12-26: external pull requests have been restricted since 2026-10 (PR creation returns no permission). |
| ★☆☆☆☆ | [**IndexOf.AI**](https://indexof.ai/)<br>`indexof.ai` | **30–48** | unknown | Free (Badge) | Signup · Footer Badge · Unreliable / listing dropped | Badge + Bot | AVOID / AUDIT FIRST: Live check on 2026-12-13 found /tool/videonote returning HTTP 404 while still linked from site footer. |
| ★☆☆☆☆ | [**make.rs**](https://make.rs/)<br>`make.rs` | **40** | `ugc nofollow` | Free | Signup · Registrations paused | Manual | Verified 2026-12-28: 'New registrations are paused for now', and outbound links are `ugc nofollow` anyway. |
| ★☆☆☆☆ | [**NewName.ai**](https://newname.ai/)<br>`newname.ai` | **3–4** | `dofollow` | Free (Badge) | Signup · Footer Badge · Fast | Badge + Bot | Ultra-low DR (3–4) while requesting a footer backlink badge. Net negative link-equity trade for established sites. |
| ★☆☆☆☆ | [**DevHunt**](https://devhunt.org/)<br>`devhunt.org` | **TBD** | `nofollow` | Free queue / Paid fast | Signup · Free queue → 2031 | Manual | Trap 2026-12-24: the free queue was scheduling launches in 2031 and free listings are `nofollow`; `dofollow` requires the $49 paid launch. |
| ★☆☆☆☆ | [**Flux AI Pro**](https://fluxai.pro/)<br>`fluxai.pro` | **Unranked / Low** | `dofollow` | Free (Badge) | Footer Badge · Direct exchange | Manual | Small niche app/partner link exchange rather than a public directory; negligible authority boost. |
| ★☆☆☆☆ | [**llmstxt.site**](https://llmstxt.site/)<br>`llmstxt.site` | **TBD** | unknown | Free | Open Form · Broken | Manual | Verified 2026-12-26: the submit endpoint returned a 'backend quota exceeded' error. |
| ★☆☆☆☆ | [**PulseMCP**](https://www.pulsemcp.com/submit)<br>`pulsemcp.com` | **TBD** | unknown | Free | Open Form · Paused | Manual | Verified 2026-12-20: manual submissions have been paused since 2026-09; re-check before relying on it. |
| ★☆☆☆☆ | [**Smithery**](https://smithery.ai/)<br>`smithery.ai` | **TBD** | unknown | Free | Signup · Discontinued | Manual | Verified 2026-12-20: discontinued — the MCP proxy shut down on Oct 31 and the service merged into Arcade. Remove from MCP submission checklists. |

---

## 4. Verified Paid-Wall Directories

These directories frequently appear in "free directory" blog posts, but were **verified as paid-only** during live submissions (`2026-12-10` – `2026-12-29`). Listed here so you don't waste time registering.

| Rating | Platform | DR | Link | Pricing | Submission Requirements | Mode | Notes |
| :---: | --- | :---: | :---: | --- | --- | :---: | --- |
| ★★☆☆☆ | [**Tap4 AI**](https://tap4.ai/submit)<br>`tap4.ai` | **61–72** | `dofollow` | Paid only | Signup · Footer Badge · 1–2 weeks | Skip (Paid) | Verified 2026-12-13: proactive submission now requires $10 (4000 credits) paid listing; no free backlink-exchange form. |
| ★★☆☆☆ | [**AI With Me**](https://aiwith.me/submit)<br>`aiwith.me` | **55–68** | `dofollow` | Paid only | Footer Badge · 1–2 weeks | Skip (Paid) | Verified 2026-12-13: submit page only offers paid options ($26.9 one-time or $39.9/mo). |
| ★★☆☆☆ | [**OpenTools.ai**](https://opentools.ai/friends/launch-tool)<br>`opentools.ai` | **55–68** | `dofollow` | Paid only | Signup · Paid subscription | Skip (Paid) | Verified 2026-12-10: explicitly states 'Tool submissions require a paid listing subscription'. Excluded from free list. |
| ★★☆☆☆ | [**AITools.inc**](https://aitools.inc/)<br>`aitools.inc` | **66** | unknown | Paid only | Signup · 24–48h after payment | Skip (Paid) | Verified 2026-12-29: switched to paid-only — $129 one-time via Stripe, no free entry. |
| ★★☆☆☆ | [**MicroLaunch**](https://microlaunch.net/submit)<br>`microlaunch.net` | **~65** | `dofollow` | Paid only | Signup · Paid launch | Skip (Paid) | Re-verified 2026-12-24: only paid launch packages are available; submission path still redirects to /premium#pricing. |
| ★★☆☆☆ | [**Neeed Directory**](https://neeed.directory/)<br>`neeed.directory` | **45–60** | `dofollow` | Paid only | Signup · Paid review | Skip (Paid) | Verified paid-only on 2026-12-10. |
| ★★☆☆☆ | [**Easy With AI**](https://easywithai.com/submit-tool/)<br>`easywithai.com` | **~58** | `dofollow` | Paid only | Open Form · Paid review | Skip (Paid) | Verified 2026-12-10: submit button now charges $125. Poor ROI compared to free DR 70+ alternatives. |
| ★★☆☆☆ | [**AI Tool Net**](https://www.aitoolnet.com/)<br>`aitoolnet.com` | **~57** | `dofollow` | Paid only | Signup · Paid review | Skip (Paid) | Many old lists mark it free, but verified paid-only as of 2026-12-10. |
| ★★☆☆☆ | [**Launching Next**](https://www.launchingnext.com/submit/)<br>`launchingnext.com` | **55–57** | `dofollow` | Paid only | CAPTCHA/2FA · Paid review / long free backlog | Skip (Paid) | Re-verified 2026-12-24: paid fast-track; submit page is also gated by Cloudflare Turnstile. Excluded from the free pool. |
| ★★☆☆☆ | [**BetaList**](https://betalist.com/submit)<br>`betalist.com` | **TBD** | unknown | Paid only | Signup · Paid review / long free backlog | Skip (Paid) | Verified 2026-12-24: no practical free channel — only paid launch review; the free backlog is effectively unusable. |
| ★★☆☆☆ | [**MCP Market**](https://mcpmarket.com/submit)<br>`mcpmarket.com` | **TBD** | unknown | Paid only | Signup · Paid listing | Skip (Paid) | Verified 2026-12-20: submission is paid-only ($29 one-time). |
| ★★☆☆☆ | [**MCP.so**](https://mcp.so/submit)<br>`mcp.so` | **TBD** | unknown | Paid only | Signup · Paid listing | Skip (Paid) | Verified 2026-12-20: submission is paid-only ($69 / $99) despite appearing in many 'free MCP directory' lists. |
| ★☆☆☆☆ | [**That AI Collection**](https://www.thataicollection.com/)<br>`thataicollection.com` | **TBD** | `dofollow` | Paid only | Open Form · Paid review | Skip (Paid) | Verified 2026-12-10: forces $25 fee with low visibility. Skip. |

---

## 5. How to Use This Repo for Your Own Sites

1. **Maintain one master directory list here** (`data/directories.json` → run `python3 scripts/generate_docs.py` to regenerate both READMEs).
2. **Keep one submission tracker per product repo** using [templates/project-backlink-tracker-template.md](./templates/project-backlink-tracker-template.md) (e.g., a `docs/seo/` tracker file), recording submission date, submission method, badge PR, approval status, live URL, and next audit date.
3. **Prioritize in order**: `★★★★★` (all) → `★★★★☆` (verified `dofollow`) → selective `★★★☆☆`. Audit live backlinks 30 days after launch to prune any `404` or `nofollow` badge traps.

## Contributing

Found a new free high-DR directory, or noticed a site switched to paid / `nofollow` / `404`? Edit `data/directories.json`, run `python3 scripts/generate_docs.py`, and open a Pull Request! See [CONTRIBUTING.md](./CONTRIBUTING.md).

## License

Licensed under [CC BY 4.0](./LICENSE) — free to share, fork, and adapt with attribution.
