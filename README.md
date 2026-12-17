# Handbuilt

An agent skill for designing and building websites that look made by a professional, not by an AI template. It works for plain HTML, Bricks, Kadence, Elementor and other builders.

It works in Claude Code, Cursor, Codex, Antigravity, Gemini CLI, Copilot and other tools that read agent skills.

## What is inside

- **`SKILL.md`:** reads the project and follows your instructions. The default is a clean, simple design; a special section is added only when the business needs it or you ask.
- **`references/`:** design rules (shadows, borders, buttons, links, icons, photos, forms, layout, phones, motion), build rules (the builder's own features first, custom code last), and notes for HTML, Bricks, Kadence and Elementor.
- **`references/page-review.md`:** instructions for a fresh review of the finished page from its screenshots. Tools with sub-agents run it separately; others follow it directly.
- **`scripts/page_check.py`:** opens the page at 360, 390, 768, 1024 and 1440 px, tests the measurable rules and saves screenshots. It never clicks or submits anything.

## Install

You need Node.js (for the installer), Python 3.9 or newer, and Chrome or Edge.

1. Install the skill for all your projects. The installer asks which tools to add it to:

   ```
   npx skills add theumair07/handbuilt -g
   ```

   For one project only, run it inside that project without `-g`.

2. Install the one Python package the page check needs:

   - Windows: `py -m pip install playwright`
   - Mac or Linux: `python3 -m pip install playwright`

3. Start a new session in your tool.

**Without the installer:** copy `skills/handbuilt` into your tool's skills folder, for example `~/.claude/skills/handbuilt` for Claude Code.

## Use

Ask in your own words:

- "Design a landing page for a dentist"
- "Build this mockup in Bricks"
- "Check this page: https://example.com"

In Claude Code you can also type `/handbuilt`.

The agent reads the project first, so keep the brief, brand files and photos in the project folder. Say what is not written there: colours, fonts, button style (flat or soft 3D), and whether photos are your own, stock or AI. It saves the decisions in the project so every page matches.

## Update

```
npx skills update handbuilt
```

## Change a rule

- Design rules: `skills/handbuilt/references/design-rules.md`
- Direction and character: `skills/handbuilt/references/direction.md`
- Build rules: `skills/handbuilt/references/build-rules.md`

A rule marked (script) is also tested in `scripts/page_check.py`, so change both. Raise `version` in `SKILL.md` after every change.

## License

MIT. Made by Umair Khan.
