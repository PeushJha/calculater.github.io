# Peush's reel editing style (the house style)

This is the standing brief for every video Peush sends. When a raw video arrives, start editing right away using these rules. Do not ask what to change. Topics change from video to video, but the editing style stays exactly like this.

Reference: a 46 s Hindi/English reel ("You don't need to know how to code to create a premium looking website with AI"). Contact sheets (one frame every 0.5 s) and key frames are in `reference/`.

---

## 1. Hard rules for cutting raw footage (always, no exceptions)

1. **Cut every pause.** No silence longer than about 0.15 s between phrases. The reference has zero gaps over 0.25 s for its whole length. Cut tight on the breath, but leave 2–3 frames of air so words aren't clipped.
2. **Cut repeated parts. Keep only the final take.** When a line is said more than once (restarts, fumbles, "ek second", rerecorded sentences), keep the **last** complete version and delete every earlier attempt.
3. **Cut every moment he looks out of frame.** If his eyes or head turn away from the lens (checking notes, a screen, off to the side), delete that stretch, even if the audio is fine.
4. Also cut: false starts, filler ("umm", "matlab", "toh basically" when it adds nothing), clapping or sync marks, and dead air at the start and end. The video starts on the first word of the hook.
5. Keep his natural Hinglish delivery. Don't change the meaning or the order of the final takes.

## 2. Format

- 9:16 vertical, 1080×1920 export (reference is 720×1280 at 29.97 fps). 30 fps.
- Length: as long as the content needs after the cuts. The reference is about 46 s.
- Loudness: normalize the voice to about −14 LUFS, peak at −1 dB. Clean, close-mic sound.
- Pacing: the layout or the on-screen element changes every **1.5–3 s**. Something is always moving or appearing. No shot sits unchanged for more than about 4 s.

## 3. Look and feel

| Element | Spec (measured at 720×1280; scale ×1.5 for 1080×1920) |
|---|---|
| Canvas background | Warm off-white `#EEEEE9`, with a faint square grid (~46 px cells, lines ~`#E2E2DC`) and a few very faint large circular arcs, like a Figma canvas |
| Headline font | Bold neo-grotesk (Inter Display / SF Pro Display Bold / Helvetica Neue Bold), near-black `#111111` |
| Accent font | Condensed italic serif (Instrument Serif Italic style) |
| Accent color | Blue `#3B82F6` (highlight words, buttons, selection boxes, the CTA word) |
| Success color | Green `#22A55B` (Selected ✓, Copied ✓, check icons) |
| Other accents | Yellow sticky note `#F2D04B`, red progress bar `#E5484D` |
| UI cards | White macOS-style window: rounded ~14 px corners, red, yellow and green traffic lights top-left, soft shadow |
| Selection box | Figma-style blue frame (1.5 px `#3B82F6`) around cards **and around the talking-head video**, with round corner handles and pill-shaped mid-edge handles |
| Cursor | A black macOS arrow cursor drags, resizes and clicks the cards |

## 4. The 5 layouts (rotate between them)

### A. Split canvas (the default, about 65% of the runtime)
- Off-white grid canvas fills the frame.
- **Talking head** in a selected frame: x 75–645, top at y≈677, bleeding off the bottom edge (about 79% of the width, bottom 47% of the frame). Framed chest-up.
- **Caption** directly above the video frame (centered at y≈637): bold sans, ~44 px, black.
- **Visual card** in the upper zone (about y 330–620, x 108–613) illustrating whatever he is saying *right now*.
- Optional **title** at the top (y≈190, bold, ~52 px) for the hook or section label, e.g. "Premium Website", "Free Wale Bhi", with an optional second line in the italic serif, white text on a blue highlight block that types on ("Just One Prompt").

### B. Blurred focus
- His footage full-screen, heavily blurred (gaussian ~40 px) and darkened to ~35% brightness.
- A white UI card **centered** in the frame (search box, chat bubble, etc.).
- White caption at about y≈900 (70% down).
- Used for the "problem" beat and the "here's what you tell the AI" beat.

### C. Full-screen punch-in
- His footage fills 9:16, slightly zoomed (about 115–130%), no canvas.
- White semibold caption centered at about y≈830 (65% down).
- Used for transition lines and emphasis: "For example", "So in simple words".

### D. Kinetic type card
- Blank canvas, no face.
- Small, widely letter-spaced caps ("T O  B E  H O N E S T"), then a big condensed italic serif in black ("KUCH DESIGNS"), then the punch word in the same serif in **blue** ("PREMIUM"), each line blurring in.
- Used once per video for the twist or the honest-take moment.

### E. End card
- Off-white background, fades up from black.
- Brand name in the large italic serif ("Creators Suite"), URL below in blue, a tiny full URL under that.
- Holds about 3 s. This is the sponsor or brand slot. Use whatever brand or link Peush gives for that video; leave it out if he doesn't give one.

## 5. Captions (word-by-word karaoke)

- Show 1–3 words at a time, centered, one line.
- Words already spoken: solid (black on canvas, white on video). Upcoming words in the chunk: light gray (~35% opacity). Each word turns solid exactly when it's spoken.
- Each new chunk enters with a quick blur-to-sharp fade (~0.2 s).
- **Keywords in blue** `#3B82F6`: tool names, brand names and the key noun of the sentence (e.g. "Motionsites", "Claude", "design").
- Romanized Hinglish, spelled as spoken ("Sabse pehle yeh website open karo"). No punctuation except "?".

## 6. Visual cards: the on-screen vocabulary

Build a card for every idea he says. Each one appears **on the word it illustrates** and changes when the idea changes. The reference uses these patterns; reuse them for any new topic:

| Pattern | When to use | Example in reference |
|---|---|---|
| Window card with title, two subtitle lines, a gray bar and a blue button | Introducing the promise or topic | "Professional Website / Premium / Professional" + "One prompt" |
| Window card with a search bar that types on, then a result row | "Open this website / search this" | "Motionsites" typed, result appears |
| Feature card with a `</>` icon and a phrase | The problem statement | "Coding seekhne" (on blurred layout) |
| Dark window with a grid of screenshots | "There are hundreds of X here" | "Hundreds of designs" gallery |
| Row of 3 icon chips, with the selection moving chip by chip in sync with speech | Listing options or categories | E-commerce → Portfolio → 3D websites |
| Card with a button that the cursor clicks: blue → green ✓ | Any action step | "Select" → "Selected ✓", "Copy" → "Copied ✓" |
| Checklist card, green check rows appearing one by one | Listing what you get | "Online store ✓ Clothes ✓ Poora online store" |
| Chat input with a blue right-aligned bubble | What you type into an AI | "Prompt paste", "Yeh design bana kar do" |
| Label + red segmented progress bar counting up (62% → 95% → 100%) | "It builds the whole thing" result | "Poori website" |
| Blue gradient app-icon tile with glow (gift, star, etc.) | Free, bonus or value statements | Gift icon under "Free Wale Bhi Kaafi Hai" |
| Yellow sticky note | The lead magnet or what to comment for | "Full prompt / Poori guide" |

Animation for every card: it appears small at its top-left corner, and the **cursor drags the bottom-right handle out** to full size (about 0.4 s, ease-out). Or it pops in with scale 0.9 → 1 + blur → sharp. Button and state changes happen on a cursor click. Cards leave with a quick fade, or a hard cut to the next layout.

## 7. Story structure the edit follows

| Time (ref) | Beat | Layout |
|---|---|---|
| 0–4 s | **Hook**: the promise in one line ("You can build a premium and professional website with just one prompt") | A + title + highlight line |
| 4–7 s | **Problem / objection removed** ("aur iske liye coding seekhne ki bhi zarurat nahin") | B |
| 7–27 s | **Steps**, each with its own card (open site → hundreds of designs → categories → pick one → copy the prompt → paste in Claude) | A, with one C insert ("For example") |
| 27–32 s | **Recap in simple words** ("So in simple words… aap Claude ko keh rahe ho ki bhai yeh design mujhe bana kar do") | C → B |
| 32–33.5 s | **Result** ("aur woh poori website bana deta hai") | A + progress bar |
| 33.5–36 s | **Honest twist** ("to be honest, kuch designs premium hain") | D |
| 36–38 s | **Reassurance / value** ("free wale bhi try karne ke liye kaafi hai") | A + icon tile + title |
| 38–43 s | **CTA** ("Full prompt aur poori guide chahiye? Comment DESIGN") | A + yellow note → C with the CTA graphic |
| 43–46 s | **End card** (brand / link) | E |

**CTA graphic:** full-screen punch-in (layout C) at about 130% zoom. Small italic serif "comment" in white, and right under it the keyword in big heavy sans caps in quotes, **"DESIGN"**, filled with a white-to-blue vertical gradient and a soft blue outer glow, placed at chest height (about y≈880–950). The keyword changes per video.

## 8. Transitions and motion

- Hard cuts between layouts, landing on word boundaries. No whooshes, spins or glitch transitions.
- Elements enter with a blur-in (blur 8 px → 0, opacity 0 → 1, scale 0.96 → 1, ~0.25 s, ease-out).
- The talking head in layout A can get a subtle 100% → 104% push over a long section to keep it alive.
- The cursor is visible whenever a card is being "operated".
- End card: fade from black (~0.3 s).

## 9. Sound

- Voice is the focus. Close-mic, warm, de-noised. No pauses (see rule 1).
- Optional quiet click sounds on cursor clicks and soft pops on card entrances. No loud SFX.
- If background music is used, keep it very low (about −28 dB under the voice).

---

## Workflow when a new raw video arrives (no questions, just do it)

1. Probe the file (duration, resolution, fps, audio).
2. Transcribe with word-level timestamps (Whisper or faster-whisper, Hindi/English).
3. Find repeated lines (sentences with high text similarity) and **keep only the last take** of each.
4. Detect gaze and head pose per frame (MediaPipe Face Mesh / Face Landmarker). Drop any stretch where he looks away from the lens.
5. Cut all silences over 0.15 s (voice activity detection plus the transcript timings).
6. Assemble the clean A-roll, then write the beat sheet: map each sentence to a layout (A/B/C/D/E) and a card pattern from section 6, matching the structure in section 7.
7. Render overlays (cards, captions, cursor, kinetic type) as HTML/CSS animations captured with headless Chromium/Playwright to transparent frames, then composite with ffmpeg at 1080×1920 / 30 fps.
8. Normalize the audio, export an H.264 MP4 (high quality, about 12–16 Mbps), and send it back. Include a short list of what was cut (takes removed, look-away cuts, total time saved).
