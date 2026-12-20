# Weekly routine: this week's Reels → carousels on the no-Reel days → Metricool

Runs every Sunday morning (Malaysia time) as a scheduled task. It covers the week that starts the next day (Mon–Sun).
Follow the steps in order. If a step can't be done, stop and report why. Never guess.

## 0. Setup
```bash
git fetch origin claude/nhms-realiti-carousel && git checkout claude/nhms-realiti-carousel
npm install
```
All work and commits go on `claude/nhms-realiti-carousel`. Never commit personal photos (`public/img/` is gitignored).

## 1. Read the sources (Notion), in this order
1. Notion Memory: fetch `memory`, then read **Content production workflow (carousels & posters)** and
   **Brand handles & CTA keywords**. These rules win over everything below.
2. **🎨 BACKEND — Visual & Production** (Coach Nas OS). Format = **3:4, 1080 × 1440**. Palette and fonts come from here.
3. The **active week plan** for the target week. Search Notion for "WEEK PLAN" plus the dates, e.g. "26 OCT" or "26 OCT–1 NOV".
   Ignore pages marked ARCHIVED. If there is no plan for that week, stop and report "no week plan found". Do not invent topics.

## 2. Pick the carousel days: days with NO Reel
- From the week plan, list every Reel with its day, role (Connection / Broad Value / Niche Value / Transform), script, caption, CTA and truth notes.
- The carousel days are the days of the target week that have **no Reel planned**. Nasri's instruction: "pilih hari yang tak ada reel".
  The Reel days stay free for the Reels themselves.
- Metricool brand `6970082` (timezone `Asia/Singapore`). Run `getScheduledPosts` for Mon 00:00 to Sun 23:59.
  Skip any carousel day that already has a post (one feed post per day). Never touch existing posts.
- Give each carousel day one Reel to repurpose, preferably one that airs **before** it in the same week.
  Pair them in order: first free day ← first Reel, and so on.
- Skip a Reel whose status is "Awaiting Coach Nas Facts" or that depends on unconfirmed consent or photos.
  Leave its carousel day empty and report it.
- Networks follow the Reel's role:
  - Connection / Broad Value: facebook, instagram, tiktok, threads.
  - Niche Value / Transform: facebook, instagram, threads. No TikTok, because the plan says TikTok never gets RESET/STRUCTURE/niche.
- First run (25 Oct 2026): Tue 27 ← Mon Connection, Thu 29 ← Wed Broad Value, Sat 31 ← Fri Niche Value. Sun Transform was skipped (awaiting facts).

> **From the run on Sun 29 Nov 2026 (week 30 Nov–6 Dec) onward, carousels are built in Canva — use section 3C/4C/5C below
> instead of 3–5.** Sections 3–5 (Remotion) stay only as a fallback if the Canva connector is down; say so in the report if used.
> **Cadence from the week of 30 Nov 2026 (Nasri, 23 Nov): 5 carousels a week, Mon–Fri, one per day at 7:00 AM MYT**
> (≈20 a month). This replaces the plan toggle's Tue/Thu 12:30 slots and the "days with no Reel" rule in step 2.
> - A Reel on the same day is fine (different slot); only skip a day if Metricool already has a post at/near 7:00 AM.
> - Sources, mixed across the 5 days: (a) the week's Reel scripts (Connection, Broad Value, Niche Value, Transform),
>   repurposed; (b) the numbered hooks / hook bank in the week plan, each built only from what the plan says about it.
>   Prefer variety: don't put two carousels from the same Reel on consecutive days.
> - Still skip anything "Awaiting Coach Nas Facts" or needing unconfirmed consent/photos; if that leaves fewer than
>   5 usable sources, make fewer and say so. Never invent topics to fill a slot.
> - Providers: FB + IG; + TikTok only for Connection/Broad Value material. **No Threads**. JPG slides.
> - **Metricool plan cap: 20 posts per calendar month.** Reels are NOT posted through Metricool, so the cap is all carousels.
>   Before creating each post, `getScheduledPosts` for that day's whole calendar month (1st–last day, MYT) and count
>   every post there (drafts included). If the month already holds 20, do not create it; report the skipped days.
>   Months with 21+ weekdays will hit the cap before month end — that's expected; skip the last days of the month.
> - The routine itself runs Sundays ~6:51 AM MYT.

## 3C. Build the carousel in Canva (brand template)
- Brand template: **"Coach Nas — Carousel Master Template 3:4 (1080x1440)"**, id **`EAHbwLsUUaY`** (6 pages, published 23 Nov 2026).
  Do **not** use `EAHbo450rRQ` (same title, older 3-page version) or the old 4:5 template `EAHWvL9wKMY`.
  A newly published template can take up to ~1 h before create works; if `EAHbwLsUUaY` says "not found", retry once later in the run.
- Template pages:
  1. **Cover** — header, photo circle, big title (grey / green highlight / grey), 3 short paragraphs, shield note box, bottom bar.
  2–5. **Step / Point** ×4 — kicker ("01 · LANGKAH" … "04 · LANGKAH"), title, body, TAKEAWAY box.
  6. **CTA** — kicker ("NAK MULA?"), title, body, green button ("Komen “NAK”"), save line, handle in the bottom bar.
- Create the design with `create-design-from-brand-template` (omit `page_numbers`, or pass distinct pages only).
  Tested 22 Nov 2026: **repeated page numbers (e.g. `[1,2,2,3]`) are refused** — Canva wrongly reports
  "brand template not found". `merge-designs` needs Nasri's explicit approval on every call, so the unattended
  routine must not use it.
  - Pick the step pages needed, in order, plus cover and CTA: 1 point → `[1,2,6]`, 2 → `[1,2,3,6]`, 3 → `[1,2,3,4,6]`,
    4 → `[1,2,3,4,5,6]`. Never repeat a page. If the script has more than 4 points, group them into 4.
  - Kickers are numbered 01–04; if a step page isn't a "langkah", replace the kicker word to fit the script (e.g. "MITOS", "FAKTA").
- Open a transaction (`read-design` with `open_transaction: true`) and fill each page with `find_and_replace_text`
  (keeps the formatting) — replace the whole placeholder string in each element.
  - Cover title: keep the 3-region style — first line grey, key phrase green, rest grey. Use explicit "\n" so no word is hyphen-split.
  - Cover paragraphs: max 3 short lines; the shield box holds the caveat/claim-check line from the plan (or a safety note).
  - Keep body text short enough that nothing overlaps the next element; move elements with `position_element` if needed.
  - Remove any placeholder you don't use (`delete_element`). No "[ … ]" text may remain.
- Content rules are the same as section 3 below: **only what the plan's script says**, brand rules, income disclaimer for business CTAs.
- Check every page thumbnail. Thumbnails sometimes show faint "ghost" text from old positions — if unsure, re-read the page.
  Fix overlaps, then `finalize: commit`. (Agreed 22 Nov 2026 when the routine moved to Canva: the routine commits its own
  new carousel designs; Coach Nas reviews them as Metricool drafts. Never edit any other existing Canva design.)
- Known limit: text added through the API (not from the template) uses Canva's default font; the template's own
  elements keep the brand fonts, so always fill existing elements rather than adding new text.

## 4C. Export
- `export-design` as `{"type":"jpg","quality":90,"width":1080,"height":1440}`, all pages.
- The session **cannot download** from `export-download.canva.com` (agent proxy 403, confirmed 29 Nov 2026), so no JPGs
  are committed and no ffmpeg contact sheet. Check the page thumbnails returned by `edit-design` instead (step 3C).
- The export URLs are signed and expire within hours: go straight to 5C right after exporting.
  If Metricool says "media URL not publicly accessible", export again and retry at once.
- Record the Canva design id + edit link in `content/carousels/<id>.canva.json`
  (`{"design_id": …, "edit_url": …, "source_reel": …, "metricool_uuid": …}`).

## 5C. Schedule
- Same as section 5, except: `media` = the Canva export URLs in page order (Metricool copies them to
  static.metricool.com), time is **7:00 AM MYT** on the carousel's day, `draft: true`, providers per the cadence note
  above (FB + IG, + TikTok for Connection/Broad Value material), and **no Threads**.
- TikTok: always set `tiktokData.autoAddMusic: true` (Nasri, 8 Dec 2026). TikTok picks the track itself.
  IG/FB photo carousels stay silent: the API can't add music to them (IG audio is for Reels only). Nasri chose to keep it that way.
- Always `getScheduledPosts` for the whole month before creating (cap check + no duplicate); after a worker restart
  a create call may not have run.
- Commit the `.canva.json` records and this doc's changes to `claude/nhms-realiti-carousel`.

## 3. Turn each Reel into a carousel (content/carousels/<YYYY-MM-DD>-<slug>.json)
- Keep 6–8 slides: `cover` (the Reel hook), `step`/`problem`/`diagram` slides for the script's points, and a `cta` slide with the plan's CTA keyword (NAK, MALAM, STRUCTURE…).
- **Only use what the plan's script says.** Rephrase for slides, but add no new facts, numbers, studies, results or personal stories.
  - Keep the plan's own claim-check/evidence caveats, e.g. WHO wording "re-check before posting".
  - If a Reel depends on filming something real (labels held on camera, a pasar malam visit) or on a client story, write the carousel around the decision steps only. Say what was left out.
- Brand rules:
  - Header role is "Clinical Pharmacist · Wellness Coach" (from `brand.json`).
  - Handle @coachnas.pharmacist.
  - No hype, no guarantees, no disease-treatment claims.
  - Herbalife is nutrition support, not medicine.
  - Any business CTA needs "*Pendapatan bergantung pada usaha & tidak dijamin."
- Use a plain illustrated design. Personal photos are not available in a fresh session.
- Override `brand.colors` with the week plan / BACKEND palette. Default: ink `#1C4A3E`, cream `#F9F6F0`, green `#E3C770`, orange `#C9A84C`, muted `#5C6B64`, line `#E6E0D2`.

## 4. Render and check
```bash
CAROUSEL_BROWSER=$PWD/scripts/chrome-proxy.sh npm run carousel -- <id>
```
- It must finish with "passed layout checks". Fix layout issues and re-run.
- Read every content warning and remove anything that isn't in the plan.
- Look at the PNGs (contact sheet with ffmpeg) before scheduling.

## 5. Commit, push, schedule
1. `git add content/carousels/<id>.json output/carousels/<id>/ && git commit && git push -u origin claude/nhms-realiti-carousel`.
2. Media URLs: `https://raw.githubusercontent.com/mny1408-eng/claude/<commit-sha>/output/carousels/<id>/slide-NN.png`. Use the commit SHA, not the branch name.
3. Pick the time with `getBestTimeToPostByNetwork` (instagram) for that day. Choose the best evening hour, unless the topic suits a specific time (e.g. late-night snacking → 9 PM).
4. `createScheduledPost` with:
   - providers: as listed in step 2 for the Reel's role.
   - `draft: true`, so Coach Nas approves in Metricool.
   - `instagramData {type: POST}`, `facebookData {type: POST}`, `threadsData {type: POST}`.
   - `tiktokData.title`: required, ≤ 90 characters, taken from the hook.
   - caption: the Reel's IG caption from the plan, adjusted for a carousel (no "video ni"), plus the six hashtags
     (replace any shorter hashtag line from the plan with this one, so #teamfitvengers is always there):
     `#wedotransformations #kurusfitonlinecoaching #misifightobesiti #coachnas #tipskurus #teamfitvengers`.

## 6. Record and report
- In the week plan page's production-status section, add one line per carousel: date, title, "Metricool DRAFT", time, planner link.
  Also list the Reel days that were skipped and why.
- Final message, short and in Malay-rojak:
  - what was scheduled (date, time, link);
  - what was skipped;
  - claims that need checking before approval;
  - reminder that the drafts need approval in Metricool.
