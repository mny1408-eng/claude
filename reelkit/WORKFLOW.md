# Reel / story workflow (Coach Nas)

Standing rules for every video made with reelkit:

1. **Screenshots first, render after approval.** Before any `hyperframes render`, send:
   - snapshot frames of the overlay (`hyperframes snapshot ... --at ...`), and
   - for montages, a full-frame sheet of the cut (`ffmpeg -vf "fps=4,scale=120:-2,tile=13x4"`), so every moment is visible.
   Render only after Coach Nas says OK. This applies to re-renders after changes too.
2. **Workout clips: no idle moments.** Cut out setup, holding a dumbbell still, standing between sets and getting up. Check the full sheet for any still stretch, and measure motion per 0.5 s on the montage (frame-difference); swap any low window for a more active one. Once screenshots are approved, Coach Nas allows going straight to render as long as every part moves.
   Also leave out positions that look awkward on camera (bent-over rows, getting down to or up from the floor, piked positions).
3. **Eyes on camera** where the move allows it (standing moves); floor moves pick the most active window.
4. Workout story/reel: 10–15 s, 1.5–2 s per move, WDT logo + DAY n, no audio (Coach Nas adds music in IG).
5. Herbalife branding does not need blurring on TikTok; recruitment/"DM BUILD" wording stays off TikTok.
6. Coach Nas's own family (wall photo at home, his children's photos) does not need blurring. Blur only other people who have not agreed. His own staff ID card, lanyard and uniform do not need blurring either (3 Dec 2026: "orang dah tau saya pharmacist"). Footage filmed in a ward or office (drip stand, meetings) is fine to use, and so is real home mess such as a spilled drink: it shows the real life of a father with small children (13 Dec 2026).
7. **No repetition except the hook.** Before building any reel, read the whole cut transcript and run `python3 reelkit/repeat_check.py <proj>`; cut every repeated line, false start or restart (e.g. "ramai orang… ramai ayah" keeps only "ramai ayah"). Only the hook may repeat on purpose.
8. **Short Reel 9 Diamond (10 s, no voice):** `broll_story.py` with `"style": "bold_ig"` for IG (brand palette forest/gold/ivory, end line at y 1150 clear of IG caption + icons) and `"style": "bold"` for TikTok (black/yellow/pink). Hooks come from the Notion Hook Bank; mark them used there. One static clip: vary framing with per-segment `"crop"` so cuts don't look repeated. Move the hook down (`"top"`) when the face sits at the top of the frame.
9. **Teleprompter batch (Coach Nas, 29 Nov 2026).** When a batch of recordings lands in Drive:
   - Read the week's ACTIVE WEEK PLAN in Notion and match each recording to its slot (script + platform).
   - Cut every repeated line, false start/restart and every hesitation pause ("pending"); keep only the cleanest take of each line.
   - Check lighting per clip; correct exposure/white balance only where it is off (use `"grade"` in edit.json), leave good clips alone.
   - Hook header shows in the first ~5 s; subtitles as usual.
   - Then rule 1 (screenshots before render).
10. **Safe zone, TikTok + IG Reels (Coach Nas, 1 Dec 2026).** Canvas 1080x1920. Keep clear:
   - Top ~250 px (For You tab, search, LIVE, "Reels" title).
   - Right ~150 px (profile, like, comment, save, share, sound disc).
   - Bottom ~480 px (username, caption, sound, nav bar); a long caption or IG can rise into the 1440-1520 warning band.
   - All important text, logo and the face sit inside the box x 60-930, y 250-1440.
   - Subtitles: centre, y ~1150-1300, max 2 lines, never below 1440.
   - Logo: top left, y ~280-350, never in the top 250.
   - Check every screenshot with `python3 reelkit/safezone.py <frame.jpg>` (red = UI zones, green = safe box) and send that overlay with rule 1 screenshots.

- Reserved B-roll: IMG_1420 (spilled drink at home, 12 Dec) is kept for a future reel on fathers looking after active small children. Do not use it elsewhere (Coach Nas, 13 Dec 2026).

- **One render for IG and TikTok (Coach Nas, 28 Dec 2026):** render the IG version only and post the same file on TikTok. No separate TikTok (bold black/yellow) design unless he asks.
