# Ads plan: in-game ad monetization and user-acquisition creatives

Owner: AD agent. Game: working title "Bot Fight" (rename pending). Date: 2026-12-06.
Inputs: GAME_BRIEF.md, the game played with Playwright (auto-play bot, waves 2 to 9), and web research (sources at the end of each section).
Frames: 6 real gameplay frames plus one 9:16 crop test, in `/tmp/claude-0/s/850071032035/scratchpad/biz/adframes/`. They are listed in section B0.

Research caveat: fetching pages failed because support.google.com and tenjin.com are blocked by this session's network. Every fact below comes from search-result summaries of the cited URLs. Confirm the Google Play policy wording on the live Help Center pages before launch.

---

## TL;DR

- **Ad stack:** Google AdMob only at launch, with no third-party mediation. The game calls it from JavaScript through a small native bridge (or the Capacitor AdMob plugin). Add AdMob mediation partners (Unity Ads, Liftoff/Vungle and similar, Families-certified versions only) after DAU passes about 5k. **Do not use AppLovin MAX.** Its terms forbid initializing the SDK for any user who is a child, and a cartoon robot game will have some.
- **Placements:**
  - Rewarded ads, always opted into: revive, perk reroll, head start, and a daily cosmetic ticket.
  - At most one interstitial, only at the game-over break, with strict caps, and switched off for new players.
  - No banners.
- **Remove Ads:** a $2.99 one-time purchase. It removes interstitials for good and adds a cosmetic paint. Rewarded ads stay available and opt-in.
- **User acquisition:** 8 honest-gameplay video concepts. The strongest are "ZAP Clears the Room" (satisfying/ASMR), "Don't Let ZIP Die" (near-miss) and "BOSS WAVE" (spectacle). The game is already a 180 KB single HTML file, so a playable ad is cheap to make.
- **Testing:** about $50 to $100 per creative in a low-CPI geo. Pick winners by IPM, then confirm them in tier 1. Kill/scale rules are in section B6.

---

# A. In-game ad monetization

## A1. Ad SDK and mediation for an HTML5-in-WebView Android app

### Constraint found in the repo
The current APK is built **without Gradle** (`android/build_apk.sh` uses aapt2, javac and dx against android-23). That build cannot pull in the Google Mobile Ads SDK, which is a Maven/AAR dependency with many transitive libraries. Google Play also needs an AAB for new apps. **Prerequisite for any ad SDK:** move the wrapper to a Gradle project, either Android Studio with the existing one-activity WebView or Capacitor. Expect the app to grow from 132 KB to several MB. This affects the tech/launch plan, so flag it to whoever owns the build.

### Options compared

| | **Google AdMob (GMA SDK)** | **AppLovin MAX** | **Unity LevelPlay (ironSource)** |
|---|---|---|---|
| Works with an HTML5 game in a WebView | **Yes, two ways.** (1) H5 Games Ads / Ad Placement API: the game calls `adBreak()` in JS, and the app registers the WebView with `MobileAds.registerWebView()` and passes AdMob unit IDs. Android only. (2) Native SDK plus a JS bridge, or the maintained `@capacitor-community/admob` plugin (rewarded and interstitial on Android). | Native SDK only. Needs your own JS bridge. No official WebView/H5 path. | Native SDK only. No official Cordova/Capacitor plugin. The only Capacitor wrapper found is an unofficial community package at v0.1.x. |
| Kids / Families | Built in: tag for age treatment (TFAT, which replaced TFCD), max ad content rating G or PG. When a Play app targets only children, AdMob automatically blocks ad sources that are not Families self-certified. With GMA 20.6.0+, the ad ID is not sent on child-tagged requests. | **Not allowed.** Child-directed Play apps under the Families policy may not use AppLovin at all. In mixed or general-audience apps you may not initialize the SDK for any user who is a child, and `setIsAgeRestrictedUser` is no longer supported. | Supported. App-level setting (child-directed, not, or mixed) plus per-user COPPA flags in mixed-audience apps. Has a Google "Designed for Families" flag. |
| Fill and eCPM for a small indie | Good fill everywhere, including tier 3. Higher eCPMs come later from mediation/bidding. | Best-in-class bidding, but only worth it at scale. | Strong for games, but only worth it at scale. |
| Effort for a solo developer | Lowest: one SDK, plus Google's UMP consent form for GDPR. | Medium to high, and needs an age gate that blocks the SDK for children. | Medium to high, and needs a bridge. |

### Google Play Families policy and COPPA

- **Target audience decides almost everything.** Play Console asks for target age groups.
  - If you include **only children**, you may only use ads SDK versions that have self-certified Families compliance.
  - If you include **children and older users** (mixed audience), you must show a **neutral age screen**, and children may only see non-personalized ads. A neutral age screen does not encourage lying, so the birth date must not be pre-filled to a passing age.
  - Families apps are capped at **G-rated** ads. Mixed-audience Families apps are capped at **PG**.
- **Families Self-Certified Ads SDK Program:** certified SDKs must watermark or otherwise identify their creatives, and certification can be revoked. Help Center pages disagree on whether the program is accepting new SDKs, so check the live list and the SDK Index before adding any mediation adapter.
- **COPPA:** the FTC's amended rule took effect on June 23, 2025, and the compliance deadline was **April 22, 2026**. It is now enforced. Changes include new parental-consent methods and a required written data-security program. For a game with no accounts, the practical rule is: **for users under 13, send no persistent identifiers for ads and show contextual ads only.**
- **Rewarded ads under Google's H5/Ad Placement policy:** a rewarded ad may only be served after the user actively opts in, separately for each ad. Automatic opt-in to rewarded ads is not allowed.
- **Consent in WebViews:** the WebView API for Ads does **not** pass app-level IAB TCF or CCPA consent to tags inside the WebView. If you use the H5 `adBreak()` path in the EU, collect consent with the native UMP SDK and confirm how that consent reaches the requests. This favours the native-bridge path, where the native SDK makes the ad requests itself.

### Recommendation

**AdMob only, called from the game's JS through a native bridge. No mediation at launch.**

1. **Policy safety.** One SDK, Google's own, with first-class child treatment. It removes the AppLovin problem completely, because a kid-friendly cartoon brawler will have under-13 players whatever the target audience says.
2. **Effort.** Rewarded and interstitial ads only need about four JS→native calls: `loadRewarded`, `showRewarded(placement)` → `onReward`, `loadInterstitial`, `showInterstitial`. Prefer the **native bridge** (or Capacitor plugin) over H5 `adBreak()`. It gives reliable reward callbacks, works with the UMP consent flow, and the H5 path's policy pages are still marked beta.
3. **Fill.** AdMob fills tier 2 and tier 3 well, where most of an indie's installs will come from.

**Audience setting.** Declare **13+** as the target audience in Play Console. Still implement a **neutral age screen** on first launch: one question, birth year, with no default value. Then:
- Under 13: TFAT = child, max rating G, no personalized ads, and hide the Remove-Ads upsell prompt (keep it only in the shop).
- 13 and older: UMP consent where it applies, max rating **PG** for everyone, to keep a kid-friendly brand safe.

This keeps the option of a later mixed-audience or "Designed for Families" listing without a rewrite. If Play review decides the store listing appeals to children, switch the target audience to mixed. The code already behaves correctly.

**Later (DAU above about 5k):** turn on **AdMob mediation** with bidding from Families-certified adapter versions (for example Unity Ads, Liftoff/Vungle, and others on the current certified list). Use AdMob's own mediation, not MAX, for the reason above.

**Offline.** The game is offline-first. Rewarded buttons must only appear when an ad is loaded. If nothing loaded, hide the button rather than show a dead one, and never block play.

Sources (A1):
- [AdMob WebView API for Ads](https://developers.google.com/admob/android/webview/api-for-ads)
- [Ad Placement API (H5 Games Ads)](https://developers.google.com/ad-placement/apis)
- [Ad Placement example](https://developers.google.com/ad-placement/docs/example)
- [H5 Games Ads](https://www.google.ca/adsense/start/h5-games-ads/)
- [Ad Placement API rewarded policy](https://support.google.com/adsense/answer/9959170)
- [AdMob child-directed / TFAT](https://support.google.com/admob/answer/6223431?hl=en)
- [Play Families policy](https://support.google.com/googleplay/android-developer/answer/9893335?hl=en)
- [Families Self-Certified Ads SDK policy](https://support.google.com/googleplay/android-developer/answer/12918983)
- [Self-certified SDK list](https://support.google.com/googleplay/android-developer/answer/12955712?hl=en-AU)
- [Families Ads Program](https://support.google.com/googleplay/android-developer/answer/9283445)
- [AppLovin privacy (kids)](https://support.applovin.com/en/max/unity/overview/privacy)
- [AppLovin privacy (developers.axon.ai)](https://developers.axon.ai/en/max/unity/overview/privacy)
- [Kidoz on AppLovin's change](https://kidoz.net/blog/navigating-the-applovin-decision-a-guide-for-developers-with-kids-and-mixed-audiences) (secondary)
- [Unity LevelPlay child-directed apps](https://docs.unity.com/en-us/grow/levelplay/platform/legal-resources/children-child-directed-apps)
- [Unity Ads child data laws](https://docs.unity.com/en-us/ads-android/latest/privacy/developer-consent/frameworks/child-data-laws)
- [capacitor-levelplay-ads (unofficial)](https://www.pkgstats.com/pkg:capacitor-levelplay-ads)
- [@capacitor-community/admob](https://socket.dev/npm/package/@capacitor-community/admob)
- [Capawesome AdMob plugin](https://capawesome.io/docs/sdks/capacitor/admob/)
- [COPPA amended rule, Federal Register](https://www.federalregister.gov/documents/2025/04/22/2025-05904/childrens-online-privacy-protection-rule)
- [Toy Association: compliance date April 22](https://www.toyassociation.org/PressRoom2/News/2026-News/updated-coppa-rule-requirements-take-effect-april-22.aspx)
- [Davis Polk on enforcement](https://www.davispolk.com/insights/client-update/ftc-prioritizes-coppa-enforcement-new-compliance-obligations-take-effect)

## A2. Placement plan

Rules for all placements:
- Never during a run, and never on the perk-pick screen as a forced ad.
- No full-screen ad at the start of a run. Google's disruptive-ads policy bans full-screen ads that appear unexpectedly at the start of a level or content segment, and interstitials during gameplay that can't be closed within 15 seconds. Opt-in rewarded ads are exempt.

### Rewarded (opt-in; every ad is a separate tap on a clearly labelled button)

| # | Moment in the game | Offer (button text) | Cap | Fairness note |
|---|---|---|---|---|
| R1 | **WRECKED screen** (game over) | "WATCH AD: SECOND WIND". Revive with 2 hearts, crew repaired, 2 s of invulnerability. | **1 per run** | Single-player with only a local best, so not pay-to-win. If online leaderboards come later, flag revived runs or keep them off the competitive board. |
| R2 | **Perk-pick screen** (after odd waves) | "WATCH AD: REROLL PERKS". New set of 3 cards. | **1 per run** | A choice, not power. Players control the perk pick, so this is low-risk. |
| R3 | **Main menu, before FIGHT** | "WATCH AD: HEAD START". Start the run with ZAP fully charged plus one random perk. | **1 per run, 3 per day** | Small edge. Not shown in the first 2 sessions, to protect the tutorial. |
| R4 | **Results screen** (only if meta-currency/scrap is added; coordinate with the IAP/economy agent) | "WATCH AD: DOUBLE SCRAP" | **1 per run** | Only once an economy exists. |
| R5 | **Garage/skins screen** (if cosmetics are added) | "DAILY PAINT TICKET": an ad unlocks one step toward a cosmetic. | **3 per day** | Cosmetic only. |

Overall cap: **8 rewarded ads per user per day**, then hide the buttons. Show the reward before the tap (icon plus text). Never auto-play an ad after the previous one. If the ad fails to load, hide the button.

### Interstitial: yes, but sparing, and launch it switched off

| Rule | Value |
|---|---|
| Where | **Only** the game-over transition: after the WRECKED slow-mo ends and before the results panel. That is a natural break. Never when the player taps "AGAIN" or FIGHT. |
| New-player grace | None in the first **3 runs** and none on day 0. |
| Frequency | At most 1 per **3 runs**, at least **240 s** since the last full-screen ad of any kind (rewarded included), and at most **4 per day**. |
| Skip conditions | The player watched a rewarded ad this run; the run lasted under 60 s (rage-quit protection); the player owns Remove Ads; the user is under 13 (optional, recommended for goodwill). |
| Format | Skippable within 5 s (well under Google's 15 s limit). Prefer static or skippable video units. |
| Rollout | Launch with interstitials **off** for about 2 weeks to get baseline D1/D7 retention. Then A/B test: no interstitials vs. the caps above. Keep them only if D7 drops by less than about 1 point and ARPDAU goes up. |

### Banners: no

- The game is landscape and full-screen. The virtual stick and the HIT/DASH/ZAP buttons sit at the bottom corners, and a banner would overlap the controls or the arena. Ads placed where they cause accidental clicks are a policy risk for AdMob.
- Banners pay the least (tier-1 eCPM well under $1, tier 3 a few cents). In a 3 to 8 minute session that's pennies per thousand players.
- They cheapen the "juicy, premium-feeling" look.
- If you ever need one, put it only on the results or menu screen, never in play. It isn't worth it at launch.

### Expected eCPM (directional; Android; vendor benchmarks disagree several-fold)

| Tier (examples) | Rewarded video | Interstitial | Banner |
|---|---|---|---|
| **Tier 1** (US, UK, DE, CA, AU) | **$10 to $25**. US Android rewarded was $16.49 in Appodeal's Q4 2024 report. Vendor guides cluster at $15 to $30. | about $6 to $15 (est.). Appodeal: "somewhat lower than rewarded". | about $0.3 to $1 (est.) |
| **Tier 2** (BR, MX, PL, TR, SEA-upper) | **$2 to $8**: about 30 to 60% below tier 1. Brazil is cited at $1 to $3 (maf.ad) and $3 to $6 (applixir). | about $1.5 to $5 (est.) | about $0.1 to $0.4 (est.) |
| **Tier 3** (IN, ID, PH, PK, EG) | **$0.3 to $3**. India Android is cited at $0.30 to $1.00 (maf.ad); India/Indonesia at $1 to $3 (coreloops, applixir). | about $0.3 to $1.5 (est.) | under $0.1 (est.) |

Rows marked "est." are my estimates, scaled from the rewarded figures. No cited source gave those cells. Under-13/child-directed traffic gets contextual ads only, which in my experience pay noticeably less. I could not find a source for that, so treat it as an assumption.

**Illustrative ARPDAU (estimate).** Assume 1,000 DAU split 30% tier 1, 30% tier 2, 40% tier 3, with 1.2 rewarded and 0.5 interstitial impressions per DAU.
- Blended rewarded eCPM is about $6.6, giving about $7.9 per day.
- Blended interstitial eCPM is about $4.2, giving about $2.1 per day.
- Total ARPDAU is about $0.010, or roughly $300 a month per 1,000 DAU.

Ads alone won't fund paid UA at tier-1 CPIs. Plan on organic growth plus IAP.

Sources (A2):
- [Play Ads policy (disruptive ads)](https://support.google.com/googleplay/android-developer/answer/9857753?hl=en)
- [Better Ads Experiences policy](https://support.google.com/googleplay/android-developer/answer/12271244)
- [TechCrunch on the 2022 change](https://techcrunch.com/2022/07/28/google-announces-new-play-store-policies-around-intrusive-ads-impersonation-and-more/)
- [Appodeal Q4 2024 eCPM report](https://appodeal.com/the-mobile-ecpm-report-updated-q4-2024-view) and [PDF](https://appodeal.com/wp-content/uploads/2025/03/Quarterly_Mobile_eCPM_Report_-_Q4_2024.pdf)
- [Playwire AdMob eCPM benchmarks](https://www.playwire.com/blog/admob-ecpm-benchmarks-what-publishers-should-expect)
- [maf.ad on mobile ads eCPM](https://maf.ad/en/blog/mobile-ads-ecpm/)
- [Coreloops: Ad Revenue in Mobile Games](https://coreloopsconsulting.substack.com/p/ad-revenue-in-mobile-games)
- [applixir](https://www.applixir.com/?p=3213)
- [Playio 2026 benchmarks](https://blog.playio.co/mobile-game-ecpm-benchmarks-2026) (column alignment unclear, not relied on)

## A3. Remove Ads purchase and how it interacts with rewarded ads

**Product:** "NO ADS + GOLD PAINT". Non-consumable, **$2.99** (A/B test $2.99 vs $3.99 after launch). Restorable through Play Billing.
- **Removes:** all interstitials (and any future banner) permanently.
- **Keeps:** every rewarded button, still opt-in. The industry norm is that "No Ads" removes only forced formats and rewarded ads stay because they're optional. Unity also notes rewarded ads support retention for non-payers.
- **Adds value, so it isn't only "less annoying":** an exclusive **gold paint job** for YOU, a small "SUPPORTER" tag on the results screen, and a thank-you toast. Cosmetic only.
- **Optional later SKU (coordinate with the IAP agent):** "Crew Pass" at about $5.99. Includes NO ADS, gives rewards R2, R3 and R5 **without watching** (R1 revive stays ad-or-skip, 1 per run either way), plus 2 cosmetics. Ship it only if data shows heavy rewarded viewers. It is the classic "ad-skip" upsell, and fair here because play is single-player.

**When to offer it:**
- Always in the shop/settings.
- Once per day at most, as a quiet line on the results screen **right after an interstitial played**: "Skip these for good: $2.99".
- Never as a pop-up during or before a run, and never to users who said they're under 13.

**Interaction rules:**
- If interstitials are off (the first 2 weeks, or under-13s), Remove Ads has little to remove. Sell it as a **supporter pack** (the gold paint is the hook) and **don't show the upsell line**.
- Buying it never changes rewarded caps or rewards. It only stops forced ads.
- Meta's guidance: treat Remove-Ads buyers as payers and show them other IAP offers.

Sources (A3):
- [Rollic "No Ads" scope](https://rollic.helpshift.com/hc/en/4-rollic/faq/387-why-am-i-still-seeing-ads-after-purchasing-the-no-ads-option)
- [Unity rewarded ad systems](https://unity.com/pt/blog/rewarded-ad-systems)
- [Unity: IAP to hybrid monetization](https://unity.com/en/blog/iap-to-hybrid-monetization)
- [Meta monetization best practices](https://developers.facebook.com/documentation/games/monetize/best-practices)

---

# B. User-acquisition creatives

## B0. Real gameplay frames captured (Playwright, unmodified game)

All are in `/tmp/claude-0/s/850071032035/scratchpad/biz/adframes/`. The frames were played by a scripted bot on a scratchpad copy of `index.html` with one read-only hook added to read game state. Rendering and gameplay are unchanged.

| File | Moment | Use in |
|---|---|---|
| `01_boss_wave_banner.png` | "BOSS WAVE" title over the 3-bot crew, wave 5 start | V3 hook, store shot 3 |
| `02_boss_enraged_pow.png` | Boss phase 2: red roar ring, "POW!" on the boss, "BOSS ENRAGED!" | V3, V7, static S5 |
| `03_zap_shockwave_crowd.png` | ZAP shockwave ring with enemy debris flying, wave 6 | V1 hook, icon reference, store shot 1 |
| `03b_zap_vertical_9x16_crop.png` | Same frame center-cropped to 9:16: still reads well | Proves a vertical crop works |
| `04_zap_pow_combo.png` | ZAP plus "POW!" combo pop, heart drop, shooter beam, wave 8 | V5, store shot 2 |
| `05_repair_downed_buddy.png` | "REPAIRING" ring on a downed crewmate mid-fight, "POW!", toast "ZIP IS DOWN" | V2, store shot 4 |
| `06_bomber_fuse_blast_radius.png` | Bomber fuse with its red blast circle filling, near ZIP; "POW!" nearby | V4, playable P3 |

**Vertical (9:16) production note.** The game is landscape-only, but the camera follows the player, so a center crop on YOU keeps the action (see 03b). For each concept use one of three layouts:
- (a) a follow-cam crop,
- (b) "stacked": landscape gameplay in the middle third, with the hook text above and the CTA/logo below,
- (c) a real phone held in landscape, filmed or screen-recorded, to show the touch controls (good for TikTok).

**Ask the owner** for a capture build flag (for example `?capture=1`: hide HUD and tutorial toasts, pick the camera zoom, record at 60 fps, optional fixed seed). Tutorial hint bars such as "ZAP IS CHARGED! Press L..." show keyboard text and should not appear in mobile ads.

## B4. Eight short video concepts (15 to 30 s; 9:16 plus 16:9)

**Honesty standard for all 8:** real captured gameplay of the shipping build, played on a phone (touch UI visible or hidden). Allowed edits: cuts, zoom/crop, speed ramps, text overlays, music. **No mock-ups, fake fail puzzles, or features the game lacks.** Each concept is labelled **HONEST**. Where a concept needs a lucky or skilful moment, it says "best-of takes". That's still real play, just recorded many times.

---

**V1. "ZAP CLEARS THE ROOM"** (satisfying/ASMR hook). 15 s. HONEST. Frames 03, 03b.
- **0 to 2 s hook:** close crop. A tight ring of 6 to 8 red-eyed bots closes in on the orange robot. The ZAP button glows. Silence except a rising charge hum. Text: "wait for it…"
- 2 to 4 s: ZAP. White/orange shockwave, everything blown outward as debris. Heavy bass "thoom", metal clatter. Hit-stop plays at real speed, then a 0.5× replay.
- 4 to 10 s: three more ZAPs from different waves, each bigger, with the MEGA ZAP perk. Sound only: crunch, clank, debris tinkle (the ASMR beat).
- 10 to 13 s: a quick perk card "MEGA ZAP +30% radius" is picked and the next ZAP fills the screen.
- 13 to 15 s end card: logo, "Charge it. Release it.", CTA "PLAY FREE".
- Audio: the game's synth SFX are thin for ASMR. Layer foley (metal scrap, sub thump) in the edit, and ideally upgrade the in-game SFX so the game matches the ad.

**V2. "DON'T LET ZIP DIE"** (near-miss / rescue hook). 20 s. HONEST (best-of takes). Frame 05.
- **0 to 2 s hook:** ZIP (yellow) collapses. "REPAIR ME" appears over it, grunts close in. Text: "ZIP is down. 2 seconds to save him."
- 2 to 6 s: the player dashes through a lunge (i-frames flash) and stands next to ZIP. The "REPAIRING" ring fills while the player swats a bullet away.
- 6 to 8 s: the ring completes at the last moment. ZIP pops back up and immediately punches the grunt off you.
- 8 to 16 s: all three bots fight back to back, POW/BAM/WHAM pops, wave cleared, everyone heals a heart.
- 16 to 20 s: end card, "Never leave a bot behind.", "PLAY FREE".

**V3. "BOSS WAVE"** (spectacle hook). 25 s. HONEST. Frames 01, 02.
- **0 to 2 s hook:** the screen shakes, the "BOSS WAVE" banner slams in, and the giant boss drops in on its spawn beam beside three tiny bots. Text: "Wave 5. Something BIG."
- 2 to 8 s: the boss charges down a red lane. The player dashes sideways and the boss smashes into a pillar (real mechanic: stunned). Text: "Make it hit the wall."
- 8 to 14 s: punch-combo flurry on the stunned boss, 3rd-hit heavy "KRAK!". The boss health bar drops.
- 14 to 19 s: "BOSS ENRAGED!" Red roar ring shoves the crew back and bullet rings spiral out. The player weaves through.
- 19 to 23 s: final hit, in-game slow-mo boss kill, debris everywhere.
- 23 to 25 s: end card, "Every 5th wave.", "PLAY FREE".

**V4. "ONE SECOND TOO LATE?"** (fail/near-miss hook, bombers). 20 s. HONEST (best-of takes). Frame 06.
- **0 to 2 s hook:** a bomber's red blast circle is almost full under the player. Freeze-frame. Text: "Dash or die?"
- 2 to 4 s, take A (fail): the player hesitates, BOOM, screen shake, hearts lost. Text: "❌"
- 4 to 7 s, take B (save): the same setup, the player dashes out on the last frame, and the explosion catches two grunts instead. Text: "✅"
- 7 to 15 s: chain. The player punches a bomber into a crowd, its blast sets off another, scrap rains down. Text: "…or use them."
- 15 to 20 s: end card, "Knock them out first. Or don't.", "PLAY FREE".
- Note: the chain is real. I checked the code. A bomber scrapped by the crew pops harmlessly for the crew. Its blast does 2 damage to every enemy within the blast radius, and any bomber it kills blasts in turn. Capture a real chain with best-of takes; don't composite one.

**V5. "POW COMBO"** (rhythm/satisfying). 15 s. HONEST. Frame 04.
- **0 to 2 s hook:** three punches cut on the beat, pop text "POW!", "BAM!", then "WHAM!" as the 3rd heavy hit sends a bot flying into a wall. Text: "Every 3rd hit hits DIFFERENT."
- 2 to 10 s: a montage of 3rd-hit knockouts cut to the music beat: bots flying, debris, screen shakes. Text counter "x12… x20… x31".
- 10 to 13 s: a bullet is punched out of the air (real mechanic). Text: "yes, you can punch bullets."
- 13 to 15 s: end card, "PLAY FREE".

**V6. "WRECKED AT WAVE 9"** (fail hook / challenge). 20 s. HONEST.
- **0 to 2 s hook:** the "WRECKED" screen with stats, then a hard rewind sound. Text: "I got WRECKED on wave 9. You?"
- 2 to 15 s: the run sped up from wave 1 to wave 9. Perk cards are picked, the crew grows tougher, and each new enemy type gets a 1 s label (grunt, shooter, brute, bomber, boss). The last 3 s are real speed as the player is overwhelmed.
- 15 to 20 s: end card, "Beat my wave 9.", "PLAY FREE".

**V7. "1 HUMAN-CONTROLLED BOT + 2 AI BUDDIES vs EVERYTHING"** (squad/character hook). 30 s. HONEST.
- **0 to 2 s hook:** a name-card freeze on each bot. "YOU" (orange), "BOLT" (teal), "ZIP" (yellow). Text: "Meet the crew."
- 2 to 10 s: BOLT tanks a brute, ZIP finishes a shooter, YOU ZAPs the crowd. Each with a one-word label: "TANK", "FAST", "YOU".
- 10 to 20 s: the crew-repair moment, then CREW ARMOR perk picked, then the whole crew healed.
- 20 to 27 s: boss enraged ring; the three of them survive it.
- 27 to 30 s: end card, "Your crew. Your fight.", "PLAY FREE". Landscape version for YouTube/AdMob inventory.
- Note: crew roles are lightly stylized. Only label roles the AI actually plays. Check in the build.

**V8. "WAVE 1 vs WAVE 15"** (progression/build hook). 15 s. HONEST.
- **0 to 2 s hook:** split screen. Left: wave 1, a few grunts, small punches. Right: wave 15, maxed perks, huge MEGA ZAP, shock dash. Text: "Wave 1 vs Wave 15".
- 2 to 11 s: four quick perk-card beats (PUNCH SPEED, HEAVY HANDS, MEGA ZAP, SHOCK DASH), each followed by the effect in gameplay.
- 11 to 15 s: end card, "Pick 1 of 3. Every run is different.", "PLAY FREE".

**Order to make first:**
1. V1 (easiest to capture, strongest satisfying hook).
2. V2 (emotional near-miss and the game's unique mechanic).
3. V3 (spectacle).
4. V4 and V6 (fail hooks).

## B5. Static and playable ads, store screenshots, icon

### Five static or playable ad ideas
- **P1. Playable "ZAP!"** (15 to 25 s, MRAID).
  - The orange bot stands in the arena while grunts walk in. A pulsing hand says "HOLD to punch". After 3 to 4 hits the ZAP button glows: "TAP ZAP!" Shockwave, crowd cleared, end card "PLAY FREE".
  - Built from the real game code (the shipping `index.html` is only 180 KB, so it easily fits the **5 MB single-HTML** limit for Unity Ads and AppLovin). Google Ads App campaigns take a **.zip up to 5 MB**.
  - Unity requires MRAID 3.0 in current docs; AppLovin requires MRAID 2.0. Strip the tutorial, add an `mraid.open()` store link.
- **P2. Playable "Save ZIP"** (20 s). ZIP is down with grunts approaching. Drag the robot next to ZIP to fill the repair ring, then tap HIT to push grunts back. Win when ZIP stands up; fail if the ring isn't filled within 8 s. Both outcomes end on the CTA. Tests the "rescue" emotion from V2.
- **P3. Static "DASH OR DIE?"** Frame 06 with a big red circle, arrow, and 2 buttons drawn on the image: "DASH" / "PUNCH". The CTA tap goes to the store. An honest question about a real mechanic.
- **S4. Static "Pick your power"**: three real perk cards (MEGA ZAP, SHOCK DASH, HEAVY HANDS) over a dimmed arena. Headline: "Which one are you picking?"
- **S5. Static boss poster**: frame 02 cropped tight on the enraged boss with three tiny bots in front. Headline: "BOSS EVERY 5TH WAVE". Sub: "Free · No Wi-Fi needed". The game is offline, which is a real selling point in tier-2/3 markets.

### Six store screenshot captions (landscape 16:9; first 3 matter most)
1. "PUNCH. DASH. **ZAP!**" (frame 03, ZAP shockwave)
2. "Every 3rd hit lands **HEAVY**" (frame 04, POW pop)
3. "A **BOSS** every 5th wave" (frame 01/02)
4. "**Repair your crew**, never fight alone" (frame 05)
5. "Pick 1 of 3 perks, **every run is different**" (perk-pick screen; capture it)
6. "Play **offline**, short runs, no account needed" (bomber/arena wide shot, frame 06)

Style: Titan One captions in safety orange (#ff7a1a family) with a white outline on a charcoal band. Captions take at most 20% of the image. Gameplay must be real (the same honesty rule as the videos).

### Icon brief (512×512 Play icon; test 3 variants with Play Console Store Listing Experiments)
Constant across all three: charcoal background with a subtle hazard-stripe edge or corner, chunky cartoon shading matching the in-game robots, no text (the name is still pending), and readable at 48 px.
- **Icon A, "Hero punch":** the orange YOU robot's face at 3/4 view filling 70% of the icon, one fist punching toward the viewer with a "POW" starburst behind it, determined eyes. Tests character appeal.
- **Icon B, "ZAP":** the YOU robot in the center with a bright orange/white shockwave ring bursting out and tiny enemy bots flying off the edges (the frame 03 moment). Tests the core verb and spectacle.
- **Icon C, "Crew":** the three bots (orange in front, teal and yellow behind) squeezed together with the hulking boss silhouette with red eyes looming behind them. Tests squad, boss and David-vs-Goliath.

Expectation: A or B usually wins on CVR for action games, and C reads busy at small size. Let the test decide. Run each for at least 7 days or until Play Console shows a result.

Sources (B5):
- [Unity playable specs](https://docs.unity.com/en-us/user-acquisition/creatives/specifications/playable.md)
- [AppLovin creative guidelines](https://support.applovin.com/en/growth/promoting-your-apps/creatives/best-practices-and-guidelines)
- [Google Ads HTML5/playable for App campaigns](https://support.google.com/google-ads/answer/9981650)

## B6. Small creative test plan

**Channels:**
- Start with **Meta (Facebook/Instagram Reels)** and/or **TikTok**. They allow one ad per creative with its own budget and clean per-creative IPM and CTR.
- Google App campaigns mix assets automatically and only give asset ratings. Use them for scale later and feed them the winners.
- Unity/AppLovin playable tests come after a winner exists. AppLovin's own ad network for UA is separate from MAX monetization and fine to use.

**Phase 1, creative screening (cheap geo; IPM is the metric):**
- Geo: one low-CPM tier-2 market with an Android-heavy audience similar to the core one (for example Brazil, Mexico or the Philippines).
- Batch: V1 to V6 (vertical) plus P3/S5 statics, 8 ads in all, each in its own ad set with equal budget.
- **Budget: about $50 per creative** (about $400 per batch). Unity's rule of thumb is roughly 50 installs per variant (their example: $2 CPI gives about $100 per variant), and tier-2 CPIs are lower.
- Read results after **at least 5,000 impressions or $50 per creative**, whichever comes first.

**Phase 2, validation (tier 1; CPI and retention are the metrics):**
- Top 2 creatives at **$100 to $150 each** in the US or UK (or CA/AU as cheaper proxies).

**Metrics:**
- Thumb-stop/hook rate (3 s views ÷ impressions)
- CTR
- **IPM** (installs per 1,000 impressions)
- CPI
- D1/D7 retention of the creative's cohort, plus ad ARPDAU once ads are live

Reference points:
- Adjust 2025: average game IPM about 8.6, arcade about 15, action about 13; average game creative CTR about 9%.
- Singular Q2 2025: US Android has the highest CPI, about $3.25.
- Benchmarks differ by definition, so judge creatives against the **batch median** first.

**Kill / scale rules (set before launch):**

| Signal (after at least 5k impressions or $50) | Action |
|---|---|
| IPM < 50% of batch median **or** hook rate < 20% **or** CTR < 0.7% | **Kill.** Log which hook failed. |
| IPM within ±30% of median | Keep at the same budget for one more $50. Then kill or iterate (new hook on the same body). |
| IPM ≥ 1.3× median **and** CPI ≤ target (tier 2: ≤ $0.60; tier 1: ≤ $2.50, both est.) | **Scale:** +30% budget per day, capped at 2× per 3 days. Promote to Phase 2. |
| D1 retention for that creative's cohort < 25% (or 10 points below other creatives) | Pause even if IPM is great. It attracts the wrong players (Unity and Tenjin both warn that IPM can win while retention and ROAS lose). |
| Winner's IPM falls 30% from its 3-day peak at flat spend | Creative fatigue: ship 2 new **hook** variants on the same body. Iterate the first 2 seconds first. |

**Total starter budget:** about **$700 to $1,000** (Phase 1 about $400, Phase 2 about $300, plus a reserve for iteration). Each cycle after that is one new batch of 4 hooks at about $200 per batch.

Sources (B6):
- [Unity creative testing guide](https://unity.com/en/resources/ad-creative-testing-guide)
- [Segwise UA creative testing](https://segwise.ai/blog/mobile-game-ua-creative-testing)
- [Adjust Mobile Games Insights 2025 (summary)](https://gamedevreports.substack.com/p/adjust-mobile-games-insights-report)
- [Singular Q2 2025](https://www.singular.net/quarterly-report-2025-q2/)
- [Tenjin on IPM caveat](https://tenjin.com/?p=17603)

---

## Open items / dependencies for other agents
- **Build/tech:** migrate the APK build to Gradle (or Capacitor) and produce an AAB. This is required for the AdMob SDK and for Play.
- **Economy/IAP agent:** R4/R5 depend on a scrap/cosmetics economy. The Crew Pass SKU should be priced together with other IAPs.
- **Owner:** a capture mode (`?capture=1`) for clean ad footage, and an SFX upgrade (ZAP and debris) so ASMR ads match the game.
- **Verify before launch:** live Play Families pages and the self-certified SDK list (support.google.com was unreachable from this session), plus the current Play target-API requirement.
