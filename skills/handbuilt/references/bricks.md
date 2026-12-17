# Bricks

If dedicated Bricks skills are installed, use them for element data, schemas and editing. This file only says what to prefer.

- Structure: Section, Container, Block, Div. Use these instead of HTML pasted into a Code element.
- Set colours, typography, buttons and fields in Theme Styles and the colour palette. Use variables for spacing.
- Style with global classes, not on each element ID. One naming pattern across the site.
- Use Components for parts that repeat with different content.
- Reviews, services, team and posts: Query Loop with dynamic data.
- Header, footer, single and archive pages: Templates with conditions.
- Use native Accordion, Tabs, Slider, Form, Popup, Interactions and Conditions before any script.
- Hover styles: the `:hover` state in the builder. Icon colour on hover: the icon's own hover setting, or an SVG using `currentColor`.
- Phone layouts: the built-in breakpoints (mobile landscape and mobile portrait), not typed media queries. Check the site's breakpoint settings first, because they can be changed.
- Link underline: turn it off in Theme Styles for normal and hover, so it holds on the whole site.
- Regenerate CSS files and clear the cache if a change does not show.
