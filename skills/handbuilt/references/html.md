# Plain HTML, CSS and JavaScript

- Use real elements: `header`, `nav`, `main`, `section`, `footer`, `button` for actions, `a` for links, `label` for fields.
- Put colours, fonts, spacing and radius in CSS variables on `:root`. Style by class, with no inline styles.
- One class per repeated part: `.btn`, `.card`, `.field`, `.badge`. These names also help the page check find them.
- Layout with grid and flexbox. Let text set the height, with no fixed heights on text boxes.
- Write phone styles first and add `min-width` queries. Test at 360px from the start.
- Set `box-sizing: border-box` globally and `max-width: 100%` on images. Give images `width` and `height` so the page does not jump.
- Inline SVG icons with `fill` or `stroke` set to `currentColor`.
- Use as little JavaScript as possible. `details` and `dialog` cover many accordions and popups.
- Respect `prefers-reduced-motion`. Content must be visible even if a script fails.
- If the page will later move into a builder, use only layouts it can make: containers, grids and cards.
- One-page site menus: in a mockup, normal `#section` links are fine and keep working without JavaScript. Before launch, use real paths such as `/services/`, with a small script that scrolls to the section and a server rule that returns the same page for those paths. If the host cannot do that, tell the user and let them decide.
- A form needs somewhere to send to. In a mockup, mark it as a demo. Before launch, connect it to a form service or the site's own backend, and test it.
- A single-page app uses real paths through the History API, not `#` routes.
