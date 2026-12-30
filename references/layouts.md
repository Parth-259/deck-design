# Layouts

All measurements are for a 1920 × 1080 canvas. Side margins are 86 to 96px. The footer sits at 1019px, so content ends by 990px. Each name matches a `<section id>` in `assets/template.html`.

| Layout | Use it for | Limits |
|---|---|---|
| `cover` | First slide. Logos top left, date top right, partner name × BECon 2027, one line, up to 4 stats, outlined 2027 behind. | One line of up to 15 words |
| `about` | What BECon is. Text left, tall photo right, stat strip. | 3 lines, 4 stats |
| `inside` | Contents. 3 × 2 or 3 × 3 cards on the blurred background. | 6 to 9 cards, one line each; for 9, set the row height to 230px |
| `section` | Divider in long decks. Outlined number, title, list of what follows. | 7 items |
| `slab-right` | One main deliverable, photo on the right. The workhorse of the deck. | 3-line description, 4 to 8 chips |
| `slab-left` | The same, mirrored. Alternate with `slab-right`. | As above |
| `split` | A deliverable with a centred headline over a photo card and a text card. Suits longer decks. | 2-line description, 6 chips |
| `pair` | Two small deliverables stacked, photos on opposite sides. | 2 lines and 2 or 3 chips each |
| `numbers` | Quantities. Headline left, 2 × 2 cards with big numbers right. | 4 cards, one line each |
| `steps` | How something works. Headline and photo on top, 4 steps below on lines that deepen in blue. | One sentence per step, above its line |
| `rows` | A partner title with its fee. Name and fee left, label and value rows right. | 5 rows, values up to 6 words |
| `costing` | Every deliverable with its price, in two cards grouped by section. | 8 rows and 2 headings per card; use a second slide beyond that |
| `total` | The total as one huge blue figure, with cards for its parts. | 3 to 6 cards |
| `payment` | Stages of payment, each under a coloured line. | 3 stages, 2 lines each |
| `closing` | Closing line, contact and logos in one card on a full photo. | One contact |

## The slab, in detail

This order is what makes the deck recognisable:

1. Kicker: the partner's role, in blue capitals (31px).
2. Serif title (74px, 80px line height).
3. Description (26px, 38px line height).
4. Hairline.
5. "What [Partner] gets" (26px bold).
6. White pill chips, each with a numbered blue circle (74px tall, or 62px with `small` when there are more than 6).

The text column is centred vertically and is about 900px wide. The photo takes 720 to 862px, runs the full height, touches the slide edge, and is rounded only on its inner corners.

Chips wrap on their own. If rows look ragged, reorder the chips by length or add `even` to the group for two equal columns.

## Choosing between similar layouts

- One deliverable that sells the deck: `slab-*`. Several small ones: `pair`.
- The number is the message: `numbers`. The process is the message: `steps`.
- The partner mainly buys a title: `rows`, with the fee large.
- Avoid the same layout more than three times in a row.

## Charts and maps

Draw charts flat in royal blue, with `#8C9DE0` for secondary bars, direct labels and no gridlines or legend. Draw maps in tints of the blue, with dark `#141B34` labels. The cities or regions shown must match the number in the text.
