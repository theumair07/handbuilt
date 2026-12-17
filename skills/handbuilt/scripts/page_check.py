"""Check a web page against the Handbuilt design rules and save screenshots.

Usage:  py page_check.py <URL or HTML file> [--out FOLDER] [--buttons flat|soft3d] [--live]
                         [--widths 360,390,768,1024,1440]
Needs:  Python 3.9+, the playwright package, and Chrome or Edge on this computer.
Exit:   0 = no failures, 1 = failures found, 2 = the check could not run

It opens the page, scrolls, and moves the mouse over links and buttons.
It never clicks, types or submits anything.
"""
import argparse
import json
import pathlib
import sys

SLICE_HEIGHT = 1600
MAX_SLICES = 14
SHOWN = 4

# Helpers shared by every check that runs inside the page.
HELPERS = r"""
window.__hb = (() => {
  const canvas = document.createElement('canvas'); canvas.width = canvas.height = 1;
  const ctx = canvas.getContext('2d', { willReadFrequently: true });
  const rgba = c => {
    const m = /^rgba?\(([\d.]+)[, ]+([\d.]+)[, ]+([\d.]+)(?:[,\/ ]+([\d.]+%?))?\)$/.exec(c || '');
    if (m) return [+m[1], +m[2], +m[3], m[4] === undefined ? 1 : m[4].endsWith('%') ? parseFloat(m[4]) / 100 : +m[4]];
    ctx.clearRect(0, 0, 1, 1); ctx.fillStyle = 'transparent'; ctx.fillStyle = c; ctx.fillRect(0, 0, 1, 1);
    const d = ctx.getImageData(0, 0, 1, 1).data; return [d[0], d[1], d[2], d[3] / 255];
  };
  const chroma = c => (Math.max(c[0], c[1], c[2]) - Math.min(c[0], c[1], c[2])) / 255;
  const visible = e => {
    const r = e.getBoundingClientRect(), s = getComputedStyle(e);
    if (e.checkVisibility && !e.checkVisibility()) return false; // inside a closed <details>
    return r.width > 1 && r.height > 1 && s.visibility !== 'hidden' && s.display !== 'none' && +s.opacity > 0.05;
  };
  const name = e => {
    const cls = typeof e.className === 'string' ? e.className.trim().split(/\s+/).filter(Boolean).slice(0, 2) : [];
    const text = (e.innerText || e.getAttribute('aria-label') || e.getAttribute('name') || e.getAttribute('src') || '')
      .trim().replace(/\s+/g, ' ').slice(0, 40);
    return e.tagName.toLowerCase() + (e.id ? '#' + e.id : cls.length ? '.' + cls.join('.') : '') + (text ? ' "' + text + '"' : '');
  };
  const shadows = value => (!value || value === 'none') ? [] : value.split(/,(?![^(]*\))/).map(part => {
    const color = (/(?:rgba?|hsla?|oklch|oklab|lab|lch|color)\([^)]*\)|#[0-9a-f]+/i.exec(part) || ['rgb(0,0,0)'])[0];
    const n = (part.replace(color, '').match(/-?[\d.]+px/g) || []).map(parseFloat);
    return { inset: /inset/.test(part), x: n[0] || 0, y: n[1] || 0, blur: n[2] || 0, spread: n[3] || 0, color: rgba(color) };
  }).filter(s => s.color[3] > 0.01 && (s.x || s.y || s.blur || s.spread));
  const isButton = e => {
    if (e.matches('button, input[type=submit], input[type=button], [role=button]'))
      return !e.closest('[class*=cookie i]');
    if (!e.matches('a')) return false;
    if (/(^|[\s_-])(btn|button)([\s_-]|$)/i.test(e.className || '')) return true;
    const s = getComputedStyle(e), filled = rgba(s.backgroundColor)[3] > 0.1 || s.backgroundImage !== 'none';
    return (filled || parseFloat(s.borderTopWidth) > 0) && parseFloat(s.paddingLeft) >= 10
      && e.getBoundingClientRect().height < 90 && !e.querySelector('img, h1, h2, h3, h4, p');
  };
  const textLines = e => {
    const range = document.createRange(); range.selectNodeContents(e);
    const tops = [...range.getClientRects()].filter(r => r.width > 2 && r.height > 4).map(r => r.top + r.height / 2).sort((a, b) => a - b);
    return tops.reduce((n, t, i) => n + (i && t - tops[i - 1] > 10 ? 1 : 0), tops.length ? 1 : 0);
  };
  const ownText = e => [...e.childNodes].filter(n => n.nodeType === 3).map(n => n.textContent.trim()).join('');
  const background = e => {
    for (let n = e; n; n = n.parentElement) {
      const s = getComputedStyle(n);
      if (s.backgroundImage !== 'none') return null;
      const c = rgba(s.backgroundColor);
      if (c[3] > 0.98) return c;
      if (c[3] > 0.02) return null;
    }
    return [255, 255, 255, 1];
  };
  const luminance = c => {
    const f = v => { v /= 255; return v <= 0.03928 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4; };
    return 0.2126 * f(c[0]) + 0.7152 * f(c[1]) + 0.0722 * f(c[2]);
  };
  const contrast = (a, b) => { const x = luminance(a), y = luminance(b); return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05); };
  return { rgba, chroma, visible, name, shadows, isButton, textLines, ownText, background, luminance, contrast };
})();
"""

# Checks that do not depend on screen size. Run once, at the widest size.
STATIC = r"""
(opts) => {
  const h = window.__hb, out = [];
  const add = (level, rule, e, extra) => out.push({ level, rule, where: (e ? h.name(e) : '') + (extra ? ' ' + extra : '') });
  const all = [...document.body.querySelectorAll('*')].filter(e => !e.closest('svg, script, style, noscript') && h.visible(e));
  const skipLink = e => /skip/i.test((e.className || '') + ' ' + e.textContent);

  for (const e of all) {
    const s = getComputedStyle(e), list = h.shadows(s.boxShadow), button = h.isButton(e);
    if (button && opts.buttons === 'flat' && list.length) add('FAIL', 'Button has a shadow (site style is flat)', e);
    if (list.some(x => !x.inset && x.blur > 0 && h.chroma(x.color) > 0.12 && x.color[3] > 0.03)) add('FAIL', 'Coloured shadow or glow', e);
    else if (!button && list.some(x => !x.inset && (x.blur > 6 || Math.abs(x.y) > 3 || x.color[3] > 0.15))) add('WARN', 'Shadow is larger or darker than a faint card edge', e);
    if (s.textShadow !== 'none' && h.ownText(e)) add('FAIL', 'Text shadow', e);
    if (/drop-shadow/.test(s.filter)) add('FAIL', 'drop-shadow() filter', e);
    if (e.matches('hr')) add('FAIL', 'Divider line (hr)', e);

    if (['sticky', 'fixed'].includes(s.position)) {
      const r = e.getBoundingClientRect();
      const allowed = e.closest('header, [role=banner], aside, [role=dialog], dialog') || e.querySelector('header')
        || /header|toc|on-this-page|cookie|consent|modal|popup|skip|wpadmin/i.test(e.id + ' ' + e.className) || skipLink(e);
      if (!allowed && (s.position === 'sticky' || r.width > innerWidth * 0.5)) add('WARN', 'Stays in place while scrolling, and is not the header or an "On this page" list', e);
      if (s.position === 'sticky' && /auto|scroll/.test(s.overflowY) && e.scrollHeight > e.clientHeight + 2) add('FAIL', 'Sticky sidebar has its own scrollbar', e);
    }

    const own = h.ownText(e);
    if (own && /\p{Extended_Pictographic}/u.test(own.replace(/[©®™\d#*↔-↪▶◀]/gu, '')))
      /[\p{L}\p{N}]/u.test(e.innerText) ? add('WARN', 'Emoji in text', e) : add('FAIL', 'Emoji used as an icon', e);
    if (own && e.innerText && e.innerText.trim()) {
      const bg = h.background(e), fg = h.rgba(s.color), size = parseFloat(s.fontSize);
      if (bg && fg[3] > 0.98) {
        const need = size >= 24 || (size >= 18.5 && +s.fontWeight >= 700) ? 3 : 4.5, got = h.contrast(fg, bg);
        if (got < need) add('WARN', 'Text may be hard to read on its background', e, '(contrast ' + got.toFixed(1) + ', needs ' + need + ')');
      }
    }
  }

  for (const a of document.querySelectorAll('a[href]')) {
    if (h.visible(a) && /underline/.test(getComputedStyle(a).textDecorationLine)) add('FAIL', 'Underlined link', a);
    const href = a.getAttribute('href');
    if (opts.live && href.includes('#') && !skipLink(a)) add('FAIL', '# in a link (not allowed on a live site)', a, '-> ' + href.slice(0, 50));
  }

  const labels = new Set(document.querySelectorAll('[class*=eyebrow i], [class*=kicker i], [class*=overline i], [class*=pretitle i]'));
  for (const head of document.querySelectorAll('h1, h2, h3, h4')) {
    const before = head.previousElementSibling, text = before?.innerText?.trim();
    if (!text || text.length > 50 || !h.visible(before) || before.matches('nav, time, a, button, img, picture, ul, ol, form, h1, h2, h3, h4, h5, h6, [class*=breadcrumb i], [class*=meta i], [class*=logo i]') || before.querySelector('img, time, button, form') || !/\p{L}/u.test(text)) continue;
    const s = getComputedStyle(before), small = parseFloat(s.fontSize) < parseFloat(getComputedStyle(head).fontSize) * 0.7;
    if (before.getBoundingClientRect().bottom > head.getBoundingClientRect().top + 4) continue; // beside the heading, not above it
    if (s.textTransform === 'uppercase' || (small && head.matches('h1, h2'))) labels.add(before);
    else if (small || parseFloat(s.fontSize) < 15) add('WARN', 'Small label above a card heading (looks like an eyebrow)', before);
  }
  for (const e of labels) if (h.visible(e) && e.innerText.trim()) add('FAIL', 'Eyebrow label above a heading', e);

  const typed = 'input:not([type=hidden]):not([type=checkbox]):not([type=radio]):not([type=submit]):not([type=button]):not([type=reset]):not([type=file]):not([type=image]):not([type=range]):not([type=color]):not([type=date]):not([type=time]):not([type=datetime-local]):not([type=month]):not([type=week]), textarea';
  for (const f of document.querySelectorAll(typed)) {
    if (!h.visible(f)) continue;
    if (!(f.getAttribute('placeholder') || '').trim()) add('FAIL', 'Form field has no placeholder', f);
    if (!f.labels?.length && !f.getAttribute('aria-label') && !f.getAttribute('aria-labelledby')) add('WARN', 'Form field has no label', f);
  }

  for (const img of document.images) {
    if (!img.hasAttribute('alt')) add('FAIL', 'Image has no alt attribute', img);
    if (img.complete && !img.naturalWidth && img.getAttribute('src')) add('FAIL', 'Image does not load', img);
  }

  const heads = [...document.querySelectorAll('h1, h2, h3, h4, h5, h6')].filter(h.visible);
  const ones = heads.filter(e => e.tagName === 'H1').length;
  if (ones !== 1) add('FAIL', 'Page must have exactly one H1', null, 'found ' + ones);
  heads.forEach((e, i) => { if (i && +e.tagName[1] - +heads[i - 1].tagName[1] > 1) add('WARN', 'Heading level skipped', e); });

  const bands = [...document.querySelectorAll('header, section, footer, main > *, body > *')].filter(e => h.visible(e) && e.getBoundingClientRect().width > innerWidth * 0.95);
  for (const e of new Set(bands)) {
    const s = getComputedStyle(e);
    const line = side => parseFloat(s['border' + side + 'Width']) > 0 && s['border' + side + 'Style'] !== 'none' && h.rgba(s['border' + side + 'Color'])[3] > 0.02;
    if ((line('Top') || line('Bottom')) && !(line('Left') && line('Right'))) add('FAIL', 'Line between page sections', e);
  }

  const sections = [...document.querySelectorAll('section, footer')].filter(e => h.visible(e) && !e.parentElement.closest('section, footer, article, aside') && e.getBoundingClientRect().width > innerWidth * 0.95 && e.getBoundingClientRect().height > 80);
  const tone = e => {
    const box = e.getBoundingClientRect();
    for (const n of [e, ...e.querySelectorAll(':scope > *')]) {
      const r = n.getBoundingClientRect();
      if (n !== e && (r.width < box.width * 0.95 || r.height < box.height * 0.8)) continue;
      const s = getComputedStyle(n), c = h.rgba(s.backgroundColor);
      if (s.backgroundImage !== 'none') return 'colour';
      if (c[3] > 0.02) return Math.min(c[0], c[1], c[2]) >= 254 ? 'white' : 'colour';
    }
    const page = h.background(e);
    return page && Math.min(page[0], page[1], page[2]) < 254 ? 'colour' : 'white';
  };
  sections.forEach((e, i) => { if (i && tone(e) === tone(sections[i - 1])) add('WARN', 'Two ' + tone(e) + ' sections in a row', e); });

  if (!/width\s*=\s*device-width/.test(document.querySelector('meta[name=viewport]')?.content || '')) add('FAIL', 'No viewport meta tag, so phones show the desktop page', null);
  if (opts.live && /\[[^\]\n]{2,60}\]|lorem ipsum/i.test(document.body.innerText)) add('FAIL', 'Placeholder text left on the page', null, (document.body.innerText.match(/\[[^\]\n]{2,60}\]|lorem ipsum/gi) || []).slice(0, 4).join(' '));
  if (document.body.innerText.trim().length < 20) add('FAIL', 'Page is nearly empty. It may not have loaded, or it needs a login', null);
  return out;
}
"""

# Checks repeated at every screen size.
SIZED = r"""
() => {
  const h = window.__hb, out = [], width = document.documentElement.clientWidth;
  const add = (level, rule, where) => out.push({ level, rule, where });
  const over = document.documentElement.scrollWidth - width;
  const root = getComputedStyle(document.documentElement).overflowX, page = root === 'visible' ? getComputedStyle(document.body).overflowX : root;
  const locked = /hidden|clip/.test(page); // a visitor cannot scroll sideways
  const inScroller = e => { for (let n = e.parentElement; n && n !== document.body; n = n.parentElement) if (/auto|scroll|hidden|clip/.test(getComputedStyle(n).overflowX)) return true; return false; };
  const outside = [...document.body.querySelectorAll('*')].filter(e => !e.closest('svg, script, style') && h.visible(e) && e.getBoundingClientRect().right > width + 1 && e.getBoundingClientRect().left < width && !inScroller(e));
  const widest = outside.filter(e => !outside.some(o => o !== e && e.contains(o))).slice(0, 2).map(h.name).join(' and ');
  if (over > 1 && !locked) add('FAIL', 'Page scrolls sideways', 'by ' + over + 'px' + (widest ? ': ' + widest : ''));
  else if (outside.length) add('WARN', 'Content runs past the screen edge and is cut off', widest);
  for (const e of document.querySelectorAll('a, button, [role=button], input[type=submit]'))
    if (h.visible(e) && h.isButton(e) && !/logo|brand/i.test(e.className + ' ' + e.id) && h.textLines(e) > 1) add('WARN', 'Button text wraps to more than one line', h.name(e));
  for (const e of document.querySelectorAll('[class]')) {
    if (!/(^|[\s_-])(badge|pill|chip|tag|counter)([\s_-]|$)/i.test(typeof e.className === 'string' ? e.className : '') || !h.visible(e) || !e.innerText?.trim()) continue;
    const s = getComputedStyle(e), box = e.getBoundingClientRect();
    if ((h.rgba(s.backgroundColor)[3] < 0.05 && !parseFloat(s.borderLeftWidth)) || box.height > 80) continue;
    const range = document.createRange(); range.selectNodeContents(e);
    const r = range.getBoundingClientRect(), gap = Math.min(r.left - box.left, box.right - r.right);
    if (r.width && gap < 7.5) add('FAIL', 'Badge text is closer than 8px to the edge', h.name(e) + ' (' + Math.round(gap) + 'px)');
  }
  return out;
}
"""

PICK_HOVER = r"""
() => {
  const h = window.__hb, seen = new Set(); let n = 0;
  for (const e of document.querySelectorAll('a, button, [role=button], input[type=submit], input:not([type=hidden]), textarea, [class*=card i]')) {
    if (n >= 45 || !h.visible(e)) continue;
    const key = e.tagName + '|' + e.className + '|' + (e.parentElement?.className || '');
    if (seen.has(key)) continue;
    seen.add(key); e.setAttribute('data-hb-hover', n++);
  }
  return n;
}
"""
STATE = r"""
(i) => {
  const e = document.querySelector('[data-hb-hover="' + i + '"]'); if (!e) return null;
  const h = window.__hb, s = getComputedStyle(e);
  return { name: h.name(e), link: e.matches('a'), hovered: e.matches(':hover'), underline: /underline/.test(s.textDecorationLine),
    shadow: s.boxShadow, border: ['Top', 'Right', 'Bottom', 'Left'].map(x => s['border' + x + 'Width']).join(' '),
    coloured: h.shadows(s.boxShadow).some(x => !x.inset && x.blur > 0 && h.chroma(x.color) > 0.12), button: h.isButton(e) };
}
"""


def stop(message):
    print(f"Check did not run: {message}", file=sys.stderr)
    sys.exit(2)


def open_browser(playwright):
    for options in ({"channel": "chrome"}, {"channel": "msedge"}, {}):
        try:
            return playwright.chromium.launch(**options)
        except Exception:  # try the next installed browser
            continue
    stop("no browser found. Install Chrome or Edge, or run: py -m playwright install chromium")


def load(page, url):
    response = page.goto(url, wait_until="load", timeout=60000)
    if response and response.status >= 400:
        stop(f"the page answered with error {response.status}")
    page.evaluate("""async () => {
        for (let y = 0; y < document.documentElement.scrollHeight && y < 40000; y += 500) {
            scrollTo({ top: y, behavior: 'instant' }); await new Promise(r => setTimeout(r, 60)); }
        scrollTo({ top: 0, behavior: 'instant' });
        await Promise.race([document.fonts.ready, new Promise(r => setTimeout(r, 4000))]); }""")
    page.wait_for_timeout(500)


def save_slices(page, folder, width):
    height = page.evaluate("Math.ceil(document.documentElement.scrollHeight)")
    count = min(MAX_SLICES, max(1, -(-height // SLICE_HEIGHT)))
    for i in range(count):
        top = i * SLICE_HEIGHT
        page.screenshot(path=str(folder / f"{width}-{i + 1:02d}.png"), full_page=True,
                        clip={"x": 0, "y": top, "width": width, "height": min(SLICE_HEIGHT, max(1, height - top))})
    return height > MAX_SLICES * SLICE_HEIGHT


def check_hover(page, add):
    page.add_style_tag(content="*,*::before,*::after{transition:none!important;animation:none!important}")
    for i in range(page.evaluate(PICK_HOVER)):
        page.mouse.move(0, 0)
        before = page.evaluate(STATE, i)
        try:
            page.locator(f'[data-hb-hover="{i}"]').hover(timeout=700, force=True)
        except Exception:  # hidden or off screen: nothing to test
            continue
        after = page.evaluate(STATE, i)
        if not before or not after or not after["hovered"]:
            continue
        if after["link"] and after["underline"] and not before["underline"]:
            add("FAIL", "Link is underlined on hover", after["name"])
        if after["shadow"] != before["shadow"] and after["shadow"] != "none" and not after["button"]:
            add("FAIL", "Shadow appears or grows on hover", after["name"])
        if after["button"] and after["shadow"] != before["shadow"] and (after["coloured"] or before["shadow"] == "none"):
            add("FAIL", "Button gets a shadow or glow on hover", after["name"])
        if after["border"] != before["border"]:
            add("FAIL", "Border width changes on hover", after["name"])


def main():
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description="Check a web page against the Handbuilt design rules.")
    parser.add_argument("page", help="URL or HTML file")
    parser.add_argument("--out", default="qa", help="folder for screenshots and report.json")
    parser.add_argument("--buttons", choices=["flat", "soft3d"], default="flat")
    parser.add_argument("--live", action="store_true", help="also apply the launch rules")
    parser.add_argument("--widths", default="360,390,768,1024,1440")
    args = parser.parse_args()

    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        stop("the playwright package is missing. Install it with: py -m pip install playwright")
    if args.page.startswith(("http://", "https://")):
        url = args.page
    else:
        file = pathlib.Path(args.page).resolve()
        if not file.is_file():
            stop(f"file not found: {file}")
        url = file.as_uri()
    try:
        widths = sorted({int(w) for w in args.widths.split(",")})
    except ValueError:
        stop("--widths must be numbers, such as 360,1440")

    folder = pathlib.Path(args.out).resolve()
    folder.mkdir(parents=True, exist_ok=True)
    for width in widths:
        for old in folder.glob(f"{width}-[0-9][0-9].png"):
            old.unlink()

    found = {}

    def add(level, rule, where, width=None):
        item = found.setdefault((level, rule), {})
        item.setdefault(where, set()).update([width] if width else [])

    with sync_playwright() as playwright:
        browser = open_browser(playwright)
        for width in widths:
            context = browser.new_context(viewport={"width": width, "height": 900 if width > 600 else 780},
                                          bypass_csp=True, reduced_motion="reduce")
            page = context.new_page()
            try:
                load(page, url)
                page.evaluate(HELPERS)
                for r in page.evaluate(SIZED):
                    add(r["level"], r["rule"], r["where"], width)
                if save_slices(page, folder, width):
                    add("WARN", "Page is very long, so the last part has no screenshot", "", width)
                if width == widths[-1]:
                    for r in page.evaluate(STATIC, {"buttons": args.buttons, "live": args.live}):
                        add(r["level"], r["rule"], r["where"])
                    if width > 600:
                        check_hover(page, add)
                    else:
                        add("WARN", "Hover states not checked (no desktop width given)", "")
            except SystemExit:
                raise
            except Exception as error:
                stop(f"{type(error).__name__} at {width}px: {str(error).splitlines()[0]}")
            context.close()
        browser.close()

    report = [{"level": level, "rule": rule,
               "where": [{"element": w, "widths": sorted(s)} for w, s in places.items()]}
              for (level, rule), places in sorted(found.items())]
    (folder / "report.json").write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")

    fails = sum(r["level"] == "FAIL" for r in report)
    print(f"{args.page}: {fails} rules failed, {len(report) - fails} to look at")
    for r in report:
        print(f"{r['level']}  {r['rule']} ({len(r['where'])}x)" if len(r["where"]) > 1 else f"{r['level']}  {r['rule']}")
        for place in r["where"][:SHOWN]:
            sizes = f" [{', '.join(map(str, place['widths']))}px]" if place["widths"] else ""
            if place["element"] or sizes:
                print(f"      {place['element']}{sizes}")
        if len(r["where"]) > SHOWN:
            print(f"      and {len(r['where']) - SHOWN} more in report.json")
    print(f"Screenshots and report.json: {folder}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
