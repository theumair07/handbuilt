# Build rules

## Native first
Before adding any custom code, look for a feature of the builder, theme or an installed plugin that does the job.

1. Element or block, such as the builder's container, form, accordion or slider.
2. Setting, such as hover colour, breakpoint value or sticky header.
3. Global feature: style, class, component, template, popup.
4. Repeated items (reviews, services, team, posts) come from the builder's query loop and real data, not copied cards.
5. Only then custom code. Say which native option was checked and why it was not enough.

Why: the client or a team member must be able to edit the site later without a developer.

## Custom work is global
Write it once in a shared place: a global class, a component, a template or the child theme. Never repeat it page by page. Never edit a parent theme or plugin file.

## One source for style
Set colours, fonts, spacing, button and field styles globally before building pages. No typed-in colour codes on single elements.

## Common sense over the mockup
A mockup is the default, not a law.

- Something clearly wrong for a visitor is not copied: a phone footer with no logo, a page with no way back, unreadable text, a missing button. Fix it and report it.
- A matter of taste is flagged in one line for the user to decide.
- If the builder cannot match a detail natively, choose the closest native result and say so.

## Work safely
- Build on staging or a draft page. Ask before changing a live page.
- Take a backup or revision before large changes.
- Finish and check one page before building the rest from it.

## Before launch
- No `#` in live page URLs or links. Use real paths such as `/services/repairs/`. The accessibility link "Skip to content" is the one exception.
- Dummy content, `[placeholders]` and staging links are gone.
- Forms are tested with the user's permission and reach the right inbox.
- Title and meta description are set, indexing is on, and the 404 page works.
- `http`, `https`, `www` and non-`www` all reach the final address in one redirect.
- Images are compressed and sized for their place.
