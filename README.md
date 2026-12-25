# 101% Anatomy

A trivia-style study game for Anatomy & Physiology (OpenStax A&P 2e, EXSC 2061). Pick a unit, choose a deck, and type your answers — with "did you mean" suggestions for near-misses.

**Play it:** https://aheinichen37-hub.github.io/101-percent-anatomy/

Current version: 4.15.0

4.15.0: pixel batches 17-19, the last of the main plan: 87 cards and 23 reading pictures (Units 23-28). Held: ch27-male-4 Sertoli cells (`tools/pixel/redo.json`).

4.14.0: pixel batches 14-16: 124 cards and 24 reading pictures (Units 20-23), including 19 app-drawn scenes in the pixel style; leader stubs erased from the heart figures.

4.13.0: pixel batches 11-13: 104 cards and 33 reading pictures (Units 13-20). Held: ch20-str-17 Varicose veins (`tools/pixel/redo.json`).

4.12.0: pixel batches 8-10 finished: 92 cards and 27 reading pictures (Units 10-13), including every card held in 4.10.0 and 4.11.0.

4.11.0: pixel batches 5-7 finished: 66 cards and 34 reading pictures (Units 6-10). Pale layered figures use keep mode (`tools/pixel/keep_art.py`, `specs/keep.json`: the figure's own strokes and colours); reading line art can take hand `repair` spots. Held: ch7-skull-46 (`tools/pixel/redo.json`).

4.10.0: pixel cards from batches 5 (36), 7 (9) and 10 (29) plus the redrawn Ligament card. 41 first-pass cards were held back; the reasons are in `tools/pixel/redo.json`. `tools/pixel/sheets.py` 1.0.0 makes review sheets of a whole batch.

4.9.0: pixel batches 2-4 (Units 1-6: chemistry, cells, tissues, skin, hair and nails, bone cells), 48 histology cards as framed real micrographs (`tools/pixel/build_micro.py`, credits in `tools/pixel/credits/micro.json`) and 8 reading micrographs.

4.8.1: all 51 Body Regions cards (Unit 1, `ch1-reg`) now use the 3D skin model. The other 26 (24 pixel-art pictures and the 2 textbook crops for Otic and Nasal: head and face, neck, arm and hand, groin, thigh, foot) are painted on the BodyParts3D `skin` mesh (`tools/anat3d/landmarks.json`) and were taken out of the pixel batch lists (`tools/pixel/batches.json`, `reports/cards-batch-1.json`). The skin mesh has no modelled ear, so Otic is painted where the ear sits.

4.8.0: Unit 1 pictures redrawn as pixel art, and the Unit 1 readings get labeled pixel pictures (batch 1 of the pixel plan).

4.7.1: every reading has its own icon (`tools/readings/icons.py` v2.0.0: 40 px grid, 2.25 px round strokes in the unit colour, one soft accent fill, small corner badges for change, injury or growth); Unit 1 icons redrawn to the same style.

## Pixel-art pictures (4.8.0, batch 1: Unit 1)

Pictures are being redrawn in the pixel style (claude.ai doc "101% Anatomy: pixel-art image style
v1.1.0"; plan and per-image list: "pixel-art image plan v1.0.0"). Batches of about 50 images, in
unit order, are listed in `tools/pixel/batches.json`.
- Card pictures: `python3 tools/pixel/build_cards.py --batch N` (v1.0.0) rebuilds each card's
  `-q`, `-m` and `-a` from the shipped picture in git (never from figs/id, so reruns are safe):
  white label boxes are undone from the full figure (`restore.py`), leader lines are removed,
  the drawing is pixelated (`pixelize.py` v1.0.0: 3x blocks, hue families with 3 shades, skin
  shades taken from the figure itself, 1-px outline), the marker is snapped to the grid and the
  answer goes on a Silkscreen name tag. Long side 720 px.
- Reading pictures: `build_reading.py` (labeled figures; spots and labels in
  `tools/pixel/specs/batch-N.json`, results in `tools/pixel/reports/readings-batch-N.json`) and `build_concept.py` (loops and
  strips). They write `figs/readings/<deck>-pN.png`; a reading uses
  `![caption with credit](img/<deck>-pN.png)` (`tools/readings/readings/img` links to
  `figs/readings`). `tools/readings/build.py` 1.1.0 renders them as tap-to-enlarge pictures.
- Style 1.2.0 (Andrew, 2026-12-15): people are flat-skinned with the figure's own lines kept
  (region divisions, faces); body-region cards fill the whole region (`specs/regions.json`,
  hand outlines in figure pixels snapped to the drawn lines); cards carry context labels for
  nearby non-answer structures and direction cues (`specs/context.json`). Every picture starts
  from the same label-free figure (`clean.py`, hand fixes in `specs/figures.json`).
- Font: Silkscreen (SIL Open Font License), `tools/pixel/Silkscreen-Regular.ttf`.

## Readings (4.7.0)

Every regular deck has a short reading (147 across 28 units; Application and Put It in Order decks have none).
A small icon beside each deck on the Path opens it, and the deck menu has a "Read first" button. Readings end with
"Play this deck"; quick checks inside are tap-to-reveal. Which readings were opened is stored outside the save
(`<slug>.readings`), so the save schema is unchanged.
- Source: `tools/readings/readings/ch1.md` ... `ch28.md` (one `## <deck id>` section per deck; format in
  `tools/readings/check_readings.py`). Picture spots are `[picture: ...]` placeholders, skipped in the app until the art exists.
- Check: `python3 tools/readings/dump_cards.py index.html cards.json` then
  `python3 tools/readings/check_readings.py cards.json tools/readings/readings` (v1.2.0, must PASS).
- Build: `python3 tools/readings/build.py index.html` (v1.0.0) writes the readings between the `/*RD*/` markers.
- Icons: one per reading in `tools/readings/icons.py` (v2.0.0).

## Drawn diagrams and the last pictures (4.6.0)

Every card in the picture decks now has a picture. The 260 that had none were split two ways:
- 70 more painted 3D renders (`tools/anat3d/landmark3d.py` 1.1.0, specs in `landmarks.json`): body regions,
  abdominal regions, planes and a dermatome on the BodyParts3D `skin` mesh (new `poly`, `slab`, `lines`, `rotate`),
  ribs, spine, joints, arches, IT band, calcaneal tendon, carina, hilum, and the arm nerves as drawn curves over a 3D
  arm (`strokes`). A `touch` neighbour can now be a part that is not drawn (`one_side`), used for the costal facets.
- 190 drawn diagrams (`tools/diagrams`, v1.0.0): SVG scenes rasterised with `rsvg-convert`, each shape tagged with
  region names; a card lists the regions to paint blue (`tools/diagrams/cards.py`). No text is drawn, so a picture
  never gives the answer away. Build with `python3 tools/diagrams/build.py [--cards ids]`; it writes
  `tools/diagrams/report.json`, which `tools/idimg/build.py` and `scan_pics.py` treat like the 3D reports.

## 3D landmarks (4.5.0)

Bone features are painted on BodyParts3D meshes by `tools/anat3d/landmark3d.py` (v1.0.0) from the specs in
`tools/anat3d/landmarks.json`: a view, then seeds (pixels in the 720 px pick render plus a radius in mm, grown
over the surface), paths (strips along ridges and rims), `near` (where a muscle attaches), `touch` (both
surfaces of a joint) or `whole` (a whole small bone). Make a grid render to choose seeds with `--pick <card>` or
`--pickspec name='{...}'`, then build with `--cards`. Data: `git clone` the BodyParts3D repo
(Kevin-Mattheus-Moerman/BodyParts3D, sparse checkout `assets/BodyParts3D_data/`). `tools/idimg/build.py` and
`scan_pics.py` skip cards listed in `report-landmarks.json`.

## Pictures batch 1 (4.4.0)

288 identification cards got pictures from the shipped OpenStax figures (figs/*.jpg), each with a
hand-placed spot. The spots live in `tools/id-overrides.json` (`stored: true`, so a rebuild uses the
shipped crop's pixels, not a PDF render), with `crop`, `cover` (white boxes), `keep` (areas where the
label reader's hits are really drawing) and `wipe` (a looser second text pass). Rebuild with
`python3 tools/idimg/build.py --decks <deck> --cards <ids> --no-register`.
Still to do (Andrew chose option B, structures plus idea diagrams): about 260 cards, mostly idea
cards (diagrams to draw) plus structures no shipped figure shows well (arm nerves, IT band, organ of
Corti, cerebrum/brainstem, tissue types), to source from Wikimedia/Openverse per the image standard.

## Content rework (4.1.0 pilot: Unit 7; 4.2.0: Units 1-3; 4.3.0: Units 4-28, every unit done)

Plan: claude.ai doc "101% Anatomy — Content Rework Plan v1.0.0". Unit 7 is the pilot. Extra card data
(more ways to ask, why-lines, close answers, common wrong answers) lives in the `/*EX*/` block of
index.html, written by `tools/rework/build.py` (v1.1.0) from one data file per unit in
`tools/rework/units/`, so the locked deck lines don't move. New regular decks (TERM) join the
mastery-check pool but never re-lock a check gate.
New decks: Application (Clinic / Gym scenarios) and Put It in Order. They don't count toward the
mastery check gate. Wrong answers are logged on the device (Save & backup → Copy wrong-answer log).

## Night Atlas look and the Path (4.0.0)
A unit with Gold, Diamond or Ruby turns that colour (brushed gold, cut-gem Diamond and Ruby) on its home row and Path section.

A darker blue-black theme. The home screen opens with a week strip and streak (days studied,
read from rounds and card memory; no save fields), the Today card, two big tiles (Path and
Weak), a strip when a unit's check is unlocked, and the units as coloured rows with one bar
per deck (shade = stars). The Path page shows every deck of the course in order on one trail,
one coloured, patterned section per unit, each ending in its mastery check; tapping a deck
opens its play menu, the banner opens the unit page. Questions show one progress segment per
card (green right, amber retry, red missed) in rounds of 30 or fewer. Code block
"NIGHT ATLAS (4.0.0)" in index.html. Regression test 2.3.0 checks the segments.

Freeze days: every 7 days studied in a row bank a freeze (2 at most); a missed day uses one
automatically. Worked out from the days studied (rounds, card memory and the day log in
"anat101.days", outside the save), so there is no counter in the save.

Unit warm-up: 25 multiple-choice cards from every deck of a unit (at least 2 per deck, the
rest weighted toward cards not yet ready), offered once the unit's check is unlocked: on the
home strip, the unit page and the Path node before the check. Feeds ready streaks like any
study round; no stars or high score; ends with a per-deck breakdown and "Drill <weakest deck>".

## Today (3.10.0)
A **Today** block at the top of the lobby builds one typed round of up to 20 cards: weak cards
(up to 8 first), cards whose review is due (lowest recall first), and 5 cards never seen before,
shuffled together. New cards come from decks already played, in course order, then from the rest
of the course. When nothing is due or weak it says **All caught up** and offers **Study ahead**:
the cards coming due soonest plus the new ones. A first-time player sees **New cards** instead.
Like Weak rounds, Today rounds are never written to `DATA.rounds`, so stars, high scores, stats
and checks can't see them; every answer updates card memory. Code block "TODAY (3.10.0)" in
`index.html`. No save fields were added.

## Round review (3.9.5)
Every results screen (typed, multiple choice, mastery check, Weak cards) has a **Review** button.
It lists every question of that round, misses first, then second-try answers, then a folded list
of the ones right first time. Multiple choice shows all four options, your pick and the right
one; typed rounds show what you typed and the answer. The last finished round of each deck (and
each check / Weak round) is kept in `anat101.lastRounds`, outside the save, and is overwritten when
that deck's next round finishes (80 kept at most). A deck's play menu offers **Review last round**.
Nothing here changes scores, stars, streaks or card memory.

## What's new pop-up (3.9.4)
The first time the app opens after an update, a short pop-up lists what's new or fixed, once.
Someone opening the app for the very first time doesn't see it (they have no save yet). A player
who skipped updates sees every entry they missed, newest first, up to 4. **How it works** has a
**What's new** button to read the latest notes again.

**To announce a release:** add an entry at the top of `WHATS_NEW` in `index.html` (search for
`const WHATS_NEW`) with the new version, matching the footer, and 1 to 4 `[title, sentence]` items.
No entry means no pop-up. The last version seen is kept in `anat101.seenVersion`, outside the save.

## Shared-site cache fix (3.9.3)
The offline helper (`sw.js`) now only clears its own old caches (names starting `anat101-`). Before, it cleared every cache on aheinichen37-hub.github.io, so it wiped the offline copy of any other app on the same site. Saved progress was never affected.

## Info icon restyle (3.9.2)

The lobby's info button is now a small grey speech-bubble **i**, about 85% of the height of the
capital letters in the title, with the same 44 px tap area as before.

## How it works button (3.9.1)

A round **i** button in the lobby header opens a short pop-up with the app's rules: scoring, stars,
multiple choice, the mastery check, Weak cards and where progress is saved. It is text only and
changes no saved data.

## Card memory and Weak cards (3.9.0)

Every typed answer (deck rounds, mastery checks, Weak rounds) and every multiple-choice miss
now updates that card's memory with FSRS-6, the open-source scheduler Anki uses: right first try
counts as Good, second try as Hard, a miss or "I don't know" as Again. Spacing is in whole days
(a right answer comes back in 3, then 14, then 57 days, capped at 120; a miss the next day).
Memory is saved per deck and card in `cardMem` (save schema 4); the save as it was before 3.9.0
is kept once in `anat101.v1.pre-v4`. Card memory never feeds high scores, stars, stats or checks.

**Weak cards** (lobby and each unit page) plays up to 20 cards you last missed or got on the
second try, weakest first, typed, mixed across decks. Weak rounds are never saved as rounds.

The scheduler is ts-fsrs 6.0.1 (MIT) with srs-kit (BSD-3-Clause), built to one inline script by
`tools/fsrs/build.mjs` (pinned commit, licences kept in the page).

## Picture fix pass (3.8.3)

Every textbook picture shown before you answer (291 of them; the 162 3D renders were already
right) was checked by eye. 162 were fixed: labels that gave away the answer or another card's
answer are covered (Dens, Coccyx, Pterion, the eye-muscle arrows), and spots that sat on a leader
line's end are moved onto the structure (Squamous suture, Anulus fibrosus, the body cavities,
the heart valves, the skin layers and more). Fixes live in `tools/id-fixes.json` and are applied
by `python3 tools/idimg/patch_pics.py`, which rebuilds each picture from the 3.8.2 original, so it
can be re-run safely. `python3 tools/idimg/scan_pics.py` lists pictures that still show text or
put the spot on the picture's edge.

## Small fixes (3.8.2)

- After a deck, the results screen's **Back to the unit** button returns to that deck's unit page
  (the skull deck goes back to Axial Skeleton), like the mastery check already did.
- **A wrong number is just wrong.** "Did you mean" never offers an answer whose number differs from
  the one you typed, so typing 13 for the 12 pairs of ribs counts as a wrong try instead of being
  corrected. Spelling help still works around a right number ("G1 phse" → G1 phase).

## Locked card IDs (3.8.1)

Your progress remembers cards by ID, and most IDs are a card's line number in its deck, so a moved
line would hand one card's progress to another. 3.8.1 locks every ID in `tools/card-ids.json` and
`tools/tests/test_card_ids.py` fails if one moves. When editing decks: **add new cards at the end**,
**retire a card by starting its line with `~`** (its slot keeps its number), and after a real answer
fix or a new card run `python3 tools/card_ids.py --update` and read the summary it prints. Nothing
changes on screen.

## Unit mastery check (3.8.0)

Every unit page has a **Mastery check**. It unlocks once every deck in the unit has 2 or more stars,
then asks 50 random cards pooled from all the unit's decks (a unit with fewer uses them all), typed
and scored like a normal round: first try 1 point, second try half, miss 0. **Gold** is 95% or more,
**Diamond** is a perfect 100%, and **Ruby** is a perfect check plus 3 stars on every deck. Retake any
time; your best score counts and a worse retake never lowers it. The tier shows on the unit page and
the lobby tile. Checks are saved as rounds of kind "check", so the save format is unchanged and the
deck stats and stars ignore them.

## Deck stars (3.7.0)

Every typed deck earns up to three stars from its best typed run: **50%** is 1 star, **80%** is 2,
and **3 stars needs a perfect run**, every card right on the first try (a second try is half a
point, so it costs the third star; a "did you mean" spelling correction costs nothing). Stars
show on each deck tile and the results page announces a new one. They are worked out from your
saved rounds, so they never go down and need no new save format; multiple choice never earns stars.
Two stars on every deck in a unit will unlock that unit's mastery check (not built yet).

## Multiple choice study mode (3.5.0)

Tap any deck and pick **Type it** (the real test: high scores, and later stars and mastery
checks) or **Multiple choice** (a study method). A multiple-choice card shows four choices: the
right answer plus three other answers from the same deck (small decks borrow from the same unit).
Tap one and it turns green if right or red if wrong, then Next. A card is **ready** after two right
answers in a row; a miss sends it back to zero. Each deck tile shows a light-grey readiness bar.
Number answers (46, 206, 120 days, -70 mV, a pH range) get other numbers as wrong choices, never names.
Study rounds never change high scores or the stats line. Streaks are saved in the browser with the
rest of your progress (save format 3; older saves load fine).

### Wrong choices come from the same family (3.6.0)

Each card has an answer *group* (a bone such as humerus, a family such as suture, or "bones" for whole
bones). A landmark on the humerus gets other humerus landmarks as wrong choices, never a carpal bone;
a whole bone gets other whole bones. Now and then one choice comes from a neighbouring family. Cards
and decks without a group behave as before. `python3 tools/groups.py` lists weak questions and
decks that still need groups; fixes go in `tools/groups-overrides.json`, then `--apply`.
For another course, swap `GROUP_HOSTS` in `index.html` and start a fresh overrides file.

## Identification decks

Fifty-four decks ask you to name a structure from a picture, the way a lab practical
does. With images on, the card shows the drawing cropped to the right region, with the
label text covered and the structure marked in blue; answer, and the same picture comes
back with its name on it, tapping through to the full textbook figure. Miss a card and a
short tip appears. Swipe left on an answered card to move on.

Some cards are placed by hand, in `tools/id-overrides.json`: `fig` borrows a better drawing
than the card's own, and `point` marks the structure's spot in that figure's pixels. Every
Unit 11 muscle that has a labelled drawing in the book is done this way. The rest are listed in
`IDEAS.md` under "Diagrams still needed".

Cards whose structure could not be located in the textbook figure show the clue alone,
and coverage varies a lot by deck. Each deck tile carries two dots in its corner so you
can see what you are getting before you open it: the first is the kind of deck
(identification, what-it-does, or term), the second is what pictures it has (one shown
before you answer, a figure after you answer, or none).

## Your progress

Progress is stored in the browser you play in, and it survives every update: each save
carries a version number, and a new version upgrades an old save instead of discarding it.

**Put it on your home screen.** On iPhone, open the link in Safari, tap **Share**, then
**Add to Home Screen**. Safari can clear a plain website's data after about a week of not
using it; a home-screen app isn't cleared that way, and it opens full screen and works
offline. The home-screen app keeps its *own* save, so back up from Safari once and restore
it there (below).

**Back up and restore.** Menu → **Save & backup**. That sheet shows whether saving is
working, when it last saved, and how much is stored. Download a backup file or copy the
code, then restore it on another browser or device. Restoring only adds what's missing —
it never deletes a round you already have.

If the browser ever refuses to store the save (private browsing, a full phone), a red bar
appears at the top of the app instead of failing silently, and it links to the backup sheet.

## Credits

- Textbook figures: OpenStax *Anatomy & Physiology 2e*, CC BY 4.0, labels removed.
- Muscle and bone pictures: rendered from BodyParts3D, (c) The Database Center for Life Science, licensed under CC BY-SA 2.1 Japan (http://lifesciencedb.jp/bp3d/). Mitsuhashi N, et al. BodyParts3D: 3D structure database for anatomical concepts. Nucleic Acids Res. 2009;37:D782-5. https://doi.org/10.1093/nar/gkn613. The models were re-rendered and recolored for this app (tools/anat3d); those pictures are shared under CC BY-SA.
