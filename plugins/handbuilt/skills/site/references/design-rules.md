# Design rules

Contents: removal test, motion, shadows, buttons, borders and lines, hover and focus, links, text, badges, eyebrows, icons, photos, forms, layout, section backgrounds, tables, sticky items, phones, look at the page.

Items marked (script) are tested by `scripts/page_check.py`. The rest need eyes.

## Removal test
For every decorative element, ask what job it does: guide the eye, show a state, group things, carry the brand. Take it away in your mind. If nothing is lost, delete it and do not replace it with another effect.

## Motion
- None by default beyond quick colour changes on hover. Add motion only when it explains something: what opened, what changed, what comes next.
- Short: about 0.15 to 0.25 seconds for controls, up to 0.6 seconds for a section appearing once.
- No loops, bouncing, parallax, or scrolling taken over by a script.
- All content is visible without JavaScript and with reduced motion switched on.

## Shadows
- No coloured shadow or glow anywhere, such as a blue haze under a blue button. (script)
- No `text-shadow` and no `drop-shadow()`. (script)
- A card may have a very faint shadow, about as light as a border: `0 1px 2px rgba(0,0,0,.05)`. Never large, soft or lifted, and it never grows on hover. (script)

Why: big soft shadows and glows are the clearest sign of a generated template.

## Buttons
One style per site, in every place: header, hero, sections, forms.

- **Flat:** solid fill, or border only. No shadow in any state. (script)
- **Soft 3D:** fill slightly lighter at the top and darker at the bottom, a light line inside the top edge, a darker line inside the bottom edge, and a small neutral shadow. No glow. When pressed, it moves down a little.

```css
/* soft 3D: set the three fills from the brand colour */
.btn {
  background: linear-gradient(to bottom, var(--btn-light), var(--btn) 45%, var(--btn-dark));
  box-shadow: inset 0 1px 0 rgba(255,255,255,.5), inset 0 -3px 0 rgba(0,0,0,.2), 0 4px 10px rgba(0,0,0,.18);
}
.btn:active { transform: translateY(2px); box-shadow: inset 0 3px 6px rgba(0,0,0,.3); }
```

- Button text stays on one line at every size. (script)
- An icon in a button changes colour together with the text. Draw it with `currentColor`.

## Borders and lines
- Cards, boxes, callouts and form fields have a thin 1px border.
- No lines between page sections, under the header or above the footer, and no `<hr>`. Separate sections by background. (script)
- No lines around heading groups, between nav items, or between every row of a list.

## Hover and focus
- Hover changes colour, border colour or background. Never a new shadow.
- Something with a border changes only that border's colour. Same width, same corner radius, no second ring. (script)
- Keyboard focus must always be visible. Bordered element: border turns to the accent colour. Element without a border, such as a text link or filled button: a clear outline that stands out from the background behind it, light on dark bands.

## Links
- Never underlined, not even on hover. Use the accent colour, darker on hover. (script)
- In running text the link colour must be clearly different from the text around it, because nothing else marks it.

## Text
- A paragraph under a heading is not wider than the heading block. Set the same `max-width` on both, and check it in the screenshots. Lines break at natural points, with no single word left alone.
- Text is readable on its background: contrast at least 4.5:1, or 3:1 for large text. (script, estimate)
- One H1 per page, and heading levels in order. (script)

## Badges, pills, chips, counters
- At least 8px of clear space on the left and right of the text, and the text is centred. (script)
- The shape grows with the text. Use a pill with padding, not a fixed circle the text is squeezed into.

## Eyebrows
None. Never put a small label above a heading, with or without a dash, line or dot, in any section or card. (script) If the label holds something useful, such as the city or the service, put it in the heading or the text below. Breadcrumbs, and the date or category of an article, are not eyebrows.

## Icons
- Never emoji as icons. Use inline SVG or one icon set, such as Lucide, Phosphor, Heroicons or Font Awesome. (script)
- One icon style per site: same line weight, same corners.
- Brand icons are the brand's real logo, from Simple Icons, Font Awesome Brands or the brand itself. A plain chat bubble is not WhatsApp.

## Photos
- The client chooses the source: own photos, stock or AI images. With no answer, use real photos that fit the business and place: the client's own first, then licensed stock such as Unsplash or Pexels.
- No emoji, gradient or grey block in place of a photo.
- Every image has an `alt` text, or an empty `alt=""` when it is only decoration. (script)

## Forms
- Every text field has a visible label and a placeholder showing an example, such as "e.g. Sara Ahmed". (placeholder: script)
- Dummy phone, email and address are fine in a mockup. List them at hand-over.

## Layout
- Never a page of only text. Use cards with photos, icons, boxed sections and varied layouts.
- Vary the layout from section to section: split, cards, image cards, quote, steps, list with photo. Do not repeat three equal cards down the page.
- Avoid bento grids (boxes of mixed sizes fitted together). Use one only when the content really has parts of different weight, such as one main service and several small ones, and no simpler layout shows that.
- No half-empty hero or section. If the text fills one half, the other half holds a photo, a fact card or a logo box. Otherwise widen the headline to about 80% of the container.
- Not everything sits on the left. Centre section heads and card rows where it suits. No search bar or form stranded on the left.
- Spacing follows one scale across the page.

## Doubts before the action
Answer the visitor's main worries, such as price, time, trust and what happens next, before or beside the place where they are asked to book or pay. With supplied content, use the client's own text for this and report what is missing.

## Section backgrounds
- Alternate white and colour: white, light grey, white, soft brand tint. Never two coloured sections in a row. (script, estimate)
- Grey, tints, photos and dark bands all count as colour. The section before a dark footer is white.
- A dark footer is a neutral near-black such as `#1D1D1D`, not brownish.

## Tables
One card, one cell colour. The header row may have a light grey fill. No dark rule above it.

## Sticky items
- Only the site header and an article's "On this page" list may stay in place while scrolling. (script)
- That list never gets its own scrollbar. If it is taller than the screen, let it scroll with the page. (script)

## Phones
- The smallest screen is 360px. Nothing is cut off and nothing scrolls sideways. (script)
- Design the phone layout, do not only let things stack. A row that cannot fit gets its own phone version.
- Logo, menu, contact route and main button are present and easy to tap, in the header and in the footer.

## Look at the page

Ask these of the screenshots:

1. At first sight, does it look trustworthy and well made for this trade? Judge the font, the colours and the hero at full size. Within 5 seconds, is it clear what this is, who it is for and what to do next?
2. Would it still fit if the logo were changed to a different business? If yes, the photos, words or colours are too generic.
3. Is anything cut off, squeezed, overlapping or oddly wrapped?
4. Is any section half empty, or the same as the one before it?
5. Do photos fit the business, and are all icons from one family?
6. Do the spacing, buttons and corners match from top to bottom?
7. Is the phone version designed, or only stacked?
8. Is something missing that a visitor expects: phone number, address, menu, price, proof?
