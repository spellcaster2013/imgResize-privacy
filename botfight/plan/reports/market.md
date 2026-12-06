# MARKET — "Bot Fight" (working title) launch plan

Author: MARKET agent · Date: 2026-12-06 · Inputs: `GAME_BRIEF.md` + web research (US web search).

**How to read this:** figures with a link come from that source. Anything tagged **[est]** is my own estimate or judgement. Several sources are third-party summaries of paid reports, and I say where. I could not open `docs.crazygames.com` or `sdk.poki.com` from this session because the network allowlist blocks them, so the web-portal terms below come from secondary sources. The owner should read those two sites directly before signing anything.

---

## 1. Market & audience

### 1.1 Who plays short-session action / roguelite brawlers on Android
No public dataset covers "mobile action-roguelite brawler" players exactly. The best proxies all point the same way:

| Signal | Data | Source |
|---|---|---|
| Gender, action genre (mobile) | Action, strategy, racing and sports are "+90% male" (Newzoo-sourced analysis) | https://maf.ad/en/blog/mobile-gamers-demographics/ |
| Core-gamer survey base | Median age 25, about 85% male (Quantic Foundry audience) | https://quanticfoundry.com/?p=7846 |
| Mobile RPG (closest mid-core proxy) | 60%+ male; about 1/3 aged 18-29 and about 1/3 aged 30-44 (Sensor Tower via Mistplay) | https://business.mistplay.com/resources/rpg-mobile-game-trends |
| "Roguelike" interest, US | 88.7% male, average age 32.3. Based on search activity, all platforms | https://rascasse.com/explore/us/roguelike-206571 |
| Competition for attention | Moloco estimates over 190,000 mobile games released in 2025, with only about 2,500 passing 500k downloads in year one (<2%) | https://www.pocketgamer.biz/report-only-2500-of-190000-mobile-games-released-in-2025-surpassed-500000-downloads/ |

**Read-across [est]:**
- **Age:** the core band is 16-34, with a long tail of 35-44 lapsed PC/console players.
- **Gender:** 80-90% male. The cartoon, non-gory art could widen this somewhat. That is not a reason to aim marketing at under-13s (see the Families note in §4).
- **Regions:** organic Android installs will mostly come from high-volume, low-cost markets (Brazil, India, Indonesia, Philippines, Mexico, Turkey). Most revenue will come from US/CA/UK/DE/AU/JP, where Action CPIs are 5-100× higher than in Brazil or India (see §3.4).
- **Offline single-file HTML5 build:** the APK is small and works without data. That is a real advantage on low-end and data-capped phones in emerging markets, and the store listing should say so.

### 1.2 What these players value [est, drawn from comp reviews and genre conventions]
1. **"One more run" in under 10 minutes.** Short runs with visible build variety (the perk stacking).
2. **Game feel.** Hits must feel heavy (screen shake, slow-mo boss kill). The prototype already does this well, and it is the main thing to show in clips.
3. **Fairness.** Vampire Survivors went free on mobile with optional ads only (watch an ad to revive or to keep gold) and a few cheap DLC packs. Its developer said it "couldn't find a non-predatory" partner and published the mobile version itself. That is the reputational bar in this genre.
   - https://www.pcgamer.com/vampire-survivors-studio-says-it-couldnt-find-a-non-predatory-mobile-developer-so-it-did-the-job-itself
   - https://www.pocketgamer.biz/vampire-survivors-developer-takes-new-approach-to-monetisation
4. **Progression between runs.** There is no meta progression yet. This is the biggest retention gap before launch (a D7 risk).
5. **Offline play, no account, small download.**

### 1.3 Where they discover games
| Channel | Evidence | Role for us |
|---|---|---|
| Ads seen inside other games | 54% of NA mobile gamers discover games this way; friends 41%; app-store search 36%; social media 27% (Mistplay NA survey, 2024) | Only matters once paid UA starts (§3.4) |
| Social platforms | Facebook/Instagram 64.8%, YouTube 41.2%, TikTok 22.6% of social-driven discovery (Mistplay 2024) | YouTube Shorts and TikTok clips are the main free channel |
| Store browsing | Strongest in Japan (53%) and Korea (46%). Facebook/Instagram dominate in the US and UK (Mistplay 2025) | ASO matters everywhere and most in Asia |
| Word of mouth | 41% of US gamers rank friends/family as the most influential factor (Attest 2025, via summary) | A "share your run" end screen and Discord |
| Reddit / Discord / itch.io | No hard numbers found **[est]** | Devlog posts in genre and Android-gaming subreddits; Discord for testers and community; itch.io for a free web demo |
| Web portals (CrazyGames/Poki) | CrazyGames runs a staged "Basic Launch" test with real traffic (§4) | Free large-audience playtesting plus ad revenue, with a funnel to the app |

Sources:
- https://gamedevreports.substack.com/p/mistplay-the-influence-of-social
- https://gamedevreports.substack.com/p/mistplay-mobile-gaming-growth-report
- https://www.exchangewire.com/blog/2025/11/04/mistplay-report-reveals-85-of-mobile-gamers-play-daily-but-loyalty-splits-markets/
- https://www.cgmagonline.com/articles/mobile-users-apps-and-games-in-2026/

### 1.4 Target personas [est]

**P1. "Bus-ride brawler": Rafael, 21, São Paulo (stand-in for BR/PH/ID/MX)**
- Plays on a mid-range Android with limited data, 2-4 sessions a day of 5-10 minutes (commute, breaks).
- Plays Brawl Stars and Soul Knight-style games. Finds games through Play Store "Action" browse and search, plus TikTok/Shorts gameplay clips.
- Spends rarely, maybe a $1 starter pack. Happy to watch a rewarded ad to revive. Leaves if ads are forced.
- Wants: offline play, a small APK, instant fun, unlockable skins to show friends.
- **Value to us:** volume, ad impressions, store ranking signals, reviews. Needs PT-BR/ES localization.

**P2. "Lapsed PC roguelite fan": Mike, 31, Ohio (stand-in for US/UK/DE/CA/AU)**
- Has a job and kids. Used to play Hades, Vampire Survivors and Brotato on PC/Switch and now plays on the phone in short bursts.
- Reads Reddit (Android gaming, roguelite subs) and watches YouTube reviews. Distrusts "mobile game" monetization.
- Will pay $3-5 for a "Supporter Pack" or a new arena if the game respects him, and leaves reviews.
- Wants: build depth, perk synergies, no pay-to-win, ideally no forced ads.
- **Value to us:** most of the IAP revenue, credibility, and evangelism on Reddit and Discord.

**P3. "Browser-break teen": Leo, 15, UK/US/PL (stand-in for web-portal players)**
- Plays at home or during free periods on CrazyGames/Poki on a laptop or Chromebook. Talks about games with friends.
- Finds games through portal front pages and YouTube Shorts. Spends almost nothing.
- **Value to us:** big free reach and playtest data. Some move to the Android app for "the full game" and saved progress.
- **Constraint:** the audience is 13+. Marketing must not aim at under-13s (Families policy, §4).

---

## 2. Positioning

**Competitors:** Archero / Archero 2 (Habby: polished, heavy F2P monetization), Vampire Survivors mobile (fair and cheap, but you are always alone with no active combat), Soul Knight (pixel dungeon), Brawl Stars (multiplayer, Supercell scale), Brotato (premium, PC-first).

**The gap we fill [est]:** an active melee brawler (punch, dash, zap; not auto-attack) where you are **never alone**. Two AI robot crew-mates fight next to you, and you keep them alive by repairing them. That feels co-op without the friction of real co-op: no matchmaking, no toxicity, it works offline, and a run takes about 5 minutes. It is fair by design: you can never buy power.

**One-line pitch:**
> *A 5-minute robot arena brawler where you punch, dash and zap through waves of rogue bots with an AI crew you repair to keep alive. Fair, offline, no pay-to-win.*

**Store-listing taglines (≤80 characters, the Play short-description limit):**
1. **"Never brawl alone. Punch, dash and repair your robot crew."** ← recommended
2. "5-minute robot brawls. Real skill, zero pay-to-win."
3. "Smash rogue bots, stack wild perks, save your crew. Plays offline."

**Positioning rules for all marketing [est]:**
- Every clip shows the crew-repair moment or a boss slow-mo kill within the first 2 seconds.
- Always say "no pay-to-win" and "plays offline". They set us apart from Archero-style games.
- Keep the cartoon-robot tone. Never show gore, which is easy because the enemies are robots.

---

## 3. Go-to-market plan (solo dev, small budget)

### 3.1 Hard gate: Google Play testing rule for new personal accounts
- Personal developer accounts created after 13 Nov 2023 must run a **closed test with at least 12 testers who have been opted in continuously for at least the last 14 days** before applying for production access. After that, the developer still has to submit the production-access application, and Google reviews it.
  - https://support.google.com/googleplay/android-developer/answer/14151465
- Third-party reports say the 14-day timer stalls or resets if the count drops below 12, and that rejection can restart testing. I could not confirm this in Google's docs.
  - https://dev.to/tizoc_araujo_3cd9fb67191f/i-reset-my-google-play-14-day-clock-3-times-heres-what-i-learned-e5k
  - https://proandroiddev.com/how-to-get-12-testers-for-google-play-closed-testing-and-actually-pass-6a2ab52a0779
- **Recommendation:** recruit **20-25 testers** as a buffer, ask them to actually play and give feedback, and plan for about **3-4 weeks** from the first upload to production access.
- **Alternative:** an organization account is exempt from the rule but needs a D-U-N-S number, which can take up to about 30 days. That is probably not worth it for a solo dev.
- Registration costs a one-time **$25**: https://support.google.com/googleplay/android-developer/answer/6112435

### 3.2 Timeline [est]

| Phase | When (relative to worldwide launch, L) | What |
|---|---|---|
| **0. Launch-ready build** | L−14 to L−10 wk | Add analytics (e.g. GameAnalytics or Firebase), crash reporting, a privacy policy, Data safety form and content rating. Add a minimal meta layer (persistent "scrap" → unlock crew skins or a 2nd arena), because D7 depends on it. Wire the ad SDK: rewarded only, no forced ads during the first runs. |
| **1. Closed test + community** | L−10 to L−6 wk | Upload to closed testing with 20-25 testers from a Discord server, friends, and devlog readers. Start the Discord and short devlog clips 3×/week on TikTok and YouTube Shorts. Make the store listing (icon, 5-8 screenshots, 30-second video). |
| **1b. Web test (parallel)** | L−10 to L−6 wk | Web build on itch.io (free demo) and CrazyGames Basic Launch (7-21 days of real-traffic metrics, free). Decide on Poki first if you want it, because Poki prefers web exclusivity (§4). |
| **2. Soft launch (Android)** | L−6 to L−1 wk | Play production, limited countries: **Philippines, Canada, Australia, Brazil** (reasons below). Open pre-registration elsewhere. Optional **$300-500 test budget [est]** in BR/PH, only to buy enough cohorts to measure retention. This is not scaling. |
| **3. Worldwide launch** | L | Go live in all countries with a content drop (2nd arena or new enemy) so there is news. Reddit launch posts, a trailer, a press kit with the email to mobile sites, the Discord launch event. |
| **4. First 90 days** | L to L+13 wk | Update every 2 weeks (perks, enemies, cosmetic crew skins), weekly or seasonal challenges, A/B test store icons and screenshots, answer every review. Add localization (PT-BR, ES, ID, DE) in order of install share. Paid UA only if the gate in 3.4 is met. |

**Soft-launch gates for moving on [est]:**
- D1 at least 30% and D7 at least 8%
- Median session at least 5 minutes
- Crash-free users at least 99.5%
- Store listing conversion at least 25%
- Rewarded-ad opt-in at least 25% of DAU

### 3.3 Why these soft-launch countries
- **Canada and Australia:** English-speaking, and players spend like US/UK players, so they are a cheap proxy for tier-1 behaviour.
  - https://www.cgmagonline.com/?p=1171381
  - https://www.pocketgamer.biz/feature/60621/soft-launch/entry/1/
- **Philippines:** a standard soft-launch market. English-speaking, Android-heavy, very cheap installs, a good stand-in for SEA. Same sources.
- **Brazil:** a huge Android action market with cheap Action CPI ($0.33 on Android, Q3 2026, below). It tests PT-BR localization and performance on low-end devices.

### 3.4 Organic first, paid UA only when the numbers justify it

**Android Action CPI benchmarks (AppsFlyer, Q3 2026, simple per-app average):**

| Country | Android Action CPI | iOS Action CPI |
|---|---|---|
| US | $2.60 | $5.06 |
| UK | $1.45 | n/a |
| Germany | $1.46 | n/a |
| Japan | $3.51 | n/a |
| Brazil | $0.33 | $1.33 |
| India | $0.03 | n/a |

Source: https://www.appsflyer.com/?p=549948

Context from Adjust: the 2025 global blended game CPI was $0.56, LatAm about $0.14, and US Android all-genre about $5.09. These are different vendors and genre mixes, so treat all of these as ranges.
- https://gamedevreports.substack.com/p/adjust-gaming-app-insights-report
- https://a.storyblok.com/f/47007/x/20551740ee/gaming-app-insights-report-2026.pdf

**UA rule [est]:** buy installs in a country only when the **measured D90 LTV for that country is at least 1.2× its CPI**.
- In the base scenario below, blended LTV is about **$0.21 per install**. That is below even Brazil's CPI, so **paid UA does not pay off in the base case**.
- It starts to work at the optimistic tier (about $0.64 blended), and then only in cheap markets plus targeted tier-1 rewarded-ad networks.
- Until then, spend money on creatives and content, not on installs.

**Free channels, in priority order [est]:**
1. Daily 10-20 second gameplay clips on TikTok and YouTube Shorts (boss kill, crew revive, perk combos).
2. ASO: keywords "robot", "brawler", "roguelite", "offline", "arena"; store listing A/B tests.
3. Reddit devlog and launch posts, following each subreddit's self-promotion rules.
4. Discord community, testers and launch-day events.
5. Web portals as a funnel ("Get the full game on Google Play").
6. Press kit and outreach emails to mobile game sites and small YouTubers in the roguelite niche. The owner does this; no agent sends anything.

---

## 4. Platform plan

| Platform | When | Cost / fees | Notes |
|---|---|---|---|
| **Google Play** | First | $25 one-time registration. **15% fee on the first $1M of revenue per developer each year**, 30% above that; subscriptions 15%. | Fee rule: https://support.google.com/paymentscenter/answer/112622 and https://android-developers.googleblog.com/2021/03/boosting-dev-success.html. The 12-testers/14-days rule applies (§3.1). Ad revenue (AdMob etc.) is outside the Play fee. |
| **Web portals: CrazyGames** | In parallel with closed test | Revenue share on ads served through the CrazyGames SDK only. The **split is not published in the official docs**. A third-party guide cites 2026 jam terms of **60% ads / 70% IAP to the developer** and monthly Tipalti payouts with a €100 minimum (unverified). Basic Launch is a 7-21 day test with limited traffic. Revenue share starts at Full Launch. From 23 Nov 2026, Basic Launch scoring adds click-through rate. | https://app.cinevva.com/guides/publish-game-crazygames · https://docs.crazygames.com/resources/basic-launch-metrics/ · https://files.crazygames.com/documents/developer_terms_20250818.pdf |
| **Web portals: Poki** | Optional; decide before CrazyGames | **No public split.** Poki prefers web-exclusive deals; non-exclusive deals get a one-time flat licence fee (Playgama). A third-party guide says 100% of ad revenue on traffic you bring and 50/50 on Poki traffic (unverified). | https://playgama.com/blog/business-faqs/poki-vs-crazygames-vs-gamedistribution-revenue-share/ · https://app.cinevva.com/guides/publish-game-poki |
| **iOS** | After Android shows D7 ≥ 10% [est] | Apple Developer Program **$99 a year**. Apple's small-business 15% commission is from my own knowledge, not checked here, so verify it. | https://developer.apple.com/support/compare-memberships |
| **Steam** | Maybe later | **$100 per app**, recouped after the app reaches $1,000 adjusted gross revenue. | https://partner.steamgames.com/doc/gettingstarted/appfee |

**Web portals, recommendation [est]:**
- Choose **one** web path at the start. Poki deals are usually exclusive, and CrazyGames rewards launching there first.
- CrazyGames is open to submissions, so it is the practical default. Its Basic Launch is also a free retention and click-through test of the icon and title.
- Do not put a web build on many free sites before the portal decision; that can cost you an exclusive deal.

**iOS path [est + sources]:**
- The game is one HTML5 file, so move the Android wrapper to **Capacitor** now. One project then produces both the Android and iOS builds, with plugins for in-app purchases, AdMob, haptics and storage.
- iOS builds need macOS and Xcode, but without owning a Mac they can be made on cloud macOS CI: Codemagic, Capawesome Cloud or Capgo Build. Apple currently requires Xcode 26 for App Store submissions.
  - https://capawesome.io/blog/how-to-build-and-deploy-ios-apps-without-a-mac/
  - https://capgo.app/blog/build-ios-app-from-windows-capacitor-capgo-build/
  - https://capawesome.io/technologies/ios/
- Expect a manual iOS performance pass for WebKit canvas performance and audio unlock. Make sure the app does not look like a "web wrapper" to App Review: offline, native IAP, haptics.

**Steam [est]:**
- Only worth it as a **premium** "Deluxe" version ($3-5) with more arenas and controller support, after the mobile game proves retention.
- Wrap with Electron or Tauri. The keyboard and mouse controls already exist.

**Kid-friendly content vs the Families policy (important):**
- If the Play Console target audience **includes under-13s**, the game must use **only Families self-certified ad SDKs**.
- Mixed-audience apps outside "Designed for Families" may use non-certified SDKs only for users over 13.
- AdMob changes how it serves ads based on the target-audience setting.
  - https://support.google.com/admob/answer/6223431
  - https://support.google.com/googleplay/android-developer/answer/12918983
- **Recommendation [est]:** set the target audience to **13+**. Keep the content kid-safe anyway, and do not market to young children. Revisit this with the legal/compliance owner, because "appeal to children" can still trigger the policy.

---

## 5. KPI targets & 12-month revenue scenarios

### 5.1 Benchmarks
GameAnalytics data for 2025, all genres:

| Retention | Median | Top 10% | Top 1% |
|---|---|---|---|
| D1 | about 22% | about 40% | n/a |
| D7 | just under 4% | 11-12% | 25%+ |
| D30 | about 0.7% | n/a | 13-15% |

Sources:
- https://gamedevreports.substack.com/p/gameanalytics-mobile-and-pc-game
- https://www.gamigion.com/?p=28884

Other benchmarks:
- **Payers:** usually under 5% of users (AppsFlyer). https://www.appsflyer.com/resources/reports/gaming-app-marketing-2024-report/
- **Ad ARPDAU:** hypercasual $0.03-0.08 with heavy interstitials; hybrid-casual $0.15-0.50. https://blog.playio.co/arpdau-benchmarks-mobile-games
- **Our ad ARPDAU will be lower [est]:** the model is opt-in rewarded ads and most installs come from cheap regions. US Android rewarded eCPM is roughly $9-16, LatAm about $2-3.4. https://appodeal.com/the-mobile-ecpm-report-updated-q4-2024-view · https://blog.playio.co/mobile-game-ecpm-benchmarks-2026

### 5.2 KPI targets for launch [est]

| KPI | Minimum to keep going | Target | Great |
|---|---|---|---|
| D1 retention | 25% | 35% | 45% |
| D7 retention | 6% | 12% | 18% |
| D30 retention | 1.5% | 4% | 7% |
| Median session length | 5 min | 8 min | 12 min |
| Runs per DAU | 2 | 3 | 4+ |
| Rewarded-ad opt-in (% DAU) | 20% | 35% | 50% |
| Lifetime payer % of installs | 1% | 2% | 3% |
| Store listing conversion (visitor → install) | 20% | 30% | 40% |
| Rating | 4.2 | 4.5 | 4.7 |

### 5.3 Revenue model: formulas and assumptions

**Formulas:**
- Retention curve (power law fitted through D1 and D30): `R(d) = D1 · d^(−b)`, where `b = ln(D1/D30) / ln(30)`
- Daily active users: `DAU(t) = Σ_cohorts installs_c · R(t − c)` (simulated daily over 360 days)
- Monthly ad revenue: `Σ DAU · ad ARPDAU`. This is already net of the ad network's share.
- Monthly IAP net: `new installs · payer% · ARPPU · 0.85`. The 0.85 reflects the 15% Play fee. Purchases are attributed to the install month for simplicity.
- Monthly net revenue: `Ad + IAP net`
- LTV per install: `(lifetime days per install · ad ARPDAU) + (payer% · ARPPU · 0.85)`

**Install ramp:** 20% of the year's installs in month 1, 12% in month 2, 10% in month 3, then about 6.4% a month. Month 1 is the worldwide launch.

**Assumptions [all est]:** Android only, no paid UA (except optimistic, which assumes a store feature, a viral clip and/or profitable UA). Monetization is rewarded ads, a Supporter Pack around $3.99, and cosmetics. No pay-to-win.

| Assumption | Conservative | Base | Optimistic |
|---|---|---|---|
| Installs, year 1 | 15,000 | 75,000 | 400,000 |
| D1 / D7* / D30 | 25% / 5% / 1.5% | 35% / 10% / 4% | 45% / 15.5% / 7% |
| Payers (% of installs) | 1% | 2% | 3% |
| ARPPU (lifetime) | $3 | $5 | $8 |
| Ad ARPDAU | $0.008 | $0.015 | $0.03 |

*D7 follows from the fitted curve.

**Outputs (net to developer, USD):**

| Output | Conservative | Base | Optimistic |
|---|---|---|---|
| Lifetime days per install | 3.7 | 8.4 | 14.6 |
| **LTV per install** | **$0.06** | **$0.21** | **$0.64** |
| Average DAU, month 1 / 6 / 12 | 190 / 120 / 125 | 1.3k / 1.3k / 1.5k | 9.2k / 11.7k / 14.0k |
| Monthly revenue, month 1 | $120 | $1,870 | $24,600 |
| Monthly revenue, month 6 | $55 | $990 | $15,800 |
| Monthly revenue, month 12 | $55 | $1,080 | $17,900 |
| **12-month total** | **≈ $770** | **≈ $13,800** | **≈ $213,000** |
| Split, ads / IAP | 50 / 50 | 54 / 46 | 62 / 38 |

**What the model says [est]:**
- Revenue scales almost linearly with **installs × lifetime days**. Retention and discovery matter far more than price points.
- The base case is a hobby income, not a living. Getting to optimistic needs top-10% retention plus one discovery spike: a Play feature, a viral clip, or a strong web-portal funnel.
- Web-portal revenue and any iOS/Steam revenue are **not** included. They are upside.
- Model script (for re-running with real soft-launch numbers): `/tmp/claude-0/s/850071032035/scratchpad/market_tmp/model.py`

### 5.4 The three numbers the owner must watch
1. **D7 retention.** It drives lifetime days and so both revenue lines. Below 6% after the meta layer is added: fix the game before doing any marketing.
2. **Blended ARPDAU (ads + IAP).** Multiplied by lifetime days, it gives LTV. It decides whether paid UA can ever work (LTV ≥ 1.2× CPI).
3. **Store listing conversion rate (visitor → install).** With no ad budget, this is the lever on organic installs. The game-category average on Google Play is about 17.9%, and the target is 30% or more. https://maf.ad/en/blog/mobile-game-conversion-rates/
