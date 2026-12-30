---
name: becon-deck-design
description: Design system for BECon 2027 sponsorship and partnership decks (eDC IIT Delhi). Use when creating, restyling or reviewing a BECon'27 deck, slab, proposal or pitch slide.
---

# BECon 2027 deck design

This skill covers how a BECon 2027 deck looks. It holds no facts: no partner names, prices, reach numbers, deal terms or contacts. Take every fact from the person's brief. If one is missing, leave a visible `[placeholder]` and list it when you deliver. Never carry a fact over from an older deck without asking.

## Files

- `assets/deck.css`: colours, type and components. Use it as is.
- `assets/template.html`: one placeholder slide per layout. Copy the `<section>` blocks you need.
- `assets/bg/`: ready backgrounds made from real BECon and IIT Delhi photos (campus, crowd, stage, tables, panel, networking, team). The set is a starting point, so vary it with the partner and the slide. The first word of each name is its preset.
- `references/layouts.md`: which layout to use, its measurements and its text limits. Read it before planning slides.
- `scripts/make_backgrounds.py`: turns event photos into the faded backgrounds.
- `scripts/render.sh`: turns the HTML into a PDF and one PNG per slide.

## The look

Warm off-white paper, a barely visible photo of the campus or event, soft periwinkle glows, near-black text and one royal blue. A tall, narrow serif carries the headlines and a clean sans carries everything else. It should read like an editorial brochure: calm, spacious, confident.

### Colour

| Role | Value |
|---|---|
| Paper | `#F0EDE7` |
| Ink (headlines, labels) | `#12151F` |
| Body text | `#2A2F3D` |
| Royal blue (the only accent) | `#2446C1` |
| Glow | `#B6C8F0` |
| Dots and arcs | `#4A68CD` at 30 to 50% opacity |
| Hairline | `#B9BAC1` |
| Card | `rgba(249,248,246,.86)`, white 1px border, 26px radius, soft blue-grey shadow |
| Dark card (at most one per slide, few per deck) | `#141B34` |

A partner's own colour may appear in its logo and, as a pale tint or thin line, to separate a second category. It never replaces the blue.

### Type

- **Instrument Serif**, regular and italic: headlines, card titles, large numbers.
- **Inter**, 400 to 700: body, labels, chips, tables, footers.
- **The signature move:** set the key phrase of a headline in blue serif italic, with the rest upright in ink. Use one phrase per headline, usually the second half.
- Kickers are blue Inter bold capitals, letterspaced `.07em`. Use them for the partner's role or the section, not as decoration on every slide.
- On a 1920 × 1080 canvas: cover 190 to 236px, headlines 68 to 116px, big numbers 62 to 176px, body 26 to 36px. Nothing is smaller than 24px except the footer (20px).
- The rupee sign is drawn in Inter, so it looks the same on every machine. Wrap it: `<span class="rs">₹</span>`.

### Background, on every slide

Layer it in this order: paper, faded photo (about 18% strength, 33% on the cover, with people or buildings still recognisable), one or two blue glows, dot grid at top right, three concentric arcs at bottom left. Leave out the dots or arcs where a photo covers that corner.

- Never use a plain or gradient-only background, and never cover the faded photo with solid blocks. It is the most recognisable part of the design.
- Pick background photos without large lettering or screens behind the text. If words show through, change the photo, blur it or lower `--strength`.
- Contents, costing and total slides use a heavily blurred photo under a warm grey veil.
- The closing slide uses a real team or stage photo, darkened a little, under one card.

### Photos

- Use real BECon, eDC or IIT Delhi photos: stage, audience, stalls, campus. No stock photos and no AI-made event photos.
- A photo is either full height at one side (37 to 45% of the width, inner corners rounded 40px) or inside a card. Alternate the side from slide to slide.
- Crop to faces, the stage or the branding. Check that no unrelated sponsor's logo dominates. If a past sponsor shows, tell the person.
- With no suitable photo, keep the labelled placeholder panel and say which photo is needed.

## Keep text very light

This is the correction that comes up most, so treat it as a hard limit. A sponsor should get each slide in five seconds.

- One idea per slide: a headline, one short line or paragraph, and either chips, a few numbers or a few rows.
- Descriptions run to 2 or 3 lines. Chips and row values are 2 to 6 words.
- If a slide needs a second paragraph, cut it or split the slide. Never shrink the type to fit.
- Do not repeat on one slide what another slide already says.
- Write plainly. No slogans, filler adjectives or explanations of why the slide matters.

## Workflow

1. **List the facts** from the brief and mark the gaps. If the person has an existing deck, read its live version first and keep their own edits.
2. **Plan the slides**, choosing a layout for each from `references/layouts.md`. Usual order: cover, about, what's inside, one slide per deliverable, costing, total, payment, contact. Leave out what the brief does not need. Add section dividers only above about 12 slides.
3. **Choose the backgrounds** from `assets/bg/`, or make new ones when the person has better photos:
   `python3 scripts/make_backgrounds.py --photo stage.jpg --preset left --out assets/bg/left-stage.jpg`
   Vary the photo between slides and keep the treatment the same.
4. **Build** by copying sections from `assets/template.html` and filling them in. If the person wants an editable deck in another tool, rebuild the same measurements there, with live text and never flattened images of text.
5. **Render and look at every slide:** `scripts/render.sh deck.html out/`. Fix problems and render again.
6. **Deliver** the editable deck and a PDF that match, plus the list of placeholders still open.

## Check before delivering

- [ ] Every slide has its background, and text on it is easy to read.
- [ ] No text overflows, touches a photo or drops below 24px.
- [ ] Each headline has at most one blue italic phrase, and no headline ends in a one-word line.
- [ ] Chips and cards line up in even rows, and gaps are equal.
- [ ] Photos alternate sides, and logos are sharp, undistorted and equal in visual height.
- [ ] The footer reads `[Partner] × BECon 2027`, and page numbers match the final order.
- [ ] Contents, costing, total and payment agree with each other.
- [ ] Names are written `BECon 2027` and `eDC IIT Delhi`, and the partner's name follows its own spelling.
- [ ] No placeholder, or fact from another partner's deck, is left by accident.
