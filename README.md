# Handbuilt

A Claude Code plugin for designing and building websites that look made by a professional, not by an AI template. It works for plain HTML, Bricks, Kadence, Elementor and other builders.

## What is inside

- **Skill `site`:** reads the project and follows your instructions. The default is a clean, simple design; a special section is added only when the business needs it or you ask. Then it applies design rules (shadows, borders, buttons, links, icons, photos, forms, layout, phones) and build rules (the builder's own features first, custom code last).
- **Agent `page-checker`:** looks at screenshots of the finished page and lists what a careful client would complain about. It edits nothing.
- **Script `page_check.py`:** opens the page at 360, 390, 768, 1024 and 1440 px, tests the measurable rules and saves screenshots. It never clicks or submits anything.

## Install

You need Claude Code, Python 3.9 or newer, and Chrome or Edge.

1. In a terminal, run:

   ```
   claude plugin marketplace add theumair07/handbuilt
   claude plugin install handbuilt@handbuilt-tools
   ```

2. Install the one Python package the page check needs:

   - Windows: `py -m pip install playwright`
   - Mac or Linux: `python3 -m pip install playwright`

3. Start a new Claude Code session.

## Use

Ask in your own words:

- "Design a landing page for a dentist"
- "Build this mockup in Bricks"
- "Check this page: https://example.com"

Or type `/handbuilt:site`.

Claude reads the project first, so keep the brief, brand files and photos in the project folder. Say what is not written there: colours, fonts, button style (flat or soft 3D), and whether photos are your own, stock or AI. It saves the decisions in the project so every page matches.

## Update

```
claude plugin marketplace update handbuilt-tools
claude plugin update handbuilt@handbuilt-tools
```

## Change a rule

- Design rules: `plugins/handbuilt/skills/site/references/design-rules.md`
- Direction and character: `plugins/handbuilt/skills/site/references/direction.md`
- Build rules: `plugins/handbuilt/skills/site/references/build-rules.md`

A rule marked (script) is also tested in `scripts/page_check.py`, so change both. Raise `version` in `plugins/handbuilt/.claude-plugin/plugin.json` after every change, or nobody receives the update.

## License

MIT. Made by Umair Khan.
