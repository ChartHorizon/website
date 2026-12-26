#!/usr/bin/env python3
"""Render a post's chart card: the market's own candles as the picture, the headline on a plate.

    # Full Hand: price, COT and calendar spread, always from the dashboard's own data
    python3 docs/chart_card.py 2026-12-25-hanging-by-a-pip --market aud_fx --contract 6AH27.CME \
        --last 2026-12-24 --cot 2026-12-21

    # The Wire: an intraday or intraweek move, from a TradingView snapshot
    python3 docs/chart_card.py 2026-12-09-hawkish-on-paper --snapshot gold_5m_tv_raw.png \
        --box 940,70,2140,1360 --name Gold --sub "Spot, 5-minute candles, New York time" \
        --price '$3,837.8' --change "+1.4% since the 2 p.m. decision"

Writes assets/posts/<slug>/chart.jpg (the share image), chart.webp and chart-bare.webp, all
1280x720. Point the post's `image:` at chart.jpg. The bare twin has no headline plate and larger
type: the cover shows it small beside the same headline set in type, and _includes/lead-figure.html
finds it by its name. That name is why these are not called title.*: a photographic title card is
left off the cover's second lead, a chart card is not.

THE TWO SOURCES
    Full Hand is the dashboard's reading of one market, so its card is drawn from the dashboard's
    data and nothing else: the contract's daily bars, the cohort's net against the midpoint of its
    own six-month range (the hedging light) and the calendar spread (the term-structure light).
    The Wire is one short move, which daily bars cannot show, so it takes a TradingView snapshot
    (tools/shoot_tv_intraday.py in the content repo). TradingView allows that on condition that
    its attribution stays visible, so a --snapshot card always carries the logo and "Chart:
    TradingView" and there is no switch for it. The candles are read back off the snapshot and
    redrawn; the price and change are typed in by hand, from figures checked for the post,
    because a number measured off pixels is not one to print.

    The dashboard drops a contract from its cache once it expires, and keeps the spread for the
    current pair only. --save writes what a card was drawn from as JSON and --data draws from such
    a file again, so a card can be re-rendered after its contract is gone.
"""
from __future__ import annotations

import argparse
import datetime
import json
import os
import pathlib
import re
import sqlite3
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import title_card as tc  # noqa: E402

FF = pathlib.Path(os.environ.get("CH_FF_DATA", pathlib.Path.home() / "charthorizon/dashboard/app/ff_data"))
SS, W, H = tc.SS, tc.W, tc.H
M = 74 * SS                               # the title card's margin
RIGHT = W - M                             # the last candle stops here, under the price

# --bull / --bear of the dark edition, quieter than title_card's lifted pair: here they fill
# whole candles rather than one thin trace, and at full strength they shouted over the headline.
UP, DOWN = (133, 190, 153), (209, 137, 119)
SOFT = (158, 166, 176)
GRID, RULE = (52, 63, 76), (72, 84, 98)
PLATE = (9, 15, 23)
PLATE_ALPHA = 0.80                        # the panes stay faintly visible behind the headline

WINDOW = 182                              # days: the dashboard's 6M range and its hedging window

MONTHS = dict(zip("FGHJKMNQUVXZ", ("January", "February", "March", "April", "May", "June", "July",
                                   "August", "September", "October", "November", "December")))


def px(v: float) -> int:
    return round(v * SS)


def sans(size: float) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(tc.HELV, px(size))


# --- sources ---------------------------------------------------------------------------------

def contract_month(symbol: str) -> tuple[str, str]:
    """('March', '2027') for 6AH27.CME or 6AH27."""
    m = re.match(r".*([FGHJKMNQUVXZ])(\d\d)(?:\.|$)", symbol)
    if not m:
        sys.exit(f"!! cannot read a contract month from {symbol!r}")
    return MONTHS[m.group(1)], f"20{m.group(2)}"


def change_line(dates: list[str], closes: list[float]) -> str:
    """The move since the window's highest close, or since its lowest when it ends at the high.

    Counting from the first candle shown would make the figure depend on how many candles fit:
    WTI's card on 13 December 2026 read -0.7% that way, for a market 24% off its October high."""
    ref = max(range(len(closes)), key=closes.__getitem__)
    if ref == len(closes) - 1:
        ref = min(range(len(closes)), key=closes.__getitem__)
    pct = (closes[-1] / closes[ref] - 1) * 100
    day = datetime.date.fromisoformat(dates[ref])
    return f"{'+' if pct >= 0 else '−'}{abs(pct):.1f}% since {day:%b} {day.day}"


def days_before(day: str, days: int) -> str:
    return (datetime.date.fromisoformat(day) - datetime.timedelta(days)).isoformat()


def from_dashboard(market: str, contract: str, last: str, cot_last: str) -> dict:
    """The Futures tab at 6M with COT Hedging 6M switched on. The hedging window is anchored on the
    last COT report and not on the last price (cotHedgeWindow in the dashboard's core.js), so it
    reaches a few days further back than the candles do."""
    path = FF / "contract_history" / f"{contract}_5y.json"
    if not path.exists():
        sys.exit(f"!! no such contract in the dashboard's cache: {path}")
    bars = [b for b in json.loads(path.read_text())["history"]
            if days_before(last, WINDOW) <= b["date"] <= last]
    if not bars or bars[-1]["date"] != last:
        sys.exit(f"!! {contract} has no bar for {last}. An expired contract is emptied: use --data")
    db = sqlite3.connect(f"file:{FF / 'charthorizon.db'}?mode=ro", uri=True)
    name, category, currency, decimals = db.execute(
        "select display_name, category, currency, tick_decimals from market_meta where market_key=?",
        (market,)).fetchone()
    cot = db.execute("select date, cot_net, cot_label from cot where market_key=? and date between ? "
                     "and ? order by date", (market, days_before(cot_last, WINDOW), cot_last)).fetchall()
    code = contract.split(".")[0]
    spread = db.execute("select date, spread, next_contract from calendar_spread where market_key=? "
                        "and front_contract=? and date between ? and ? order by date",
                        (market, code, bars[0]["date"], last)).fetchall()
    if not cot or not spread:
        sys.exit(f"!! no {'COT' if not cot else code + ' spread'} rows for {market}: use --data")
    month, year = contract_month(code)
    cohort = {"Commercial Net": "Commercials’ net", "Producer/Merchant Net": "Producers’ net",
              "Leveraged Funds Net": "Leveraged funds’ net"}.get(cot[-1][2], cot[-1][2])
    unit = "$" if currency == "USD" and category != "Currencies" else ""
    return {
        "name": name, "sub": f"{month} {year} contract, daily",
        "price": f"{unit}{bars[-1]['close']:,.{decimals}f}",
        "change": change_line([b["date"] for b in bars], [b["close"] for b in bars]),
        "dates": [b["date"] for b in bars],
        "bars": [[b["open"], b["high"], b["low"], b["close"]] for b in bars],
        "cot": [[d, v] for d, v, _ in cot], "cot_label": f"COT hedging, {cohort[0].lower()}{cohort[1:]}, 6M window",
        "spread": [[d, v] for d, v, _ in spread],
        "spread_label": f"Spread, {month} over {contract_month(spread[-1][2])[0]}",
    }


def from_snapshot(path: pathlib.Path, box: tuple[int, int, int, int] | None, keep: int) -> list[list[float]]:
    """Read the candles back off a light TradingView snapshot, as [open, high, low, close].

    The values are pixel heights turned upside down, so they have the chart's shape and no price
    scale. A candle is one run of coloured columns; its body is where most of the run is filled
    and the rest is wick. Two things are cleaned up on the way: the dotted last-price line, which
    is coloured like a candle, and neighbours that touch, which come back as one run and are cut
    at the chart's own candle pitch."""
    im = Image.open(path).convert("RGB")
    if box is None:                       # the plot without its price and time axes
        box = (0, 0, int(im.width * 0.93), int(im.height * 0.955))
    a = np.asarray(im.crop(box)).astype(int)
    r, cool = a[..., 0], np.maximum(a[..., 1], a[..., 2])
    up, down = cool - r > 40, r - cool > 40
    ink = up | down
    pad = np.pad(ink, ((7, 7), (0, 0)))
    loose = ink & ~pad[:-14] & ~pad[14:]  # nothing seven pixels above or below
    row = int(np.argmax(loose.sum(1)))
    near = slice(max(0, row - 4), row + 5)
    ink[near] &= ~loose[near]

    edge = np.flatnonzero(np.diff(np.r_[0, ink.any(0).astype(int), 0]))
    runs = list(zip(edge[::2], edge[1::2]))
    if len(runs) < 10:
        sys.exit(f"!! only {len(runs)} candles found in {path}: check --box")
    pitch = float(np.median(np.diff([s for s, _ in runs])))
    out = []
    for start, stop in runs:
        n = max(1, round((stop - start + 1) / pitch))
        for i in range(n):
            s, e = (round(start + k * (stop - start) / n) for k in (i, i + 1))
            cell = ink[:, s:e]
            ys = np.flatnonzero(cell.any(1))
            if not len(ys):
                continue
            body = np.flatnonzero(cell.mean(1) > 0.6)
            if not len(body):
                body = ys[len(ys) // 2:len(ys) // 2 + 1]
            top, foot = -float(body[0]), -float(body[-1] + 1)
            rising = up[:, s:e].sum() >= down[:, s:e].sum()
            out.append([foot if rising else top, -float(ys[0]), -float(ys[-1] + 1),
                        top if rising else foot])
    print(f"  {len(out)} candles at a pitch of {pitch:g} px, the last {min(keep, len(out))} drawn")
    return out[-keep:]


# --- drawing ---------------------------------------------------------------------------------

def ground() -> Image.Image:
    img = Image.new("RGB", (W, H), tc.NAVY)
    glow = Image.new("L", (W // 8, H // 8), 0)
    ImageDraw.Draw(glow).ellipse((130, -80, 340, 100), fill=110)
    glow = glow.filter(ImageFilter.GaussianBlur(34)).resize((W, H), Image.BICUBIC)
    return Image.composite(Image.new("RGB", (W, H), (62, 74, 88)), img, glow)


def draw_candles(d, bars, y0: float, y1: float) -> None:
    hi, lo = max(b[1] for b in bars), min(b[2] for b in bars)
    y = lambda v: px(y0) + (hi - v) / (hi - lo) * px(y1 - y0)  # noqa: E731
    for f in (0.12, 0.5, 0.88):
        yy = px(y0 + f * (y1 - y0))
        for x in range(0, W, px(24)):
            d.line([(x, yy), (x + px(12), yy)], fill=GRID, width=SS)
    step = RIGHT / len(bars)
    half = step * 0.33
    for i, (o, h, l, c) in enumerate(bars):
        # A day with a single price (a contract still far from expiry) has no direction to colour.
        x, col = (i + 0.5) * step, SOFT if h == l else UP if c >= o else DOWN
        d.rectangle([x - SS, y(h), x + SS, y(l)], fill=col)
        top = y(max(o, c))
        d.rectangle([x - half, top, x + half, max(y(min(o, c)), top + 2 * SS)], fill=col)


def draw_cot(d, card: dict, at, y0: float, y1: float) -> None:
    """The dashboard's COT Hedging pane: every report of the six months as a bar from the midpoint
    of that window's range, green above it and red below. One width for all bars, set by the
    closest pair, because reports come twice a week since December 2026."""
    vals = [v for _, v in card["cot"]]
    mid, half = (max(vals) + min(vals)) / 2, (max(vals) - min(vals)) / 2 or 1
    ym = px((y0 + y1) / 2)
    soft = lambda c: tuple(round(a * 0.82 + n * 0.18) for a, n in zip(c, tc.NAVY))  # noqa: E731
    for x in range(0, RIGHT, px(10)):
        d.line([(x, ym), (min(x + px(6), RIGHT), ym)], fill=tuple(round(a * 0.5 + n * 0.5) for a, n in zip(UP, tc.NAVY)), width=SS)
    shown = [(at(day), v) for day, v in card["cot"] if day >= card["dates"][0]]
    gap = min((b[0] - a[0] for a, b in zip(shown, shown[1:]) if b[0] > a[0]), default=px(28))
    w = min(px(14), max(px(8), gap * 0.55)) / 2
    for x, v in shown:
        h = (v - mid) / half * px((y1 - y0) / 2)
        d.rectangle([x - w, min(ym, ym - h), x + w, max(ym, ym - h, min(ym, ym - h) + SS)], fill=soft(UP if h >= 0 else DOWN))


def draw_spread(d, card: dict, at, y0: float, y1: float) -> None:
    vals = [v for _, v in card["spread"]]
    hi, lo = max(vals), min(vals)
    y = lambda v: px(y0) + (hi - v) / ((hi - lo) or 1) * px(y1 - y0)  # noqa: E731
    if lo < 0 < hi:
        for x in range(0, RIGHT, px(16)):
            d.line([(x, y(0)), (x + px(8), y(0))], fill=RULE, width=SS)
    pts = [(at(day), y(v)) for day, v in card["spread"]]
    for a, b, v in zip(pts, pts[1:], vals[1:]):
        d.line([a, b], fill=UP if v > 0 else DOWN, width=px(3))


def right_text(d, y: float, text: str, font, fill) -> None:
    d.text((RIGHT - d.textlength(text, font=font), px(y)), text, font=font, fill=fill)


def tv_mark(img, x: float, y: float, size: float, col) -> float:
    """TradingView's logo and name, drawn as shapes so no asset is needed. Returns the right edge."""
    d = ImageDraw.Draw(img)
    u = px(size) / 18                     # the mark as their widget draws it, 36 wide and 18 high
    p = lambda *q: [(x + a * u, y + px(size * 0.10) + b * u) for a, b in q]  # noqa: E731
    d.polygon(p((0, 0), (14, 0), (14, 18), (7, 18), (7, 7), (0, 7)), fill=col)
    d.ellipse([p((16, 0))[0], p((24, 8))[0]], fill=col)
    d.polygon(p((27.5, 0), (35.5, 0), (28, 18), (20, 18)), fill=col)
    f = sans(size)
    tx = x + 36 * u + px(size * 0.55)
    d.text((tx, y), "Chart: TradingView", font=f, fill=col)
    return tx + d.textlength("Chart: TradingView", font=f)


def title_lines(d, title: str, one_line: bool) -> tuple[list[str], float]:
    """The headline and its size. Two balanced lines leave the newest third of the panes free; a
    Wire chart runs to the foot of the card, so there one line keeps the plate below its candles."""
    ref = tc.rfont(px(100))
    width = lambda s: d.textlength(s, font=ref) / SS  # noqa: E731  (at 100px)
    words = title.upper().split()
    if one_line and 100 * 640 / width(" ".join(words)) >= 56:
        return [" ".join(words)], min(82, 100 * 640 / width(" ".join(words)))
    if len(words) == 1:
        return words, min(74, 100 * 560 / width(words[0]))
    pairs = [(" ".join(words[:i]), " ".join(words[i:])) for i in range(1, len(words))]
    best = min(pairs, key=lambda p: max(map(width, p)))
    return list(best), min(74, 100 * 560 / max(map(width, best)))


def plate(img: Image.Image, title: str, kicker: str, one_line: bool, snapshot: bool) -> Image.Image:
    d = ImageDraw.Draw(img)
    lines, size = title_lines(d, title, one_line)
    face, kf, wf = tc.rfont(px(size)), sans(23), sans(17)
    foot = 720 - 40 - 17
    top = foot - 26 - size * len(lines) - 47 - 20
    # As wide as its widest row, the kicker and the foot row included.
    rows = [d.textlength(s, font=face) for s in lines]
    rows.append(d.textlength(kicker, font=kf) + 2 * SS * len(kicker))
    rows.append(px(132) + d.textlength("CHARTHORIZON", font=wf) + (px(220) if snapshot else 0))
    box = Image.new("L", (W, H), 0)
    ImageDraw.Draw(box).rectangle([0, px(top), M + max(rows) + px(44), H], fill=round(255 * PLATE_ALPHA))
    img = Image.composite(Image.new("RGB", (W, H), PLATE), img, box)

    d = ImageDraw.Draw(img)
    tc.tracked(d, (M, px(top + 28)), kicker, kf, tc.GOLD_LIFT, 2 * SS)
    for i, line in enumerate(lines):
        d.text((M, px(top + 61 + i * size)), line, font=face, fill=tc.CREAM)
    d.line([(M, px(foot + 9)), (M + px(110), px(foot + 9))], fill=tc.GOLD_LIFT, width=5 * SS)
    d.text((M + px(132), px(foot)), "CHARTHORIZON", font=wf, fill=tc.CREAM)
    if snapshot:
        tv_mark(img, M + px(160) + d.textlength("CHARTHORIZON", font=wf), px(foot), 17, (196, 203, 211))
    return img


def compose(card: dict, title: str, kicker: str, bare: bool = False) -> Image.Image:
    img = ground()
    d = ImageDraw.Draw(img)
    full = "cot" in card
    top = 150 if bare else 124
    draw_candles(d, card["bars"], top, 420 if full else 676)
    if full:
        step, dates = RIGHT / len(card["bars"]), card["dates"]

        def at(day: str) -> float:
            return (next((i for i, x in enumerate(dates) if x >= day), len(dates) - 1) + 0.5) * step

        draw_cot(d, card, at, 498, 562)
        draw_spread(d, card, at, 622, 680)
        if not bare:
            for y, label in ((470, card["cot_label"]), (594, card["spread_label"])):
                right_text(d, y, label, sans(16), SOFT)
    tone = UP if card["change"].startswith("+") else DOWN
    if bare:                              # shown a quarter this size: two words, large
        d.text((M, px(40)), card["name"], font=tc.rfont(px(68)), fill=tc.CREAM)
        right_text(d, 58, card["change"].split()[0], sans(48), tone)
        if card.get("snapshot"):
            tv_mark(img, M, px(652), 30, (196, 203, 211))
    else:
        d.text((M, px(34)), card["name"], font=tc.rfont(px(44)), fill=tc.CREAM)
        d.text((M, px(86)), card["sub"], font=sans(18), fill=SOFT)
        right_text(d, 42, card["price"], sans(34), tc.CREAM)
        right_text(d, 84, card["change"], sans(20), tone)
        img = plate(img, title, kicker, one_line=not full, snapshot=bool(card.get("snapshot")))
    return img.resize((1280, 720), Image.LANCZOS)


def render(slug: str, card: dict, out: pathlib.Path | None = None) -> None:
    fm = tc.front_matter(slug)
    date = fm["date"]
    if isinstance(date, str):             # `2026-08-20 09:00:00 +0200` arrives as a string
        date = datetime.date.fromisoformat(date.split()[0])
    kicker = f"{tc.section_name(fm).upper()}  ·  {date.strftime('%B %-d, %Y').upper()}"
    dest = out or tc.REPO / "assets/posts" / slug
    dest.mkdir(parents=True, exist_ok=True)
    img = compose(card, str(fm["title"]), kicker)
    img.save(dest / "chart.jpg", "JPEG", quality=88, optimize=True, progressive=True)
    img.save(dest / "chart.webp", "WEBP", quality=86, method=6)
    compose(card, "", "", bare=True).save(dest / "chart-bare.webp", "WEBP", quality=86, method=6)
    print(f"  {slug}  ->  chart.jpg + chart.webp + chart-bare.webp   "
          f"({card['name']}, {card['price']}, {card['change']})")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("slug")
    src = ap.add_mutually_exclusive_group(required=True)
    src.add_argument("--market", help="dashboard market key, e.g. aud_fx (Full Hand)")
    src.add_argument("--snapshot", help="a light TradingView snapshot (The Wire)")
    src.add_argument("--data", help="JSON written by --save")
    ap.add_argument("--contract", help="with --market: the contract as cached, e.g. 6AH27.CME")
    ap.add_argument("--last", help="with --market: the last session the post covers, YYYY-MM-DD")
    ap.add_argument("--cot", help="with --market: the last COT report date the post covers")
    ap.add_argument("--box", help="with --snapshot: the plot area as left,top,right,bottom")
    ap.add_argument("--candles", type=int, help="with --snapshot: how many to draw (default 100)")
    for name in ("name", "sub", "price", "change"):
        ap.add_argument(f"--{name}", help="override the card's " + name)
    ap.add_argument("--save", help="write the card's data to this JSON file")
    ap.add_argument("--out", help="write the images here instead of the post's assets folder")
    a = ap.parse_args()

    if a.market:
        if not (a.contract and a.last and a.cot):
            ap.error("--market needs --contract, --last and --cot")
        card = from_dashboard(a.market, a.contract, a.last, a.cot)
    elif a.snapshot:
        if not (a.name and a.sub and a.price and a.change):
            ap.error("--snapshot needs --name, --sub, --price and --change")
        box = tuple(int(v) for v in a.box.split(",")) if a.box else None
        card = {"snapshot": True, "bars": from_snapshot(pathlib.Path(a.snapshot), box, a.candles or 100)}
    else:
        card = json.loads(pathlib.Path(a.data).read_text(encoding="utf-8"))
    card.update({k: getattr(a, k) for k in ("name", "sub", "price", "change") if getattr(a, k)})
    if a.save:
        pathlib.Path(a.save).write_text(json.dumps(card, ensure_ascii=False, indent=1), encoding="utf-8")
    render(a.slug, card, pathlib.Path(a.out) if a.out else None)


if __name__ == "__main__":
    main()
