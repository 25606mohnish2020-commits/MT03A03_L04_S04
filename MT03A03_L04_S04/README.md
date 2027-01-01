# MT03A03_L04_S04: चित्रालेख और स्तम्भ आरेख

**Grade:** G3 · **LO:** MT03A03_L04 · **Attribute:** A03 (Time, Money & Data)

- **Content, voice lines and what moves when:** `Pictograph and Bargraph.pptx` (review of 10-Dec-2026), up to slide 17.
- **Layout and pictures of pages T1 to P3:** the Figma file "FLN by MJ - G3", slides 3 to 17. Its frames are 1333 x 750, the size of the lesson's stage.
- **Page T1, the walk through the house:** the Figma frames 859:2 (bedroom), 862:191 and 866:947 (living room), 862:376 (stairs), 863:562 (window), 347:997 and 865:759 (on the floor with his photographs). The walking boy is made from `Animations/Curious photographer walk cycle.png`.
- **Bird screens, counting with the hand, button sounds:** the reference lesson MT02A05_L01_S01. The bird screens speak this lesson's own recordings.
- **Speaker button:** in the title bar as in MT02A05_L01_S01, in the blue card of T1 to T3 as in MT03A03_L03_S03.
- **Options:** the four cards come in and sound as in MT03A01_L03_S11. The three number cards of G2 and G4 look like those on page 12 of MT03A03_L03_S03, in turquoise to go with these pages. They come in one after another with the cards' pop.
- **Check button of G5, G6, G7 and P1 (जाँचें):** the Figma frame 724:3, in its size there (102 x 62). It stands under the column being made, and on G7 beside the + and − buttons.
- **Page P4, the claw machine:** the Figma frames 734:15950 (the machine), 734:16143 (the game), 735:17042 (all toys caught), 735:17266 and 739:2 (its two questions). The play button on its screen is the picture given on 29 December 2026. The music and some of the sounds come from the folder `Claw game sound effects`. The bird screen before it and the bird's entrance are those of HI02H12_L01_S01.
- **Background music:** that of HI02H12_L01_S01, the same file at the same levels. It starts with the tap on the cover's play button, drops while any voice or sound effect plays, and fades out on the end screen. On P4 the claw machine's own music takes its place, from the tap on the machine's play button until the celebration is over.
- **Title page:** the white frame is the Figma frame 684:5. The standing bird and its speaker are those of MT03A01_L01_S05. The title's lettering, and the stars that fly into the table after the greeting with their chime, are those of MT02A05_L01_S01 (its smileys). The boy blinks every 10 seconds.
- **End screen:** as before (MT03A01_L03_S11).

Open `index.html` in Chrome (`MT03A03_L04_S04.html` is the same page). `index.html?slide=3` jumps to a page, counting from 0.

## Pages

| # | Page | What happens |
|---|---|---|
| - | Title page | The title comes in word by word from above, then a soft light passes once over its gold. With it the greeting starts, with the table on the easel empty. Then ten stars fly from the boy's blocks into the table, row by row, with a chime for each row. Then the play button comes. The boy blinks every 10 seconds |
| 0 | T1 | Story: माधव gets a camera and walks through the house. He photographs the ball in the bedroom, the teddy in the living room and the blocks by the stairs, then the 16 birds outside the window. On the floor, with his four photographs, he tries to count the birds and loses count. The photograph then sails over to its place on page T2 |
| 1 | T2 | Photo to pictograph, one star in each box of the squared paper: कबूतर counted with the hand on +, then the child adds stars for तोता 3, कोयल 6, मोर 2 |
| 2 | T3 | Pictograph to bar graph: कबूतर shown, one box filled with each number the voice counts, then the child colours तोता 3, कोयल 6, मोर 2 |
| 3 | G1 | Most birds (कोयल). The stars come in row by row while the voice says "चित्रालेख देखिए और बताइए". The title bar and its text come in with the question |
| 4 | G2 | तोते + मोर (5), three number cards: 9, 7, 5. तोता, मोर and their stars are held up while the question names them |
| 5 | G3 | Fewest birds (मोर) |
| 6 | G4 | कबूतर − मोर (3), three number cards: 5, 2, 3 |
| 7 | G5 | Table to bar graph, games: खो-खो shown, child does टेनिस 4 |
| 8 | G6 | Table to bar graph, sweets: child does बर्फी 6 |
| 9 | G7 | Picture of 14 children to pictograph: 4, 5, 3, 2. The page opens with the picture alone. The line and the four names come in with the introduction; the key, the box with − and + and जाँचें with the first question, each on its own word. The dashed star (the next star's place) shows only until the column has its right number |
| 10 | P1 | Table to bar graph, breakfast: all four columns |
| 11 | P2 | Most-liked breakfast (पराठा) |
| 12 | P3 | Least-liked breakfast (इडली) |
| 13 | P4 | Claw machine: the child catches 14 toys and each one raises its bar (जोकर 5, गाड़ी 3, गेंद 4, टेडी 2). The machine celebrates, then come two questions: fewest (टेडी), most (जोकर) |
| 14 | End | Swiftee celebrates |

In the charts of T2 to G4 कबूतर stands first, then तोता, कोयल and मोर, in the order T2's recording names them. The PPT and Figma have तोता, कोयल, कबूतर, मोर.

Every question has three wrong-answer hints and a prompt after 12 seconds of no activity. On G1 to G4, P2, P3 and P4 the question is said again and the options pulse with it, from its first sound to its last.

On every bar graph the child makes (T3, G5, G6, P1), a column is coloured by swiping up or by tapping block by block, and each block plays the chime. Every bar has one colour. The height needed is not shown. On T3, which has no जाँचें button, the bar stops by itself at the right number.

After 12 seconds of no activity the prompt shows how to colour, never how high:

- **Nothing coloured yet:** a hand swipes up the whole column and fades. It is the same for every number.
- **T3, partly coloured:** the hand starts from the last coloured block.
- **G5, G6 and P1, bar changed since the last check:** the जाँचें button pulses, whether the bar is right or not.
- **G5, G6 and P1, bar marked wrong and left as it is:** the hand moves up and down at its top.

A touch ends it. The code is `how` in the class `Bar` in `app.js`. The right height is shown in two other places only: as a dashed outline in the demonstrations (कबूतर on T3, खो-खो on G5), and by the hand after the third wrong answer on G5, G6 and P1.

**Highlights** (review of 24-Dec-2026): what the voice speaks of pops slightly and stays up until its part is over. Names turn orange, birds and plates get a white rim, and nothing gets a box, ring, number or tick. G5 has frames and fills instead (`"marks": "box"` in `card.json`), in a violet that stands out from its four bars, and a cream ground in place of Figma's orange clay. The violet is `--hl`, `--hs` and `--hg` in the rule `.hi-box` in `style.css`; the ground is `assets/l4/bg_track_light.webp`.

**Page changes:** T1 to T3, G1 to G2, G3 to G4 and G7 to P3 run on as one screen. The options and the question go together, the chart and title bar stay, and the next question comes in with its voice. In `card.json`, `"runs_on": true` marks a page that runs on into the next.

**Claw machine (P4)** (redesigned on 29-Dec-2026):

1. The screen "अब आपकी बारी!" comes once more (`"gate_to": "practice"` in P3's data in `card.json`). Then the bird comes in, says what to do and leaves.
2. The machine's screen lights up with the play button. Its colours flow slowly, like a liquid. After a tap the liquid floods the screen, the room gets a little darker, a neon light runs round the inside of the glass, and the claw dances to the machine's music for five seconds. It taps a car on the roof, and the car drives to its place in the game. Then the camera moves in, the liquid runs off, and the empty graph is there.
3. ← and → move the claw. A tap takes it to the next toy, holding the button drives it on. पकड़ो lets it down where it hangs. If a toy is under it, the one with the white rim, it brings the toy up. If the claw is still moving, it stops first, within about 17 px, and catches a toy within 45 px of that place. If not, the claw has a funny accident every time, and the machine trembles with it. On a keyboard, ←, → and the space bar do the same.
4. Each kind of toy has its own sound. The caught toy flies to the graph, its bar goes up by one, and the coin rings one note higher than for the toy before in that bar. All bars have one colour.
5. After the 14th toy the machine celebrates for eight seconds. The claw dances across the whole glass, one toy of each kind hops on its bar, the liquid frames the screen, and the voice says vo_p4_done. The machine trembles in the two dances and, during the game, only when the claw misses.
6. Then the claw folds up into the machine, the buttons turn grey, and the two questions come up in the glass. The first two hints are spoken. On the third wrong answer only the right option is left, and the hand taps on it.
7. After 12 seconds of no activity the hand shows which button to press.

## Loading (30-Dec-2026)

The lesson opens and runs without waits, on the live link and from the disk:

- **Order.** The title page's files come first, then those of the bird screen and page 1, then the background music, then the other pages in their order. On a slow line only as much is under way at once as the line carries, so what is needed first does not share it. Each file is downloaded once, and files the lesson never shows are not downloaded.
- **Waiting.** A page opens only once its pictures and its first line are in. Before T1, P1 and P4 the wait is behind the bird. A wheel turns if it takes longer.
- **Ahead of time.** While the child is on one page, the next one is prepared: its pictures and sounds are unpacked, and the claw machine's light is made. This is `Ahead` in `app.js`. The loader is `Assets`, the sound effects are `Snd`.
- **Second visit.** The browser keeps the files for a year and asks for none of them again (`vercel.json`). Every address carries a mark made from the file's content (`?v=…`), so a changed file still reaches everybody at once.
- **Shaky lines.** A picture or sound that gets lost on the way is asked for again. If a code file gets lost, the page opens once more by itself (`__again` in `index.html`).
- **Voice.** The line most likely to follow is opened in the pause before it (`primeVO` in `app.js`), so it speaks at once.
- **Light work for the device.** The confetti is drawn on one canvas (`FLNMotion.confetti` in `app.js`), in Chrome and Edge by a helper thread, so that it falls evenly while the next page is built. Its numbers (how many pieces, how fast, which shapes and colours) are still in `defaults` there. A button that pops in and then pulses, and the title page and the end screen while they only wait, cost the device next to nothing.
- **Older iPads** (before iOS 18.4) cannot play `.ogg`. They get the `.m4a` file beside each sound.
- **Newer Safari** (seen in 27.3) loses a picture's transparency when a script unpacks it (`ImageDecoder`): the title page's bird stood on a black square. `sgMascotPlayer` in `app.js` checks for this and then shows the bird as a plain animated picture. It also leaves out text shadows where `paint-order` is set without a stroke, so the title's rule in `style.css` says `paint-order:normal`.

## Open points for the SME

1. The word for bar: the voice says स्तम्भ everywhere except in vo_g4_wa1, G4's first hint, which says दण्डों, in the script and in the recording of 1 January 2027. To match the rest, that one line has to be changed and recorded again. The speaker note on slide 5 asks for पट्टी; T3 uses it once, to explain the word स्तम्भ.
2. Slides 18 (travel) and 19 (toy-shop game) are hidden in the PPT and are not built.
3. The PPT has G6 before G5. The build follows the numbers.
4. टेनिस is 4 in the PPT and in the table, but its bar is drawn at 5 in Figma. The lesson uses 4.
5. The fourth sweet is रसगुल्ला in the PPT and गुलाब जामुन in Figma. The lesson shows गुलाब जामुन. No voice line names it.
6. Figma writes चित्रलेख and पुरी. The lesson keeps the PPT's चित्रालेख and पूरी.
7. P4: in Figma the lines of the toy graph are up to 5 px unevenly spaced. The lesson spaces them evenly, so that every bar is as high as its number.
8. P4 has no recorded line for the right answers or the third hint. These have a sound and a movement only.
9. "अब आपकी बारी!" now comes twice: before P1 and before P4.

## Changing things

- **After any change, run `python3 tools/sync.py`.** The page loads `app.min.js` and `style.min.css`, which this script makes from `app.js` and `style.css` (the same code without its comments). Without it a change does not show. It also puts `card.json` into the pages and marks every file with its content.
- `card.json` holds the text, answers and voice list.
- The lesson's own code is marked `[L4S04]` in `app.js` and `style.css`; the rest is the shared shell.
- `AUDIO_RECORDING_LIST.md` lists every voice line with its file name and length, and says how to replace one.
- The machine's sounds are `assets/sfx/cm_*.ogg`. From the folder `Claw game sound effects` come the music (`cm_music`, there "game music loop 7"), the coin (`cm_coin`), the tune of a finished bar (`cm_combo`), the graph's lines (`cm_lines`), and parts of `cm_liquid`, `cm_show` and `cm_party`. The others were made for this lesson. To use another sound, save it under the same name and run `python3 tools/sync.py --m4a` (on a Mac; it also makes the `.m4a` copy for older iPads).
- The claw's dances, the lights and the hopping toys follow the beat of `cm_music.ogg`, 145 beats a minute. `cm_show.ogg` (first dance) and `cm_party.ogg` (celebration) have their hits on the same beats. With other music, change `BEAT`, `LEAD` and `ROUND` in `L4_CLAW` in `app.js` as well, and make those two sounds anew. The movements are the functions `opening`, `finale` and `accident` there.
- The neon light and the liquid are drawn with WebGL. On a device without it, the glass gets a plain neon edge and the liquid's picture turns slowly. That picture is stored inside `app.js` (`LIQ`), because a page opened from the disk may not give a picture file to WebGL.
- The background music is `assets/sfx/standard_background_music_2.ogg`. Its levels are at the top of the block "the background music" in `app.js`: `BASE` 0.13 on its own, `DUCK` 0.03 under a voice or a sound. Safari on iPad and iPhone does not let a page change the volume, so `assets/sfx/bgm.ogg` plays there: the same music, made quiet in the file.
- The title page's pictures are `assets/l4/cover_*`. `cover_board.webp` is Figma's easel with its ten stars lifted off, `cover_stars.webp` holds those stars in the order they come. The block each star leaves, its place in the table and all the timings are at the top of the block "THE TITLE PAGE" in `app.js` (`ROWS`, `T`). So are the places of the boy, the easel and the room (`PICS`), in px of the white frame as in Figma. If you move the boy or the easel there, the stars' flight and the blink move along; each shadow has its own entry (`sh-boy`, `sh-board`). The chime is `assets/sfx/l4_title_star.ogg`.
- The title's entrance is in `style.css`: `l4tWord` is a word's way down (72 px in 1 s, the next word .28 s after it), `l4tLight` the light over the gold. For that long each word is a piece of its own (`enter` in the block "THE TITLE PAGE" in `app.js`); then the title is one line of text again, at the same place as ever. To leave out the light, give `.l4t-light` `visibility:hidden`.
- The boy's blink is `assets/l4/cover_lids.webp`, a strip of 25 lid positions made for this picture of him, and `l4tBlink` in `style.css`. The first blink comes 3 seconds after the page shows (`3s`), the next ones every 10 seconds (`10s`). The steps in `l4tBlink` are parts of those 10 seconds: with another interval, change them in proportion, or the blink itself gets faster or slower.
- The walk on T1 is `WALK` in the block `L4_STORY` in `app.js`: his ways (`GO`), where he stands and how large he is (`AT`), when he clicks (`CLICK`), how the view moves (`PAN`). He is drawn on a canvas from three sheets: `assets/l4/t1_legs.webp`, `t1_body.webp` and `t1_turn.webp`.
- His steps, the camera and the flying photographs are heard in one sound, `assets/sfx/l4_walk.ogg` (with its `.m4a` copy). It is made from the numbers in `WALK`, so after a change to them it has to be made again: `_art_src/t1_walk/` holds the scripts and a note on how. The footsteps in it are Kenney's free sounds (CC0). There is no voice line for this part, and the background music plays on under it.
- `assets/l4/t1_nook.webp` is the piece of the window's room that the boy hides in Figma's picture. It lies over the picture until he has walked there.
- The जाँचें button is `assets/l4/btn_check.webp`, Figma's own picture. Its size and shadow are in the rule `.l4-btn.check` in `style.css`, its places in `L4_BUILD` and `L4_SCENE` in `app.js`. `FINGER` in `app.js` is where the hint hand points on it: at its right end, so that the word stays readable.
- On G7 the words on which the line and the names come in are in the line `intro` of `L4_SCENE` in `app.js`; those for the key, the box with − and + and जाँचें are in `HOW` there. How the last three move is `.soft-in` in `style.css`.
- `_backup_2027-01-01_before_new_voices/` holds the pages, `app.js`, `style.css`, `card.json`, `AUDIO_RECORDING_LIST.md`, this file and all 114 voice clips from before the recordings of 1 January 2027. To go back, copy everything in it over the current files, `assets` included, and run `python3 tools/sync.py`.
- `_backup_2026-12-30_before_title_entrance/` holds the pages, `app.js`, `style.css`, `card.json` and this file from before the title came in word by word. To go back, copy them over the current ones and run `python3 tools/sync.py`.
- `_backup_2026-12-30_before_t1_walk/` holds the pages, `app.js`, `style.css`, `card.json` and this file from before the walk through the house on T1. `_art_src/replaced_2026-12-30/` holds the four files that change put out of use. To go back, copy the first over the current ones and the second into `assets/`, then run `python3 tools/sync.py`.
- `_backup_2026-12-30_before_g7_sequence/` holds the pages, `app.js`, `style.css`, `card.json` and this file from before G7's pictograph came in part by part. To go back, copy them over the current ones and run `python3 tools/sync.py`.
- `_backup_2026-12-30_before_smooth_loading/` holds the pages, `app.js`, `style.css`, `card.json`, `swifty-sprites.js`, this file, `tools/sync.py` and `vercel.json` from before the work on loading. To go back, copy them over the current ones (`vercel.json` into the folder above) and run `python3 tools/sync.py`. **For every older version below, also copy `tools/sync.py` from this folder**, since the present script does not fit them.
- `_backup_2026-12-29_before_claw_redesign/` holds the pages, `app.js`, `style.css`, `card.json`, the lists, this file and the claw machine's pictures and sounds from before its redesign. To go back, copy everything in it over the current files, `assets` included, and run `python3 tools/sync.py`. `_art_src/replaced_2026-12-29/` holds the four sounds and the picture the redesign put out of use.
- `_backup_2026-12-28_before_bar_nudge/` holds the pages, `app.js`, `style.css`, `card.json` and this file from before the 12-second prompt on T3, G6 and P1 stopped showing the right height. To go back, copy them over the current ones and run `python3 tools/sync.py`.
- `_backup_2026-12-28_before_check_button/` holds the pages, `app.js`, `style.css`, `card.json`, this file and the tick button's picture from before the जाँचें button. To go back, copy them over the current ones and run `python3 tools/sync.py`. The older versions below use the tick too: for them, also copy `btn_tick.webp` from `_art_src/replaced_2026-12-28/l4/` into `assets/l4/`.
- `_backup_2026-12-28_before_page_changes/` holds the pages, `app.js`, `style.css`, `card.json`, the lists, the eleven replaced recordings and two pictures from before the changes to pages 2 to 8 (T2 to G5). To go back, copy them over the current ones and run `python3 tools/sync.py`.
- `_backup_2026-12-28_before_blink/` holds the pages, `app.js`, `style.css`, `card.json` and this file from before the boy and the easel moved and the blink came in. To go back, copy them over the current ones and run `python3 tools/sync.py`.
- `_backup_2026-12-28_before_title_page/` holds the pages, `app.js`, `style.css`, `card.json` and this file from before the new title page. `_art_src/replaced_2026-12-28/` holds the seven files it put out of use, in the folders they had in `assets/`, two more that the changes to pages 5, 7 and 8 put out of use (`l4/keypad.webp`, `l4/bg_track.webp`), and the tick button (`l4/btn_tick.webp`). To go back, copy the first over the current ones and the second into `assets/`, then run `python3 tools/sync.py`.
- `_backup_2026-12-24_before_bg_music/` holds the pages and `app.js` from before this music. To go back, copy them over the current ones and run `python3 tools/sync.py`.
- `_backup_2026-12-24_before_claw_game/` holds the pages, `card.json` and the lists from before page P4. To go back, copy them over the current ones and run `python3 tools/sync.py`.
- `_backup_2026-12-24_before_review_changes/` holds the pages, pictures and sounds from before the 32 review points of 24 December. To go back, copy them over the current ones and run `python3 tools/sync.py`.
- `_art_src/replaced_2026-12-24/` holds the six files those changes put out of use.
- `_backup_2026-12-24_before_new_voice/` holds the pages and all 105 clips from before the new voice, including the reference lesson's three bird-screen clips. To go back, copy them over the current ones.
- `_backup_2026-12-23_before_figma_layout/` holds the files this layout replaced, with the seven voice clips it changed. To go back, copy them over the current ones.
- `_backup_2026-12-23_before_reference_layout/` is an earlier version, complete and playable.

## Status

Review build. All 114 voice lines are in, from the recordings given on 1 January 2027, and everything on the screen is timed to them. `AUDIO_RECORDING_LIST.md` names six lines worth a listen before release.
