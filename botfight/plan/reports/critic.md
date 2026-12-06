# CRITIC review of the "Bot Fight" freemium launch plan

Author: CRITIC agent · 2026-12-06 · Reviewed: GAME_BRIEF.md, research.md, market.md, gamer.md, ads.md, viewer.md (buyer.md did not exist when I finished). I read `botfight/src/game.html` (2,364-line single IIFE), `android/AndroidManifest.xml`, `android/build_apk.sh` and `MainActivity.java` without changing them. Web checks used WebSearch. Direct fetches of play.google.com, itch.io, macrumors.com and android-developers.googleblog.com were blocked in this session, so for those sources I only had search-result summaries.

**Verdict in one paragraph.** The research is good, honest and well sourced. The design instincts are right: nothing that affects power is for sale, there are no loot boxes, rewarded ads are opt-in and placed at the end of a run, and the team has been honest about the low base case. But the plan is a wish list for a team of five, written for a solo developer. Its revenue "base case" assumes top-decile retention and 75k organic installs. It also misses four hard Play requirements that block a store upload today:
- target API 36
- Play Billing Library 8 or later
- a final package name and upload key
- the EU/UK trader declaration (your contact details are shown publicly)

Cut the MVP by about 60%, ship within 10 weeks, and put the saved effort into retention and the store page.

---

## 1. Fact check

| # | Claim (where) | Verdict | Evidence / correction |
|---|---|---|---|
| 1 | New personal accounts need a closed test with ≥12 testers opted in for 14 continuous days, then a production-access application (market §3.1) | **CONFIRMED** | https://support.google.com/googleplay/android-developer/answer/14151465. I could not find the "clock resets if testers drop below 12" or "rejection restarts testing" claims in Google's docs. They come from third-party sources, so treat them as UNVERIFIED but plan for them (recruit 20+ testers). |
| 2 | "Play fee is 15% on the first $1M per year" (market §4; the model uses ×0.85) | **WRONG / out of date** (the net number is about right by coincidence) | Since **30 Jun 2026 in the US/UK/EEA**, the service fee is **10% on the first $1M**, plus a **separate 5% billing fee** when you use Play Billing. That is 15% in total on these markets. Other regions move to the new terms on a staggered schedule (AU 30 Sep 2026, JP/KR 31 Dec 2026, rest of world by 30 Sep 2027). Until then the old 15% tier applies there, and it needed enrollment. https://android-developers.googleblog.com/2026/06/play-expanded-billing.html · https://android-developers.googleblog.com/2026/03/a-new-era-for-choice-and-openness.html · https://techcrunch.com/2026/03/04/google-settles-with-epic-games-drops-its-play-store-commissions-to-20/ **Fix:** change the citation and keep ×0.85. |
| 3 | If the target audience includes children: only Families self-certified ad SDKs. Mixed audience: neutral age screen, and children get non-personalized ads only. The store listing can override a 13+ declaration (market §4, ads A1) | **CONFIRMED** | https://support.google.com/googleplay/android-developer/answer/9893335 · https://support.google.com/googleplay/android-developer/answer/9867159 ("imagery and terminology … could be considered targeting children … may impact Google Play's assessment"). The claim "Families apps capped at G-rated ads, mixed at PG" (ads A1) is **UNVERIFIED** (I did not find it). |
| 4 | The amended COPPA rule took effect 23 Jun 2025, the compliance deadline was **22 Apr 2026**, and it is now enforced (ads A1) | **CONFIRMED** | https://www.federalregister.gov/documents/2025/04/22/2025-05904/childrens-online-privacy-protection-rule · https://www.hunton.com/privacy-and-cybersecurity-law-blog/coppa-rule-amendment-compliance-deadline-approaches. A few provisions (§312.11 safe-harbor items) have other dates. Caveat: once a neutral age screen exists, you have *actual knowledge* that a user is under 13, so COPPA duties apply to those users even under a 13+ declaration. |
| 5 | AdMob can serve ads into an HTML5 game in a WebView (WebView API for Ads / H5 `adBreak()`, `registerWebView`, GMA ≥20.6.0, Android only). WebView ads do not inherit app-level TCF/CCPA consent (ads A1) | **CONFIRMED** | https://developers.google.com/admob/android/webview/api-for-ads · https://developers.google.com/ad-placement/docs/example. **But** it is impossible with today's build (aapt2 + javac + dx, no Gradle, no Maven dependencies). That part of ads.md is also correct. |
| 6 | AppLovin MAX: do not initialize for any child user; `setIsAgeRestrictedUser` no longer supported (ads A1) | **CONFIRMED** | https://support.applovin.com/en/max/unity/overview/privacy · https://developers.axon.ai/en/max/unity/overview/privacy. Skipping MAX is right. |
| 7 | Loot boxes: Belgium treats them as gambling, the Netherlands "acted", Play requires odds disclosure (gamer §3) | **CONFIRMED / softened** | Belgium: yes. The Netherlands: regulator enforcement only, not a ban, and sources conflict. **New since the reports:** the EU Commission's Digital Fairness Act proposal (Nov 2026) targets paid loot boxes for minors. It is not law yet. PEGI has reportedly moved paid random items toward a 16+ rating. Both strengthen the "no loot boxes" rule. https://igamingbusiness.com/legal-compliance/eu-digital-fairness-act-tighten-rules-loot-boxes-gambling-influencer-marketing/ · https://www.osborneclarke.com/insights/games-loot-boxes-get-16-plus-age-rating-europe-under-pegi-overhaul · https://www.pcgamer.com/the-netherlands-moves-toward-an-outright-loot-box-ban |
| 8 | US Android rewarded eCPM is $16.49 (Appodeal Q4 2024) (research, ads) | **CONFIRMED via secondary source; conflicting** | maf.ad quotes $16.49. Playio's reading of the same report says $30.25. https://maf.ad/en/blog/mobile-ads-ecpm/ · https://blog.playio.co/mobile-game-ecpm-benchmarks-2026. Use it as a range only. It matters little: most installs will be tier 2/3. |
| 9 | GameAnalytics medians: D1 ~22%, D7 ~3.4–4%, D30 ~0.7%, top-10% D1 ~40% (research, market) | **CONFIRMED** | https://gamedevreports.substack.com/p/gameanalytics-mobile-and-pc-game · https://www.gamigion.com/mobile-gaming-benchmarks-2025/. **Consequence:** market's "Base" case (D30 4%) is about **top 10%**, and its "Conservative" case (D30 1.5%) is **about 2× the median**. The scenarios are labelled one tier too optimistic (see §4). |
| 10 | Apple small-business 15% (market §4) | UNVERIFIED (the author flagged it) | Correct as far as I know, but not checked here, and iOS is out of year-1 scope anyway. |

**Facts the reports missed (all verified, and all block a store upload):**
- **Target API.** New apps and updates must target **Android 16 / API 36** since 31 Aug 2026. `build_apk.sh` sets `--target-sdk-version 34` and compiles against the android-23 jar with the deprecated `dx`. https://support.google.com/googleplay/android-developer/answer/11926878
- **Play Billing Library.** **PBL 8+** is required for new apps and updates since 31 Aug 2026 (extensions ran to 1 Nov 2026). https://developer.android.com/google/play/billing/deprecation-faq. Also: purchases not acknowledged within 3 days are refunded automatically, so build that into the IAP code.
- **Large screens on API 36.** Tablets and foldables (sw ≥600dp) ignore `screenOrientation` **unless the app declares `android:appCategory="game"`**. The manifest currently lacks it, so add it, or the landscape-only canvas gets letterboxed or rotated. https://developer.android.com/develop/adaptive-apps/guides/app-orientation-aspect-ratio-resizability
- **EU/UK trader status (DSA).** A personal account that monetizes is a "trader". Play requires a public phone number and address, and reports say they will be **shown worldwide from 1 Mar 2027**. For a solo developer this is a home-address privacy issue: get a business address or entity first. https://support.google.com/googleplay/android-developer/answer/17594752 · https://9to5google.com/?p=740687
- **Android developer verification.** From 30 Sep 2026, sideloaded apps in **Brazil, Indonesia, Singapore and Thailand** must come from a registered, verified developer, and the rest of the world follows in 2027. This hits the current "send people the APK" testing plan. Brazil is a proposed soft-launch market (fine via Play, not via loose APKs). https://developer.android.com/developer-verification/guides
- **Data safety.** With the AdMob SDK you cannot declare "no data collected". The SDK collects the advertising ID, app set ID and diagnostics by default. https://developers.google.com/admob/android/privacy/play-data-disclosure

---

## 2. Contradictions between reports, and how to resolve each

| # | Conflict | Resolution |
|---|---|---|
| C1 | **Perk reroll.** ads R2 "WATCH AD: REROLL PERKS" vs gamer "perk rerolls never sold, no ad reroll" | **Gamer wins.** Paying in attention to fix bad luck on the run's main decision is still selling it, and it breaks future leaderboards. Rerolls come only from an earned Reroll Chip (post-launch Workshop). Delete R2. |
| C2 | **Head start.** ads R3 "ZAP charged + random perk for an ad" vs gamer "Quick Start: earned, never sold" | Delete R3 (it is power for an ad). Keep gamer's earned Quick Start. |
| C3 | **Interstitial timing.** ads: after the WRECKED slow-mo, *before* results; grace of 3 runs; 240 s gap; 4/day. gamer: only on "back to menu", never between death and AGAIN; grace of 8 runs / day 2; 5 min gap | **Launch with no interstitials at all** (ads.md already suggests "off for 2 weeks"). Ads.md's own maths puts interstitials at about $0.002 ARPDAU: a few dollars a month at the expected DAU, against real risk to reviews and D7. If you add them later, use gamer's placement (menu return only) and grace period, ads.md's cap (4/day), and skip anyone under 13. |
| C4 | **Remove Ads vs rewarded.** gamer: Remove Ads = instant claim of rewarded bonuses (same caps). ads: Remove Ads keeps rewarded buttons; a separate $5.99 "Crew Pass" skips them | With no interstitials at launch, a "Remove Ads" SKU removes nothing, which misleads buyers. Replace both with **one "Crew Supporter" SKU ($3.99)**: claim rewarded bonuses without watching (same caps), gold crew paint, and a guarantee of no future interstitials. |
| C5 | **Revive.** ads: 2 hearts + crew repaired. gamer: 3 hearts, crew at 2 | Use gamer's numbers. Also: 1 per run, normal mode only, never in seeded or leaderboard runs. |
| C6 | **Daily ad cosmetic.** ads R5 "Daily Paint Ticket ×3/day" vs gamer "Daily Supply Drop ×1/day"; ads overall cap 8/day | Gamer's 1/day Supply Drop. Rewarded total at launch: revive (1/run) + double scrap (1/run, ≤6/day) + supply drop (1/day) = **at most 13 a day in theory, realistically 2–4.** |
| C7 | **Currency naming.** The "SCRAP MAGNET" perk attracts *hearts* (game.html l.573). Tips call enemy shots "bolts" (l.1673). BOLT is a crew bot. research's #2 name is "Knockbolt" | Currency = **Scrap**. Rename the perk to **Heart Magnet**. Change "bolts" in tips to "shots". Do not use "Bolt" in the title (see §5). |
| C8 | **Age and audience.** viewer: the art reads "all-ages (7+)". gamer: PEGI 7 / E10+, "honest for kids and parents". market and ads: declare 13+. market persona P3 is a 15-year-old portal player. ads: declare 13+ *and* build a neutral age screen | Content **rating** (IARC; likely PEGI 7 / ESRB E10+, "In-game purchases") is separate from the **target audience**. Declaring 13+ while the listing looks like a kids' toy invites a Play rejection (fact 3). **Recommend declaring a mixed audience** (include 9–12) and comply openly: neutral age screen, AdMob only with TFAT for under-13s, non-personalized ads for them, no interstitials for them, no IAP prompts for them (shop only), a parent-readable privacy policy. The code ads.md describes already does this, so the honest declaration costs almost nothing extra. It does limit third-party analytics (see §6). |
| C9 | **SKU count.** gamer lists 12 SKU types; ads adds 2; research recommends one $2.99–4.99 unlock | Launch with **2 SKUs**: Crew Supporter $3.99 and Starter Paint Set $1.99. Add the rest only once there is content to sell. |
| C10 | **Web portal.** market: CrazyGames build in parallel with the closed test. research and market: Poki wants exclusivity. ads/gamer: no web plan | Do not put the full free game on a portal before the Play launch. It cannibalizes the app, the CrazyGames SDK adds another ads and consent path, and it splits a solo developer's attention. After launch, consider a **wave 1–10 web demo** with a Play link. |
| C11 | **UA budgets.** ads: $700–1,000 creative tests. market: $300–500 soft-launch cohort budget, and its own maths says UA cannot pay back (LTV $0.21 < Brazil CPI $0.33) | **One $400–500 budget, with retention measurement as its only purpose.** No creative-scaling plan until D7 ≥ 8% is shown. |
| C12 | **Timeline.** market phase 0 ("launch-ready build" in 4 weeks with a *minimal* meta layer) vs gamer's MVP (about 4–5 months of work) | Use the cut-down MVP in §3. |

---

## 3. Scope reality for one developer

### What the combined reports ask for before launch
Gamer's MVP:
- scrap economy and reward screen
- Garage
- 3 bots with **2 new abilities** (MAGNET HOOK, AFTERBURNER) plus AI support for whichever bots the player did not pick
- Workshop (6 nodes)
- 6 new mechanic perks (Ricochet Fists and Bomb Catcher are new systems)
- missions and streak
- Quick Start
- Play Games achievements
- about 32 cosmetics
- 4+ SKUs
- 3 rewarded placements and interstitials
- an Arena #2 stretch goal

Ads, market and viewer add:
- Gradle or Capacitor migration
- AdMob, UMP consent and an age screen
- analytics and crash reporting
- a capture mode
- camera zoom, enemy contrast and removing the spawn-ring decal
- an icon redesign, 5 screenshots, a feature graphic and a trailer
- localization
- a privacy policy, Data safety form and IARC rating
- the 14-day closed test

Gamer's +1 month list then adds cloud save, leaderboards and a seeded RNG.

**Honest estimate for the whole list: 16–22 weeks full-time** (double it if the work happens on evenings and weekends). The game is one 2.4k-line IIFE with global state and no tests, so every system added makes balance and regression work grow faster than the line count. That is not a launch plan.

### Technical prerequisites (critical path, do these first)
1. **Choose the permanent package name now.** `com.botfight.game` is locked forever after the first upload, even to a closed test. Use a developer namespace that does not depend on the game title (for example `com.<yourstudio>.<shortname>`), so the name decision does not block the build.
2. **New Gradle build.** Recommend **Capacitor**: it has community AdMob and IAP plugins (cordova-plugin-purchase or RevenueCat), and gives an iOS path later. A plain Android Studio wrapper around the existing `MainActivity` is the lighter alternative if iOS is truly off the table. Porting chores:
   - move the back-button and pause hooks (`onAndroidBack`, `onAndroidPause`) to the App plugin
   - keep `mediaPlaybackRequiresUserGesture=false`
   - immersive mode
   - `appCategory="game"`
   - targetSdk 36
   - minSdk rises to about 23–24
   - edge-to-edge insets
   - output an AAB
   - note that the WebView origin changes from `file://` to `https://localhost`, so existing testers' localStorage (best score, settings) is wiped once
   Estimate: **4–6 days**.
3. **Signing.**
   - The current `android/botfight.keystore` exists only on this machine. It is gitignored and uses the script's default password `botfight`, yet the APK built with it is committed (`botfight/BotFight.apk`).
   - Do not reuse it. Generate a fresh **upload key** with a strong password and store it in a password manager plus two offline copies.
   - Enroll in **Play App Signing**, which is mandatory with AABs. Google then holds the app-signing key, and a lost upload key can be reset through support.
   - Anyone who sideloaded the current APK must uninstall it once.
   - Estimate: 0.5 day.
4. **Billing.**
   - PBL 8+.
   - Acknowledge purchases within 3 days.
   - Restore with `queryPurchasesAsync` at every launch. This is the "restore purchases" feature, and it also gives basic protection from tampered localStorage.
   - Plan for refunds and chargebacks. Without a server you cannot revoke a refunded cosmetic, and that is acceptable for cosmetics.
   - Estimate: 3–4 days including Play Console products and license testers.
5. **Ads.** AdMob native SDK through the plugin (not H5 `adBreak`). Add UMP consent (EEA, UK, CH), TFAT for under-13s, and hide rewarded buttons when no ad is loaded. Estimate: 3–4 days.
6. **Start the 14-day closed test in week 2** with the *current* game plus the new build pipeline. The timer only needs an app on the closed track, so ship meta-layer updates to testers during the 14 days. This hides most of the 3–4 week gate behind development time.

### Cut-down Launch MVP (≈ 9–10 weeks full-time, ≈ 5 months part-time)

| Week | Work |
|---|---|
| 1 | Package ID, Capacitor/Gradle, targetSdk 36, AAB, upload key and Play App Signing, Play account, payments profile, trader declaration (business address), privacy policy page. |
| 2 | Upload to closed track, recruit 20–25 testers, IARC rating, draft Data safety form, and start the 14-day clock. Analytics and crash reporting (consent-gated; ad ID off for under-13s). Neutral age screen. |
| 3–5 | **Meta, cut down:**<br>- Scrap and run-end reward screen<br>- Garage with about 12 palette paints and 4 hats<br>- 3 daily missions with a "pause, don't reset" streak<br>- **6 new perks** (16 total; milestone unlocks)<br>- **one** new playable bot (BOLT with MAGNET HOOK)<br>- Quick Start<br>- rename Heart Magnet<br>- best-wave milestones (local achievements, no Play Games Services) |
| 6 | Viewer's first-impression fixes: camera zoom on phones, enemy contrast (red or purple accents), remove the spawn ring, `?capture=1` mode. **Boss #2** (rotating bosses), if the week allows; gamer and viewer both flag sameness as the main problem. |
| 7 | AdMob rewarded (revive, double scrap, supply drop), 2 SKUs with PBL 8 and restore. **No interstitials.** |
| 8 | Icon (3 variants for Store Listing Experiments), 5 screenshots, feature graphic, 20–30 s trailer, store listing in EN plus PT-BR/ES (listing only). |
| 9–10 | Tester feedback, low-end device performance, crash fixes, production-access application, open in soft-launch countries. Buffer for Play review. |

**Moved to after launch, in priority order:**
1. ZIP/AFTERBURNER
2. Arena #2
3. Workshop (including the earned Reroll Chip)
4. Daily Challenge with seeded RNG, plus leaderboards and Play Games Services achievements
5. Cloud save. Until then, mirror the save JSON to SharedPreferences through a bridge so Android Auto Backup covers it; `allowBackup=true` is already set. Verify a reinstall restore on a device.
6. Interstitial A/B test
7. More cosmetics
8. Season Pass (not before month 3 *and* only once there is a two-week update cadence)
9. In-game localization
10. Web demo
11. iOS (only if Android D7 ≥ 10%)

**Cut entirely for year 1:** Supporter $9.99, legendary animated skins, arena themes, paid bot unlocks, Crew Pass.

---

## 4. Business realism

**Market's scenarios.** The mechanics are fine: a power-law retention curve with cohorts, and ad plus IAP revenue. The inputs are tilted upward:
- **Retention** is labelled one tier too high. "Base" (D1 35% / D30 4%) is about the top 10% of all mobile games. Getting there with one arena, one boss and a 2-week-old meta layer would be exceptional.
- **Installs:** 75k organic in year 1 with no UA and 15k in month 1 implies a feature or viral spike. Only 2,500 of 190,000 games released in 2025 passed 500k downloads (https://www.pocketgamer.biz/report-only-2500-of-190000-mobile-games-released-in-2025-surpassed-500000-downloads/). The typical no-budget indie launch on Play gets thousands to the low tens of thousands, not 75k.
- **Ad ARPDAU** of $0.015 in "Base" is higher than ads.md's own $0.010 estimate, and that estimate *includes* interstitials. With interstitials off and part of the audience on contextual ads (under 13s), $0.008–0.012 is more realistic.
- **Payers:** 2% of installs × $5 ARPPU with only cosmetics and 2 SKUs at launch is optimistic. 0.7–1.2% is more likely.

**I re-ran market's own model** (`/tmp/claude-0/s/850071032035/scratchpad/critic_tmp/m.py`):

| Scenario | Installs | D1 / D30 (D7 from the curve) | Payer % · ARPPU | Ad ARPDAU | **Year-1 net** |
|---|---|---|---|---|---|
| Floor (median game, little marketing) | 5k | 22% / 0.7% (3%) | 0.5% · $3 | $0.008 | **≈ $150** |
| **Likely** | 20k | 28% / 2% (6%) | 1% · $4 | $0.012 | **≈ $1.6k** |
| Good (top quartile plus a decent clip) | 60k | 33% / 3.5% (9%) | 1.5% · $5 | $0.015 | **≈ $9k** |
| market "Base" | 75k | 35% / 4% (10%) | 2% · $5 | $0.015 | ≈ $13.8k |

Cash costs:
- $25 Play registration
- about $500 for the retention test
- $200–500 for icon and key art
- about $350 for each trademark class filed (estimate)
- a business address or entity (from about $100 a year up to several hundred)

**Realistic year 1: roughly $1–3k net**, close to break-even on cash, with clear upside if retention lands in the top quartile. This is a portfolio piece or hobby income unless one discovery spike happens.

**The biggest lever is D7 retention, fed by content variety, followed by store-page conversion.** Revenue is roughly installs × lifetime days × ARPDAU. Retention multiplies both revenue lines, and it is also what earns Play featuring and the "Good" scenario. Price points and ad placement are second-order: moving ARPDAU by 20% is worth less than moving D7 from 6% to 9%, which roughly doubles lifetime days. So spend effort on a second boss, an arena and the viewer's readability fixes, and use the money on store assets and short videos, not on more SKUs.

---

## 5. Names

Searches (Dec 2026): general web, exact-phrase, plus Steam, itch and store terms through search. Direct Play and itch.io fetches were blocked, so **this is not a store search and not legal clearance.**

| Name | Findings | Risk |
|---|---|---|
| **Sparkfist** | No game or app found. Nearest: "Spark Fist" is a Pathfinder 2e feat name (Paizo rules text, not a product), and **Spartan Fist** is a 2018 Steam first-person *punching roguelite* (https://mobygames.com/game/109467/spartan-fist). Research also found only unrelated SPARKFISH and SPARKFIT marks. | **Low.** Spartan Fist is the only real neighbour: same "fist" plus roguelite space, but a clearly different word. |
| **Knockbolt** | No game, app or brand. The only results were lockbolt and knob-bolt hardware. | Low legal risk. **Weak brand:** "bolt" search results are flooded by nuts-and-bolts puzzle games. Research itself advised against Bolt-led names (Bolt Pit; Scrap Riot's hero is "Bolt"). It also names the game after a sidekick, BOLT. |
| **Wreck Crew** | No exact game. But Nintendo's **Wrecking Crew** (NES 1985, still in its back catalogue), an Android idle game "Wrecking Crew" (https://sourceforge.net/app/wrecking-crew/android/), several "WRECKING CREW" trademark filings including Class 41 (https://trademarks.justia.com/850/02/wrecking-crew-85002447.html), and Amazon's Momoa/Bautista film **The Wrecking Crew** (Prime Video, 28 Jan 2026), which dominates search. | **Medium-high.** It is a near-descriptive phrase, so hard to register and hard to find in search, and it sits next to a Nintendo title. |
| Knuckle Bots | Exact name not found. viewer found a cancelled itch "Knockbots". Descriptive. | Low legal risk, weak distinctiveness. |
| Scrapknuckle | Exact name not found. **ScrapBots** (Steam, free, a SCAD student *robot melee brawler*) is close in concept. | Low-medium. 12 letters, a bit hard to read. |
| Gearfist | Exact name not found. "Gear Fights!" is on Play. | Low-medium. |
| Overclank | Exact name not found. "Clank" brings Ratchet & Clank (Sony) and Clank! to mind. | Medium (brand association). |

**Verdict: Sparkfist.**
- It is the only shortlisted name that is distinctive (a made-up compound you can own in search, a domain and handles), clean in every check, short (9 letters), and fits the game: punch plus the ZAP shockwave.
- It is kid-safe and works as an orange fist-and-spark icon.
- Its weakness is that "robot" and "crew" are not in the name. Put them in the store title: **"Sparkfist: Robot Crew Brawler"** (29 characters, within Play's 30).
- Wreck Crew scores best on vibe, but you cannot own it.
- Before committing:
  - USPTO, EUIPO and WIPO searches in Classes 9 and 41
  - a Play and App Store search on a phone
  - domain and @handle checks
  - an optional PickFu test of Sparkfist vs Gearfist vs Knuckle Bots

---

## 6. Missing pieces

| Area | Gap | Do this |
|---|---|---|
| Privacy policy | No one owns it | A hosted HTML page (not a PDF), linked from the Play listing **and inside the app**. Name every SDK (AdMob, UMP, analytics, crash reporting, billing), what each collects, the under-13 handling, a contact address, and deletion requests (none if there are no accounts). |
| Data safety form | Never mentioned | Declare: Device or other IDs (ad ID, app set ID), App activity and interactions, Diagnostics (crash logs), Purchase history (if you use RevenueCat). Collected *and* shared (advertising). Encrypted in transit. No account deletion is needed (no accounts). Must match the SDKs' own disclosure pages. |
| Consent / GDPR | Only mentioned for ads | UMP for EEA/UK/CH. Gate analytics on consent where required. Treat EEA users under the national digital-consent age (13–16) as children for ads. COPPA: no persistent IDs for under-13s. |
| Analytics | "GameAnalytics or Firebase" | One SDK. Firebase Analytics plus Crashlytics with ad-ID collection off for child users is the path of least resistance. You need D1/D7 cohorts, runs per day, wave reached, and rewarded opt-in. **Play Console vitals alone cannot give D7.** |
| Content rating (IARC) | Mentioned in one line | Fill in the questionnaire honestly: cartoon violence, in-app purchases, ads, no user interaction, no gambling. Expect PEGI 7 / ESRB E10+ or similar. |
| Trader status / legal entity / taxes | **Missing, and a blocker** | Declare trader status. Your address and phone go public, so consider a virtual business address or LLC/Ltd before monetizing. Payments profile, tax forms (W-8BEN/W-9) and a bank account. Google remits VAT/GST in most countries. Report income locally. |
| Customer support | Missing | A dedicated support email (a required Play field), an FAQ ("restore purchases", "lost progress"), a Discord. Reply to every review in the first 90 days, as market suggests. |
| Refunds | Missing | Play handles them (users can self-refund in roughly the first 48 hours). Acknowledge purchases or they are auto-refunded after 3 days. Accept that refunded cosmetics cannot be revoked without a server. |
| Cloud save / restore | Moved to "+1 month" | At launch: restore purchases through PBL, plus save data mirrored into SharedPreferences for Auto Backup (verify by reinstalling on a device). Play Games Services Saved Games comes later. The Capacitor plugins for it are unofficial and lag behind (https://github.com/openforge/capacitor-game-connect), which is another reason to defer it. |
| Localization | Planned after launch | Store listing in PT-BR/ES/ID/DE at launch (cheap). In-game text is drawn on the canvas, so put strings in one table now even if only English ships. |
| Accessibility | Existing settings are good: shake, vibration, left-handed | Add: a reduced-flash option (the white "BAM" flash and screen shake; photosensitivity), telegraphs that do not rely on red alone (shape or "!" already helps), a hold-vs-toggle option for HIT, and a UI scale option. Say so on the store page. |
| Piracy / APK sideload | Not addressed | The whole game is a readable `index.html` inside the APK, so it is trivially extractable and localStorage is editable. Accept this: entitlements come from PBL, everything sold is cosmetic, and the Play Integrity API is not worth it yet. Stop distributing loose APKs: developer verification (BR/ID/SG/TH since Sep 2026) and the signing-key change both break them. |
| Large screens | Missing | `android:appCategory="game"`, and test on a tablet emulator. |

---

## 7. What is solid (keep it)
- The fairness rules (gamer §3 "Never sold", no loot boxes, no energy timers, no fake timers). These are the brand, and the planned EU loot-box and PEGI changes back them.
- AdMob only with no MAX, and the native bridge instead of H5 (ads A1). Correct and well reasoned.
- Research: comps, benchmarks and name long-list, with honest "(est.)" tags and source caveats.
- Market's UA rule (LTV ≥ 1.2× CPI) and its own admission that the base case does not support UA.
- Viewer's first-impression critique (camera too far out, enemies with low contrast, an icon that looks like a chatbot app). This is the cheapest uplift to store conversion in the whole plan.
- The honest-creative standard in ads B4. Real gameplay only.

## 8. The 5 most important fixes
1. **Clear the store blockers first:** a permanent package ID independent of the name, a Capacitor/Gradle AAB, targetSdk 36 plus `appCategory="game"`, PBL 8, a new upload key with Play App Signing, and the trader declaration with a non-home address.
2. **Cut the MVP to the roughly 10-week plan:** 1 new bot, 6 perks, missions, a cosmetics-only Garage, revive and double scrap, 2 SKUs, no interstitials, no Workshop or Play Games Services or cloud save. Start the 14-day closed test in week 2 and run it alongside development.
3. **Remove the ad reroll and the ad head start**, and merge Remove Ads and Crew Pass into one "Crew Supporter" SKU.
4. **Declare a mixed audience honestly** (the art is 7+). Comply with a neutral age screen, TFAT, and no ads tracking and no upsells for under-13s.
5. **Re-plan the money around retention:** relabel the scenarios (likely year 1 is about $1–3k), use soft launch only to measure D7, and spend the next effort on a second boss or arena plus viewer's readability and icon fixes rather than more SKUs.
