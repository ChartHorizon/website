#!/usr/bin/env python3
"""Render a post's title card: motif + the market's own price action + the headline.

    python3 docs/title_card.py 2026-08-15-paid-to-wait --motif grains --chart corn.png
    python3 docs/title_card.py 2026-06-11-spacex-ipo  --motif softs --no-chart

Writes assets/posts/<slug>/title.jpg and title.webp, both 1280x720, plus title-bare.webp:
the same motif and price band without any lettering, which is what the cover shows when the
post is its lead (since 2026-12-06). The lettered card printed the headline in caps 13px above
the same headline set in type, so the cover said it twice; the lettered card stays the share
image, where it travels without the page around it. For a post already published, render only
the bare card with --bare-only (the lettered one is left untouched).

The WebP is what
the page loads; the JPEG twin exists for the same reason every card gets one — share
card crawlers are the one audience whose WebP support is not worth betting on — but
this card is JPEG rather than PNG because it is a PHOTOGRAPH: q86 JPEG holds a
photographic scene at a fraction of PNG's size (the nine cards ran 8.5MB as PNG,
1.1MB as JPEG), where PNG's lossless encoding is mostly spent on grain it doesn't
need to preserve. The chart cards under assets/posts/*/cards/ stay PNG on purpose —
they are flat line art (solid fills, hard edges, text), the case PNG is actually
built for, where JPEG would introduce ringing around every line for no size win.

WHY A PICTURE CARD AT ALL
    The chart cards are drawn on near-white and glare on the night press run — the
    front page had to dim them with brightness(.92). A card built dark from the start
    needs no correction and reads the same on paper and on navy. The chart is not lost:
    it is drawn INTO the card, which is also why two posts sharing a motif never share
    a card — the price action differs every week.

WHERE THE MOTIFS LIVE
    In the sibling PRIVATE content repo, resolved through $CH_CONTENT. Only the
    finished card is committed here, so this public repo never carries the masters and
    never depends on a sibling repo at build time.

Title and date come from the post's own front matter. They are deliberately not
arguments: a card whose headline has drifted from the page is worse than no card.
"""
from __future__ import annotations

import argparse
import datetime
import os
import pathlib
import statistics
import sys
from io import BytesIO

import yaml
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFont, ImageOps

REPO = pathlib.Path(__file__).resolve().parent.parent
CONTENT = pathlib.Path(os.environ.get("CH_CONTENT", pathlib.Path.home() / "charthorizon/content"))
SCENES = CONTENT / "assets/brand/thumb-scenes"
PLATES = CONTENT / "video/public"          # holds plates/

# --- palette: assets/css/blog.css -----------------------------------------
CREAM = (243, 246, 250)          # --ink in the dark edition
NAVY = (11, 19, 29)              # --paper in the dark edition
GOLD_LIFT = (214, 178, 100)      # --gold-ink in the dark edition, #d6b264.
                                 # NOT the paper gold #c8a24a: that measures 2.19:1 on
                                 # paper and was visibly weak on the card.
BULL = (126, 201, 150)           # --bull #6fae83, lifted — the token value vanishes
BEAR = (232, 148, 126)           # --bear #d98a76, lifted   against a near-black ground

# The video narrative pool (scene-*.jpg) is deliberately absent: it is a recurring
# character in colour, and a recurring face over every post reads as a byline, which
# /about/ makes a point of the desk not having.
MOTIFS = {
    "grains":   "thumb-scene-1.png",                 # grain elevators
    "metals":   "thumb-scene-3.png",                 # foundry
    "fx":       "thumb-scene-5.png",                 # freighter at the dock
    "softs":    "thumb-scene-7.png",                 # cotton bales
    "equities": "thumb-arch-nyse-floor-1920.jpg",
    "macro":    "thumb-arch-exchange-facade-1928.jpg",
    "rates":    "thumb-arch-trading-posts-1922.jpg",
    # A crowd of traders bidding, hands up. Catalogued as a wheat pit, but nothing
    # agricultural is visible in the frame and no institution is named on it — which
    # makes it the one motif that carries "a bid" rather than a market, and the reason
    # it is registered separately instead of under "grains" (taken by the elevators).
    "pit":      "thumb-arch-wheat-pit-1920.jpg",
    # Batch 3 (2026-09-19), generated for the gaps the pool had: Energy and
    # Livestock/Dairy carried no motif at all, and nothing said season or policy.
    # Their prompts sit in the content repo's prompts.txt as blocks 15-18 and 20,
    # which is what these filenames count from. Two spec changes there, both
    # measured rather than assumed: the bright mass stays INBOARD of the top right
    # corner, because that is where this module draws the cream wordmark (on the
    # five cards built from "fx" it sits at 128/255, 3.6:1 — the worst in the
    # corpus; these five measure 6.6 to 9.7:1). And the generator returns
    # 1376x768 whatever canvas you ask for, so the >=1920x1080 in BRIEF.md is
    # still unmet and the crop headroom is ~7%.
    "energy":   "thumb-scene-15.jpg",                # tank farm, and storage
    "refining": "thumb-scene-16.jpg",                # cracking towers, one flare
    "season":   "thumb-scene-17.jpg",                # the dust wall
    "dairy":    "thumb-scene-18.jpg",                # creamery platform, milk cans
    "vault":    "thumb-scene-20.jpg",                # the vault door
    # Batch 4 (2026-09-20), blocks 21-25. Batch 3 filled the empty dashboard
    # CATEGORIES; this one goes after the repeats that were left — currencies
    # (8 markets, the most-written category, carrying one picture used three
    # times) and indices — plus the two subjects the desk writes about and had
    # no picture for at all: a freeze, and a number being published. The
    # inboard-corner rule from batch 3 held: these measure 12.5-16.7:1 behind
    # the wordmark against batch 3's 6.6-9.7 and `fx`'s 3.6.
    "bullion":  "thumb-scene-21.jpg",                # assay balance and bars
    "steel":    "thumb-scene-22.jpg",                # tower frame, girder on the hook
    "frost":    "thumb-scene-23.jpg",                # smudge pots in an orchard
    "press":    "thumb-scene-24.jpg",                # rotary press, blank web
    "stockyard":"thumb-scene-25.jpg",                # cattle pens, steam in raking light
    # Batch 5 (2026-12-26), blocks 26-35: subjects that had been borrowing another
    # one's picture (natural gas on crude tanks, sugar on cotton bales, chips on the
    # NYSE facade), plus three that belong to no single market and so suit a Tape:
    # boardroom, switch, storm. Measurements are in the content repo's BRIEF.md.
    "sugar":    "thumb-scene-26.png",                # a cone of raw sugar, one shoveller
    "gasholder":"thumb-scene-27.png",                # gas holder against the sun
    "tubes":    "thumb-scene-28.png",                # rows of glowing radio tubes
    "boardroom":"thumb-scene-29.png",                # empty table under one lamp
    "mint":     "thumb-scene-30.png",                # blank coin discs off a chute
    "thresher": "thumb-scene-31.png",                # an arc of straw, storm sky
    "coffee":   "thumb-scene-32.png",                # raked drying terrace
    "strait":   "thumb-scene-33.png",                # a steamer (not a tanker) by moonlight
    "switch":   "thumb-scene-34.png",                # wet rails dividing at night
    "storm":    "thumb-scene-35.png",                # lighthouse in a breaking wave
    # Real photographs, 1900-1929, free of rights (operator, 2027-01-01: the long-form
    # video's plates may be used here). Cropped and toned already, so they come from the
    # video's folder; title, source and rights of each are in the content repo,
    # assets/brand/plates/plates.json.
    "skyline":  "plates/lower-manhattan-towers-1928.jpg",
    "piers":    "plates/manhattan-piers-1924.jpg",
    "curb":     "plates/curb-market-1907.jpg",            # brokers in the street
    "floor":    "plates/exchange-floor-hidden-camera-1907.jpg",
    "bank-run": "plates/failed-bank-crowd-1908.jpg",
    "crash":    "plates/crowd-outside-nyse-after-crash-1929.jpg",
    "wheat":    "plates/unloading-wheat-buffalo-1900.jpg",
    "elevators":"plates/lifting-bridge-buffalo-1900.jpg",
    "ore":      "plates/ore-docks-duluth-1910.jpg",
    "bridge":   "plates/manhattan-bridge-building-1909.jpg",
    "winter":   "plates/central-park-winter-1910.jpg",
}

SS = 2                                    # supersample, then downsample once at the end
W, H = 1280 * SS, 720 * SS
BAND = 0.72                               # the price band covers two thirds of the frame
HELV = "/System/Library/Fonts/Supplemental/Helvetica.ttc"


def instanced(path: pathlib.Path, wght: int) -> BytesIO:
    """Newsreader is a variable font; PIL needs a static instance."""
    f = TTFont(str(path))
    instantiateVariableFont(f, {"wght": wght, "opsz": 72})
    buf = BytesIO()
    f.save(buf)
    buf.seek(0)
    return buf


ROMAN = instanced(REPO / "assets/fonts/newsreader.woff2", 700)   # 700 is the axis maximum


def rfont(size: int) -> ImageFont.FreeTypeFont:
    ROMAN.seek(0)
    return ImageFont.truetype(ROMAN, size)


def cover(im: Image.Image, w: int, h: int) -> Image.Image:
    r = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
    x, y = (im.width - w) // 2, (im.height - h) // 2
    return im.crop((x, y, x + w, y + h))


def base_photo(motif: str) -> Image.Image:
    """Luminance duotone, navy to cream. Colour in the source is discarded, so a warm
    and a cold photograph of the same subject come out alike — the same treatment the
    video pipeline's Thumbnail.tsx applies, for the same reason."""
    name = MOTIFS[motif]
    path = (PLATES if name.startswith("plates/") else SCENES) / name
    if not path.exists():
        sys.exit(f"!! motif not found: {path}\n   set $CH_CONTENT if the content repo is elsewhere")
    im = cover(Image.open(path).convert("RGB"), W, H)
    im = ImageOps.colorize(ImageOps.grayscale(im), NAVY, CREAM)
    # The plates are printed brighter than the other pool, and the wordmark stands on their sky:
    # at 0.82 it measured 3.7:1, at 0.62 every one of them is over 4.5.
    return ImageEnhance.Brightness(im).enhance(0.62 if name.startswith("plates/") else 0.82)


def price_panel(chart: pathlib.Path) -> Image.Image:
    """ONLY the plot area of the chart card's price panel. Its header and axis labels
    duplicate the kicker and wordmark this card draws itself, and read as noise."""
    c = Image.open(chart)
    w, h = c.size
    return c.crop((int(w * 0.05), int(h * 0.105), int(w * 0.915), int(h * 0.54)))


def panel_ground(gray: Image.Image, w: int, h: int, inset: int = 2, n: int = 9) -> float:
    """Median of a border ring of samples, not the mean of 4 corner pixels.

    Four single pixels let one gridline, axis tick or crosshair dash near a corner
    decide which way the *entire* band renders (a stray dark corner reads as "dark
    ground", flips the whole formula, and keys the actual background in as ink). A
    ring of points along all four edges, reduced with a median instead of a mean,
    shrugs off that one contaminated sample instead of baking it into the average —
    the background is still the majority of any edge, even a busy one."""
    xs = [round(inset + i * (w - 1 - 2 * inset) / (n - 1)) for i in range(n)]
    ys = [round(inset + i * (h - 1 - 2 * inset) / (n - 1)) for i in range(n)]
    pts = ([gray.getpixel((x, inset)) for x in xs] +
           [gray.getpixel((x, h - 1 - inset)) for x in xs] +
           [gray.getpixel((inset, y)) for y in ys] +
           [gray.getpixel((w - 1 - inset, y)) for y in ys])
    return statistics.median(pts)


def kursband(img: Image.Image, chart: pathlib.Path) -> Image.Image:
    """Key the candles out of the card and colour them by direction.

    The card draws rising candles blue and falling ones red, so direction is
    recoverable from hue: compare the red and blue channels. Anything near the card's
    ground drops out, so only the trace survives.

    The ground is DETECTED, not assumed white: the dashboard has a dark theme of its
    own, so a chart card exported from it can arrive on navy instead of white. An
    earlier version of this function sampled the ground only to pick one of two
    hardcoded cutoffs (220 on white, 35 on black) — the sampled value never
    recalibrated anything, so a card whose ground sits somewhere in between (say
    grey, ~140) still ran the white-paper cutoff of 220, which is nowhere near where
    that ground actually falls, and read almost the entire panel as ink. That is
    the solid-colour wash that shipped once, just generalised to any ground the
    corpus hasn't seen yet rather than the one dark chart that first hit it.

    So the cutoff is now DERIVED from the sampled ground, not chosen from it:
    `cutoff = ground - MARGIN` on a light ground, mirrored (`ground + MARGIN`) on a
    dark one — ink is whatever sits meaningfully further from the ground than
    MARGIN, in the one direction the ground is not. MARGIN=8 is the slack the one
    real dark card in the corpus already needed (its ground measures 27, 8 short of
    the old hardcoded 35), reused for both directions rather than inventing a second
    constant. The derived cutoff is then clamped back to the old constant (`min(...,
    220)` / `max(..., 35)`) so a near-paper or near-navy ground — everything actually
    seen so far — keys identically to before: on this corpus every measured ground
    sits far enough from 128 that the clamp is what fires, at exactly 220 or 35, so
    all eight existing white-ground cards and the one dark-ground card are unchanged
    down to the byte. The clamp only yields to the derived value once the ground is
    genuinely in between, which is exactly the case that broke before.

    Two things this does NOT fix, honestly: it still only looks for ink on the one
    side of the ground the >=128/<128 branch commits to, so a light stroke on a
    light ground (or a dark stroke on a dark ground) still drops out as background —
    the same one-directional assumption the old code made, now just correctly
    calibrated rather than incorrectly calibrated. And the two branches still meet
    at a step, not a curve: a ground of 127 and 129 pick cutoffs on opposite sides of
    the mirror rather than converging. Untested in practice, because no real ground
    in the corpus has ever landed near 128 — dashboard exports are paper-white or
    navy-black, nothing between."""
    MARGIN = 8
    panel = price_panel(chart).convert("RGB")
    bh = int(H * BAND)
    panel = panel.resize((W, bh), Image.LANCZOS)
    r, _g, b = panel.split()
    gray = panel.convert("L")
    ground = panel_ground(gray, W, bh)
    if ground >= 128:
        cutoff = min(220, ground - MARGIN)
        ink = gray.point(lambda v: 0 if v > cutoff else min(255, int((cutoff - v) * 2.6)))
    else:
        cutoff = max(35, ground + MARGIN)
        ink = gray.point(lambda v: 0 if v < cutoff else min(255, int((v - cutoff) * 2.6)))
    bear_sel = ImageChops.subtract(r, b, 1, 0).point(lambda v: 255 if v > 8 else 0)
    bull_sel = bear_sel.point(lambda v: 255 - v)
    out = img
    for sel, colour in ((bull_sel, BULL), (bear_sel, BEAR)):
        m = ImageChops.multiply(ink, sel)
        full = Image.new("L", (W, H), 0)
        full.paste(m, (0, H - bh))
        out = Image.composite(Image.new("RGB", (W, H), colour), out, full)
    return out


def scrim(img: Image.Image, floor=0.72, strength=0.92, start=0.06) -> Image.Image:
    """Darken the whole frame, hardest at the foot.

    Legibility on a photograph is a GROUND problem before it is a colour problem: the
    first draft put the kicker on a bright sky, where no gold holds. Fixing the ground
    is what makes the lifted gold work — do not "fix" this by brightening the ink."""
    img = ImageEnhance.Brightness(img).enhance(floor)
    grad = Image.new("L", (1, H))
    for y in range(H):
        t = max(0.0, (y / H - start) / (1 - start))
        grad.putpixel((0, y), round(255 * (t ** 1.25) * strength))
    return Image.composite(Image.new("RGB", (W, H), (0, 0, 0)), img, grad.resize((W, H)))


def wrap(d, text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for word in words:
        t = (cur + " " + word).strip()
        if d.textlength(t, font=font) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def tracked(d, xy, text, font, fill, track):
    x, y = xy
    for ch in text:
        d.text((x, y), ch, font=font, fill=fill)
        x += d.textlength(ch, font=font) + track


def front_matter(slug: str) -> dict:
    p = REPO / "_posts" / f"{slug}.md"
    if not p.exists():
        sys.exit(f"!! no such post: {p}")
    text = p.read_text(encoding="utf-8")
    end = text.index("\n---", 3)
    return yaml.safe_load(text[3:end]) or {}


CATEGORY_NAMES = {"wire": "The Wire", "explainer": "Explainer",
                  "full-hand": "Full Hand", "small-print": "Small Print"}


def section_name(fm: dict) -> str:
    """The section name the kicker prints: the same rule as _includes/edition.html's display
    (`edition:`, else the name of the `category:`, else Weekly Tape), so a post that carries
    only `category: wire` gets a THE WIRE card, not a WEEKLY TAPE one. Ledger posts carry a
    chart card, not a title card, so the title test edition.html also runs is not needed here."""
    if fm.get("edition"):
        return str(fm["edition"])
    cats = fm.get("category") or fm.get("categories") or []
    for c in [cats] if isinstance(cats, str) else cats:
        if str(c) in CATEGORY_NAMES:
            return CATEGORY_NAMES[str(c)]
    return "Weekly Tape"


def compose(slug: str, motif: str, chart: pathlib.Path | None,
            edition: str | None = None, lettered: bool = True) -> Image.Image:
    """The finished 1280x720 card, unsaved. `edition` overrides the front matter's for the
    kicker only: it is how a card is re-lettered after a post changes section (2026-12-06,
    when 23 Tape notes became Wire reports and Explainers) without re-rendering it, by
    rendering the kicker strip twice and swapping just that strip into the published card.
    `lettered=False` is the cover's bare card: motif, price band and scrim, no kicker, no
    headline, no rule, no wordmark."""
    fm = front_matter(slug)
    title = str(fm["title"])
    # A post that pins its publication TIME (to break a same-day tie on the cover)
    # writes `2026-08-20 09:00:00 +0200`, which PyYAML's timestamp pattern does not
    # match — the zone offset has no colon — so it arrives here as a plain string.
    # Take the leading date either way rather than demanding one shape.
    date = fm["date"]
    if isinstance(date, str):
        date = datetime.date.fromisoformat(date.split()[0])
    # The kicker names the post's section (section_name: `edition:`, else its category's
    # name, else the Weekly Tape), unless the caller overrides it.
    edition = str(edition or section_name(fm)).upper()
    kicker = f"{edition}  ·  {date.strftime('%B %-d, %Y').upper()}"

    img = base_photo(motif)
    if chart is not None:
        img = kursband(img, chart)
    img = scrim(img)
    if not lettered:
        return img.resize((1280, 720), Image.LANCZOS)

    d = ImageDraw.Draw(img)
    m = 74 * SS
    maxw = W - 2 * m

    up = title.upper()
    size = 96 * SS
    f = rfont(size)
    lines = wrap(d, up, f, maxw)
    while len(lines) > 3 and size > 52 * SS:
        size -= 6 * SS
        f = rfont(size)
        lines = wrap(d, up, f, maxw)
    lh = int(size * 1.02)

    y = H - m - lh * len(lines) - 22 * SS
    tracked(d, (m, y - 52 * SS), kicker, ImageFont.truetype(HELV, 25 * SS), GOLD_LIFT, 2.2 * SS)
    for i, ln in enumerate(lines):
        d.text((m, y + i * lh), ln, font=f, fill=CREAM)
    d.line([(m, H - m - 4 * SS), (m + 150 * SS, H - m - 4 * SS)], fill=GOLD_LIFT, width=5 * SS)

    wf = ImageFont.truetype(HELV, 17 * SS)
    wb = d.textbbox((0, 0), "CHARTHORIZON", font=wf)
    d.text((W - m - (wb[2] - wb[0]), m), "CHARTHORIZON", font=wf, fill=CREAM)

    return img.resize((1280, 720), Image.LANCZOS)


def render(slug: str, motif: str, chart: pathlib.Path | None, bare_only: bool = False) -> None:
    dest = REPO / "assets/posts" / slug
    dest.mkdir(parents=True, exist_ok=True)
    written = []
    if not bare_only:
        out = compose(slug, motif, chart)
        out.save(dest / "title.jpg", "JPEG", quality=86, optimize=True, progressive=True)
        out.save(dest / "title.webp", "WEBP", quality=84, method=6)
        written += ["title.jpg", "title.webp"]
    # WebP only: the bare card is never a share image, so it needs no crawler twin.
    compose(slug, motif, chart, lettered=False).save(dest / "title-bare.webp", "WEBP",
                                                      quality=84, method=6)
    written.append("title-bare.webp")
    print(f"  {slug}  ->  {' + '.join(written)}   ({motif}"
          f"{', no chart' if chart is None else ', ' + chart.name})")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("slug", help="post slug, e.g. 2026-08-15-paid-to-wait")
    ap.add_argument("--motif", required=True, choices=sorted(MOTIFS))
    ap.add_argument("--chart", help="file under assets/posts/<slug>/cards/, e.g. corn.png")
    ap.add_argument("--no-chart", action="store_true",
                    help="omit the price band (for a post that has no chart card)")
    ap.add_argument("--bare-only", action="store_true",
                    help="write only title-bare.webp (the cover's unlettered card) and leave "
                         "a published post's title.jpg/title.webp untouched")
    ap.add_argument("--chart-path",
                    help="the price source as any path, for a post whose card was pruned from "
                         "cards/ after publishing (e.g. a title_src.png regenerated from its data)")
    a = ap.parse_args()

    given = sum(bool(x) for x in (a.chart, a.chart_path, a.no_chart))
    if given > 1:
        sys.exit("!! --chart, --chart-path and --no-chart are mutually exclusive")
    if given == 0:
        sys.exit("!! pass --chart <file>, --chart-path <path>, or --no-chart if the post has none")

    chart = None
    if a.chart:
        chart = REPO / "assets/posts" / a.slug / "cards" / a.chart
    elif a.chart_path:
        chart = pathlib.Path(a.chart_path).expanduser().resolve()
    if chart is not None and not chart.exists():
        sys.exit(f"!! chart card not found: {chart}")
    render(a.slug, a.motif, chart, bare_only=a.bare_only)


if __name__ == "__main__":
    main()
