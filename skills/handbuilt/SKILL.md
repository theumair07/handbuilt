---
name: handbuilt
description: Design and build standards for websites that look made by a professional, not by an AI template. Covers mockups, landing pages and full sites in HTML/CSS, Bricks, Kadence, Elementor or any other builder, plus an automatic page check at five screen sizes. Use when the user asks to design a page, make a mockup, build or rebuild a website, section, header, footer or form, turn a design into a builder page, fix a page that "looks like AI", or says "check this page", "QA the page" or "is it ready to launch". Do not use for text-only content, SEO research or server work.
license: MIT
metadata:
  author: Umair Khan
  version: "2.0.0"
---

# Handbuilt

Build web pages that look designed by a professional for this one client. Every page takes its direction from the project, follows fixed design rules, uses the builder's own features, and passes a check before it counts as done.

This skill holds rules, not ready-made designs. The user's instructions decide what is built. An instruction from the user, or the client's written brand guide, wins over a rule here. When that happens, follow it and name the rule that was set aside.

## Pick the mode

- **Design or mockup:** steps 1, 2, 4 and 5.
- **Build in a builder:** all steps.
- **Check only:** go to step 4 and report. Change nothing until the user agrees.

## Step 1: Read the project and set the direction

Read `references/direction.md` in full and follow it. The project comes first: its instructions file (CLAUDE.md, AGENTS.md or the tool's rules file), brief, brand files, photos and existing pages. Whatever is written there is decided, so do not ask for it again. Ask only for what is missing and would change the design, one question at a time. If the user is not available or wants no questions, choose sensibly and list the assumptions at hand-over.

- Who the visitor is, and the one action they should take.
- Direction: character, world, and level (clean default, or one special part).
- Colours and fonts.
- **Button style: flat or soft 3D.** One style for the whole site. Use flat when nothing is said.
- Platform: plain HTML, or which builder.
- Content: supplied by the client, or to be written? Supplied text is used exactly as it is. Also logo, photos and contact details.
- Photo source: the client's own, stock, or AI images. This is the client's choice.

Write the answers in the project's instructions file (CLAUDE.md, AGENTS.md or the tool's rules file) under `## Site style`, so every later page matches. For a single mockup with no project around it, a comment at the top of the HTML is enough.

## Step 2: Design

Tell the user the direction in three lines and carry on. Read `references/design-rules.md` in full before writing any layout. Plan the sections first: purpose, layout and background of each one. Then build the header and hero, take a screenshot and look at it in full size. Continue only when it looks like the work of a good designer. If it does not, fix the font, colours, photo and spacing before anything else.

If the user gave reference sites, name what makes them work (spacing, type size, layout rhythm, photo style) and use those qualities. Do not copy their logo, text, images or exact layout.

## Step 3: Build

Read `references/build-rules.md`, then only the file for the platform in use:

- Plain HTML, CSS and JavaScript: `references/html.md`
- Bricks: `references/bricks.md`
- Kadence: `references/kadence.md`
- Elementor: `references/elementor.md`
- Anything else: apply the build rules and look up the builder's own documentation.

## Step 4: Check

1. Run the page check on every finished page. Use `py` on Windows and `python3` on Mac or Linux:

   `py "<this skill's folder>/scripts/page_check.py" <URL or HTML file> --out "<project>/qa/<page name>" --buttons flat`

   Use `--buttons soft3d` when that is the site style. Add `--live` just before launch. It opens the page and moves the mouse over links and buttons. It never clicks or submits.
2. Get a fresh review of the screenshots. If your tool can start a sub-agent, start one with `references/page-review.md` as its instructions, and give it the screenshot folder, the script's output, the site style, and the mockup or reference if there is one. Choose a strong model, because it judges design. Otherwise review the screenshots yourself by following `references/page-review.md`. The review lists problems and edits nothing.
3. Fix every FAIL and every problem that is real. A WARN needs a look, not always a change.
4. Run the check again. One round is fixing plus checking. Stop after 3 rounds and report what is still open. Do the fresh review in the first round, and once more only if the layout changed a lot. Its opinions on taste do not override the direction or the design rules.
5. Try every interactive part yourself at phone and desktop width: menu, tabs, form fields, sliders. The script does not test them.

If the script cannot run, or the page sits behind a login, say which checks were not done. Never report a check that did not happen.

## Step 5: Hand over

Keep it short:

- What was built, and where.
- The direction, in one line.
- Check result: what passed, and what is still open.
- What differs from the mockup, and why.
- Problems noticed in the client's text, if any.
- Dummy content that must be replaced before launch.
- Any custom code, and which native option was tried first.

## Always

- Ask before publishing, deleting, or changing a live site.
- Never invent reviews, prices, client names, awards or numbers. Use clearly marked placeholders.
- Never put passwords or keys in page code or project files.
