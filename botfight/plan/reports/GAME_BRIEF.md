# Game brief (shared context for all agents) — working title "Bot Fight"

Status: playable prototype v1.2, made by a solo/indie owner. Single HTML5 canvas file, wrapped as an Android APK (WebView, offline). Not yet on any store. Owner wants: a catchy NEW name, and a FREEMIUM business plan.
Source: /home/user/imgResize-privacy/botfight/src/game.html (read-only for agents). Built file: /home/user/imgResize-privacy/botfight/index.html (open via file:// in Playwright to play/screenshot; `?wave=N` starts at wave N). Do not edit anything under /home/user/imgResize-privacy.

## What it is
- Top-down (3/4 view) arena brawler, wave survival with light roguelite upgrades. Session ~3-8 min. Landscape, phone-first (virtual stick + HIT/DASH/ZAP buttons), also keyboard/mouse.
- You are an orange robot ("YOU") with two AI crew-mate robots (BOLT teal, ZIP yellow). Enemy robots: grunt (melee lunge), shooter (ranged), brute (charge, stunned by walls/pillars), bomber (fuse + explosion, wave 6+), boss every 5th wave with a phase 2. One arena with 4 pillars, hazard-stripe walls.
- Mechanics: auto-aim punch combo (3rd hit heavy), dash with i-frames, ZAP shockwave charged by landing hits, punches swat bullets, repair downed crew by standing next to them, hearts drop, after every odd wave choose 1 of 3 perks (10 stackable perks: punch speed, finisher dmg, extra heart, zap charge/size, shock dash, crew armor, field medic, scrap magnet, static hull).
- Feel: chunky cartoon robots, juicy hits (squash/stretch, debris deaths, screen shake, slow-mo boss kill), Titan One + Rubik fonts, dark charcoal + safety-orange palette.
- No meta progression yet, no accounts, no online, no monetization, one arena, one playable character, best score saved locally.

## Constraints / assumptions
- Solo owner, small budget, Android first (APK now; Google Play next), iOS/web later possible. Freemium = free download + IAP and/or ads.
- Must stay fair (no pay-to-win in a skill game), kid-friendly content (cartoon robot violence, no gore).
