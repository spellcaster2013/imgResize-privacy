# GAMER — freemium design for "Bot Fight" (game-design lens)

Author: GAMER agent. Grounded in the source (`src/game.html`, read-only) and 8 scripted Playwright runs on a hooked scratch copy of `index.html` (the game script is an IIFE, so I exposed state on a copy in my scratchpad; nothing under the repo was touched).

## 0. What I saw when playing (honest player notes)

| Run | Style | Result | Time |
|---|---|---|---|
| A1 | aggressive (stay on nearest enemy, hold HIT) | died wave 8, 77 kills | 2:25 |
| A2 | aggressive | died wave 13, 149 kills | 4:33 |
| A3 | aggressive | died wave 14, 196 kills | 5:15 |
| K1 | kiting / backing off | died wave 3, 17 kills | 0:55 |
| W9 | start `?wave=9`, no perks | died on boss wave 10 | 0:54 |
| B5 | start `?wave=5`, no perks | died wave 8 | 1:07 |

- **Session length is right for mobile**: a decent run is 2.5–5 min, waves take ~12 s early and ~30 s by wave 10+. Kills per wave go from ~5 to ~15.
- **It rewards aggression**: backing off got me killed by shooters at wave 3. Punching bullets, the 3rd heavy hit and dash i-frames make the game. That is its identity: keep it, and never sell anything that replaces it.
- **Perks carry the run**: starting at wave 9 with 0 perks died at once. Perks are the run's core decision, so **perks and rerolls must never be for sale** (see section 3).
- **Variety runs out quickly**: there are 10 perks and you pick 6–7 per good run, so by run 3 you have seen them all. "Hull" is the safe pick almost every time. There is one arena (grey floor, 4 pillars) and one boss, so waves 5/10/15 are the same fight with more HP. Waves 1–4 play the same every run. By run 5–6 a player has seen everything. **Retention problem #1 is content variety, not progression.**
- **Things already in place that help freemium**: the WRECKED screen (stats, best wave, death tip) is a natural spot for run rewards, revive and double-scrap. Robots are drawn in code from `body/dark/eye` colours, so **paint jobs are nearly free to make**. BOLT and ZIP already exist as models, so 2 more playable bots cost little. `?wave=N` already exists, so a "start at wave 6" shortcut is easy.
- **Naming clash**: the perk "SCRAP MAGNET" draws **hearts** to you, tips call enemy bullets "bolts", and BOLT is a crew bot. If the currency is **Scrap**, rename the perk to "HEART MAGNET". Don't name the currency "Bolts".

## 1. What's missing for retention, ranked (impact vs effort for a solo dev)

| # | Feature | Impact | Effort | When | Notes |
|---|---|---|---|---|---|
| 1 | **Scrap currency + run-end rewards screen** (progress bars toward the next unlock) | High | Low | **MVP** | The base for everything else. Earned only, never sold. |
| 2 | **Playable bots with signature abilities** (replace the ZAP slot) | High | Med | **MVP: 3 bots** | Reuse existing models: the orange bot keeps ZAP; **BOLT: MAGNET HOOK** pulls nearby bots into a clump and stuns them 0.8 s (sets up brute wall-stuns and combos); **ZIP: AFTERBURNER** gives 3 s of speed and a shock trail but has 5 hearts. The two you don't pick become your AI crew, so the crew changes each run for free. |
| 3 | **Daily missions (3/day) + 7-day streak** | High | Low | **MVP** | Local only, no server. Examples: "Deflect 20 bolts", "Beat a boss with ZIP", "Repair crew 3 times". The streak gives scrap plus 1 cosmetic on day 7. Missed days pause the streak instead of resetting it (kinder). |
| 4 | **More perks, 10 → 16** (unlocked by milestones) | High | Low | **MVP** | Perks that build around something, not just +%: *Ricochet Fists* (deflected bolts aim at enemies), *Bomb Catcher* (punch a lit bomber to throw it), *Rally* (crew hits charge your ability), *Chain Shock* (zap jumps to 3 targets). |
| 5 | **Garage: cosmetics** (paint jobs, hats, victory poses) | Med (retention) / High (revenue) | Low–Med | **MVP** | Palette swaps cost almost nothing. Hats are small canvas drawings. |
| 6 | **Workshop** (small, capped, scrap-only meta upgrades) | Med–High | Low | **MVP** | Mostly utility (section 2). Lets weaker players progress. Off in Daily Challenge. |
| 7 | **Achievements** (Play Games) | Med | Low | **MVP** | Free visibility on Play Games. |
| 8 | **Arena #2 with one new rule** ("Conveyor Plant": belts move every bot, crushers stun brutes) | High | Med | **+1 mo** (stretch for MVP) | Each arena should change how you move, not just the art. |
| 9 | **Boss #2** (and later #3) | High | Med | **+1 mo** | Rotate bosses on waves 5/10/15. Today the same boss three times is the dullest part of a long run. |
| 10 | **Daily Challenge** (seeded run, fixed bot and modifier, same for everyone) + **leaderboards** (Play Games) | High | Med | **+1 mo** | Needs a seeded RNG instead of `Math.random`. Boards are per mode and per bot. No revives, no Workshop bonuses. |
| 11 | **Cloud save** (Play Games Saved Games) | Med (trust) | Low–Med | **+1 mo** | Must arrive before people have much invested. Paid items restore through Play Billing from day 1. |
| 12 | **Season Pass** (free and premium tracks) | High (revenue) | Med–High | **+3 mo** | Only once a content cadence exists. |
| 13 | **Boss Rush** (3+ bosses back to back) / **Mutator weeks** | Med | Low once bosses exist | **+3 mo** | Mutator examples: "Bombers only", "Glass cannon", "Big heads". |
| 14 | **Endless "Overtime"** (waves 20+ with stacking mutators) | Med | Low | **+3–6 mo** | Today's mode is already endless; this adds a reason to push past 15. |
| 15 | **Crew loadout** (pick 2 crew, each with a passive) / bots #4–6 | Med–High | Med | **+6 mo** | |
| 16 | **Live events** (seasonal arena skins + event missions) | Med | Med | **+6 mo** | |
| — | PvP / real-time co-op | — | Very high | **No** | Wrong scope for a solo dev. |

**Earned shortcut (MVP, cheap)**: after you reach wave 10 once, offer "Quick Start: begin at wave 6 with 3 perk picks". This fixes waves 1–4 feeling the same every run. It is not available in leaderboard modes and is never sold.

## 2. Economy

**Currencies**
- **Scrap** (soft): earned only, **never sold for money**, and nothing converts into it.
- **No premium currency at launch.** Every paid item shows a real price. This is simpler for a solo dev, more honest for kids and parents, and avoids "leftover gems" tricks. Revisit only if the Pass needs one. If you ever add one, bundle sizes must exactly match item prices.

**Sources (per run)**: 1 scrap per kill, +5 per wave cleared, +25 per boss, +50 for a new personal best. My runs work out to: wave 3 ≈ 30, wave 8 ≈ 140, wave 14 ≈ 310. Per day: daily missions 3 × 50–100, streak day 7 = 300 plus a hat, rewarded ad "Daily Supply Drop" +100 (1/day), rewarded "Double Scrap" at run end (1/run).

**Sinks**: bots, arenas, Workshop, perk blueprints, scrap-priced cosmetics.

| Sink / unlock | Cost or gate | Expected timing (casual: ~6 runs/day, avg ~100 → ~150 scrap/run) |
|---|---|---|
| First hat | 300 scrap | after run 3 (the first "I bought something" moment comes from play) |
| **Bot #2 BOLT** | **beat the first boss (wave 5)**, or 800 scrap | run 2–5 (day 1) |
| Workshop opens | after run 3 | day 1 |
| **Bot #3 ZIP** | 2,000 scrap | about run 14 (day 2–3) |
| **Arena #2** | **reach wave 10 once**, or 3,000 scrap | day 3–4 (a skill gate with a grind fallback) |
| Perk blueprints (6 new perks) | 400 each, or a milestone | first week |
| Workshop, 6 nodes × 3 levels | 200 / 600 / 1,200 per level (~12k total) | weeks 2–4 |
| Scrap cosmetics (~20) | 300–2,000 | ongoing |
| Bot #4 (+3 mo) | 5,000 scrap | about 1 week for an active player |

**Workshop nodes** (total power about +15%, all capped, earned only): Start with 25% ability charge · +1 starting heart (1 level) · Crew repair 15/30/45% faster · Heart pickup radius · **Reroll Chip: 1 perk reroll per run** (earned, not sold) · First perk offer shows 4 cards.

## 3. Monetization design

**Sold (direct purchase, visible item, fixed price):**

| Item | Price (USD) | Notes |
|---|---|---|
| Remove Ads | $2.99 | Removes interstitials. Rewarded bonuses are claimed instantly **with the same caps**. Restorable. |
| Starter Pack (one-time) | $1.99 | Exclusive "Hazard Gold" crew paint, 1 hat, 1 victory pose, unlocks ZIP early (ZIP is a sidegrade and also earnable) |
| Paint job (1 bot) | $0.99 | Many simpler ones cost 500–2,000 scrap |
| Crew paint set (3 bots, themed) | $2.99 | |
| Legendary animated skin (trail/particles) | $3.99 | |
| Hat / antenna topper | $0.99 | Many cost 300–1,500 scrap |
| Victory pose / emote / KO pop text ("KRAK!" fonts) | $0.99 | |
| Arena theme (reskin of an unlocked arena: Neon Night, Snowy Yard) | $1.99 | Looks only, same layout |
| Bot unlock (always earnable) | $1.99 | Bots are balanced sidegrades. Leaderboards are per bot. |
| Season Pass, premium track (+3 mo) | $4.99 per ~8-week season | 30 tiers, cosmetics only on both tracks. The free track gives scrap and some cosmetics. Tiers can only be earned by playing (no paid tier skips). |
| Supporter Pack | $9.99 | Gold crew set, name plate, a "thanks" credit, all current arena themes |

Use Play regional price tiers.

**Never sold**: hearts or any stat, perks, **perk rerolls** (the perk pick is the run's main decision, and selling it means paying to fix bad luck), revives for cash, scrap, Workshop levels, extra perk choices, quick-start, anything that changes a leaderboard. **Why**: this is a skill-and-score game. The moment power is for sale, every score and "NEW BEST" stops meaning anything, and buying power is what reviews call pay-to-win.

**No loot boxes or random paid rewards.** Every purchase shows exactly what you get. Reasons:
- **Regulation**: Belgium treats paid loot boxes as gambling, and the Netherlands has acted against them too. Google Play and Apple require odds disclosure. UK/EU consumer-protection pressure is growing, and stores are strictest with apps that children use.
- **Trust**: kids can't judge odds, and parents leave 1-star reviews.
- **Cost**: it is simpler to build and support.

**Kids**: rate it about PEGI 7 / ESRB E10+ (cartoon robot violence, no gore). If under-13s are in the target audience, use only Families-certified ad SDKs with no personalised ads. Never put a buy button inside a run. Show the real price on a confirm screen. No countdown timers, no "LAST CHANCE".

**Rewarded ads (always opt-in, always labelled with the reward):**

| Placement | Cap | Rule |
|---|---|---|
| **Revive** on the WRECKED screen | 1 per run | Normal mode only. Never in Daily Challenge or leaderboard runs. You come back with 3 hearts, crew at 2, and 2 s of invulnerability. Ad only, never for cash. |
| **Double Scrap** at run end | 1 per run, max 6/day | Shown on the reward screen, not as a popup |
| **Daily Supply Drop** (+100 scrap) | 1 per day | In the Garage |
| (No ad reroll) | — | Rerolls come only from the Workshop |

**Interstitials (optional revenue lever)**: none on day 1 or in the first 8 runs. After that, at most 1 per 3 runs and at least 5 min apart. Shown when you go back to the menu, **never between death and AGAIN**, never mid-run or during the perk pick, and never after a run shorter than 60 s. Remove Ads turns them off.

## 4. First-time experience

- **Run 1**: the existing tutorial hints only (move → hit → dash → zap → repair). No shop, no ads, no offers. At run end: "+42 SCRAP", a bar showing "Beat the wave-5 boss to unlock BOLT", and the first mission card.
- **Run 2**: the Garage unlocks with 3 daily missions. Double Scrap is offered for the first time, labelled "Watch an ad: 84 → 168 scrap". The revive offer appears for the first time if you die on wave 3+.
- **Run 3**: you can afford your first hat with scrap, the Workshop opens, and beating the first boss shows the BOLT unlock ("New pilot: BOLT, MAGNET HOOK").
- **First paid offer**: the Starter Pack appears **after run 4 and at least 15 min of play, or after the first boss kill, whichever is later**. It is a Garage banner plus **one** dismissible card on the menu, never on the WRECKED screen. After that it stays in the shop for a fixed 7 days with no fake timer, and is never re-shown as a popup.
- **First ad**: the first rewarded ad can come at the end of run 2 (opt-in). The first interstitial comes no earlier than day 2 / run 9. "Remove Ads" is only promoted after the first interstitial has actually been seen.

## 5. Content roadmap

**Launch (MVP)**
- Scrap economy, run-end reward screen, Garage
- 3 playable bots: orange/ZAP, BOLT/MAGNET HOOK, ZIP/AFTERBURNER
- Workshop (6 nodes)
- 16 perks (6 new, unlocked by milestones); rename the old perk to Heart Magnet
- Daily missions and 7-day streak
- Quick Start (earned)
- Play Games achievements
- ~20 scrap cosmetics + ~12 paid cosmetics, Starter Pack, Remove Ads, Supporter Pack
- 3 rewarded ad slots + light interstitials
- Purchases restore through Play Billing
- *Stretch*: Arena #2

**+1 month**
- Arena #2 "Conveyor Plant" and Boss #2 (bosses rotate on waves 5/10/15)
- Daily Challenge (seeded) + global and weekly leaderboards (Play Games, per bot)
- Cloud save
- 4 more perks, cosmetic drop #1

**+3 months**
- Season 1 Pass (free and premium tracks)
- Bot #4 "BRICK: BULWARK" (frontal shield that reflects bolts, 8 hearts, slow)
- Arena #3 "Scrapyard Storm" (magnet crane or lightning strikes), Boss #3
- Boss Rush, weekly Mutators, Overtime (wave 20+)

**+6 months**
- Season 3, first live event (e.g. Halloween "Rust Fest" arena skins + event missions)
- Bots #5–6, crew loadout (choose your 2 AI crew, each with a passive), Arena #4
- Friend leaderboards
- iOS/web port

## 6. What would make players feel cheated (avoid)

1. **Paid power in a skill/score game**: selling hearts, perks, rerolls, cash revives, or a paid bot that is stronger than the free ones. Leaderboards and "NEW BEST" become meaningless.
2. **Ad ambushes**: an interstitial between death and AGAIN, ads mid-run or on the perk screen, a revive ad that fails to give the revive, or still seeing forced ads after buying Remove Ads.
3. **Fake value and lost value**: countdown timers that reset, "limited" offers that come back, mystery boxes, odd currency bundles that leave leftovers, nerfing free bots to sell new ones, or losing paid and earned progress on reinstall (no restore or cloud save).
