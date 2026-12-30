# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

The **blog** for ChartHorizon, a futures paper in four sections (Weekly Tape, The Wire,
Explainers, Hedgers' Ledger), served at **chart-horizon.com**.
A **Jekyll** site (the GitHub Pages default SSG). The custom domain is pinned by `CNAME`
(`chart-horizon.com`); DNS lives at Cloudflare.

> **The site deploys to Cloudflare Pages, and only there.** Nothing about a `git push`
> publishes anything — not to GitHub, not anywhere. **Publishing is `ops/website-build.sh
> --from-head && ops/website-deploy.sh`** (project `charthorizon`), and if you did not run
> those two commands, the change is not live no matter how green the commit looks. See
> "Publishing a post" and "Developing locally".
>
> Deployment moved off GitHub on 2026-08-15, when the ChartHorizon account was flagged: every
> repo, release and the Pages site began returning 404 to logged-out visitors while still
> looking normal to the signed-in owner, so the site went dark. **The account was reinstated on
> 2026-09-19** (verified logged-out: profile, both repos, releases, `raw.githubusercontent.com`
> and the API all answer 200). **That changes nothing here.** The operator decided on 2026-08-21
> that Cloudflare is the permanent home, and reinstatement was explicitly not a condition of
> that — so do not read the account's return as the cue to move back, do not offer the GitHub
> path as the "real" one restored at last, and do not put the DNS back.
> `git push` to GitHub still works and is still worth doing **as a backup**; it just is not a
> deployment. The old Pages workflow (`deploy-pages.yml`) was deleted on 2026-12-25: since the
> reinstatement it had been running again on every push. Do not restore it.
> Apex and `www` are **proxied** CNAMEs to `charthorizon.pages.dev` (the zone used to be
> DNS-only); the old GitHub A records (185.199.108-111.153) are gone and stay gone.

It was split out of the private ChartHorizon dashboard repo. **The hard constraint:** this
repo is **public**, so the site must **not** expose the **private** monorepo — no links to it,
to `dashboard/CLAUDE.md`, to `docs/`, or to anything else that only exists there. The dashboard
*product* is positioned as a downloadable **local-first app** (installs on your machine, runs in
your browser): the `/dashboard/` page may describe it and offer the installer/download here.
Apart from that download, outbound links stay support/social only, with two exceptions:
**`/resources/` links out to third-party educational material** since 2026-09-06 (see the
`resources.html` bullet under "Architecture") — a reading list, which exposes nothing — and,
since **2026-09-19**, **`/dashboard/` links to the public source mirror**
`github.com/ChartHorizon/charthorizon` (the `.dl-source` line at the foot of the download block).

> **That second one narrowed the rule, so read it exactly.** Until then this paragraph said "no
> links to its source", full stop. But the app is **AGPL-3.0** and is *published* as source: the
> mirror is a deliberate, cleaned export (`dashboard/tools/publish-dashboard.sh`, no CLAUDE.md,
> no `docs/`, no `tools/`), and a licence that obliges you to offer the source to whoever takes
> the binary is poorly served by a download page that hides where it is. The rule that survives
> is **never expose the private monorepo**; the public mirror was never part of it, and it only
> stayed off the page from 2026-08-15 to 2026-09-19 because the account flag made the link a 404.
> **The mirror must be re-synced and tagged before `dl_version` is bumped**, or the page offers
> the previous release's code under this release's number.

> History: this repo started as a standalone dark marketing landing page. It was converted
> into the blog and the old landing page was retired; the homepage became a plain post list,
> and on 2026-08-17 that list became the broadsheet cover described under "Architecture".

## Publishing a post (the core workflow)

1. Add `_posts/YYYY-MM-DD-slug.md` with front matter: `layout: post`, `title`, `date`,
   optional `subtitle` and `sources`, and `cards` (the image base path). **`subtitle` is the
   story in one sentence** (the dek under the headline, and the cover's excerpt); **`sources`
   is the provenance line** ("Prices through … · COT through … · Data: …"), set small under
   the article's dateline. Until 2026-09-13 the provenance line WAS the subtitle on 21 of 23
   posts, which put metadata in the one slot a skimming reader looks to for the hook; they
   were migrated then, each dek taken from the post's own `description`. Optional `edition:`
   overrides the masthead section shown in the datelines; without it `_includes/edition.html`
   derives it from the title ("Hedgers' Ledger" if the title contains *Hedgers*, otherwise
   "Weekly Tape"). **The Ledger generator always writes `edition:`**, because its headline no
   longer names the series (see the hubs bullet under "Architecture"). Callers that
   need to compare editions rather than display them — the cover's lead/strand selection, the
   hubs — call `edition.html` with `key=true`, which returns the machine key instead: the display
   name carries an HTML entity (`&rsquo;`) no caller should have to spell to match on (so does
   the "Elsewhere in the paper" block, since 2026-11-20).
   **Four sections since 2026-12-06** (operator call: the Tape had become a catch-all of 9 week
   reviews, 17 event pieces and 6 explainers). Each has a key, a hub and a cover strand:
   - **Weekly Tape** (`tape`, `/tape/`) — **every Friday or Saturday**, the week in review across
     the desk's markets **and the week ahead** (data, central-bank meetings, the COT date, and
     since 2026-12-06 the **seasonal windows that open or close that week**: `seasonal_event` per
     market in the dashboard's `ff_data/screener.json`, `onset`/`offset` with a date). No
     front matter needed: a post without a section label is a Tape note. A week review written
     mid-week is a sign it is really a Wire piece.
   - **The Wire** (`wire`, `/wire/`) — `edition: "The Wire"` + `category: wire`. **Short, one
     market**, one dashboard chart card shot with `&paper=1` in the body, a
     `docs/chart_card.py` card as its `image:` since 2026-12-26 (see below), and always the
     researched news behind the move. Longer multi-market pieces are a Tape or an Explainer.
     **The format is what a report is since 2026-12-06, not what the archive is**: the 17 reports
     relabelled that day run 1,000-2,800 words, 16 lead with a title card and some cover several
     markets. `/wire/` and `/about/` say so in as many words (critique of 2026-12-06); copy that
     promised "short reports" over that run was a label the paper's own archive contradicted.
   - **Explainer** (`explainer`, `/explainers/`) — `edition: "Explainer"` + `category: explainer`.
     How a piece of the market works (collateral, funding, FX turnover …); holds for months.
   - **Hedgers' Ledger** (`ledger`, `/ledger/`) — the generator, **one issue per CFTC release**:
     twice a week since 2026-12-19 (operator call), because the CFTC went semiweekly on
     2026-12-16 (Monday positions out Wednesday, Wednesday positions out Friday). Each issue's
     changes are against the report before it; the 2026-12-19 issue, the last weekly one, says so.
   The key comes off `category:` with `edition:` as a fallback, so a post carrying only one of
   the two still lands on the hub its dateline names; set both anyway, because only `category:`
   reaches the feed. Nothing about the section is in the URL (permalink has no `:categories`),
   which is why 23 published posts could be relabelled on 2026-12-06 without a redirect.
   **`markets:`** (since 2026-12-06, optional): a list of at most three names a trader would look
   for (`["Gold", "Silver"]`, `["Crude oil"]`, `["Stock indices", "Gold"]`), printed in ink after
   the date in every list's dateline (cover strands and second lead, hubs, `/archive/`, "Elsewhere
   in the paper") through `_includes/post-markets.html`. **Set it on every hand-written post**:
   the headlines are oblique on purpose, and before the field no list told a reader which post was
   the desk's read on gold. Keep the vocabulary steady (Treasuries, not "bonds" in one post and
   "T-Notes" in the next). The Ledger carries none (its headline names its markets), nor does a
   piece about no one market. The hubs also print each post's `subtitle` under its headline
   (`_includes/hub-row.html`, one row markup for all four hubs), which the cover deliberately does not.
   Two gitignored checks cover the scheme: `.preview/check-sections.py _site` (today's posts in
   their sections, URLs unchanged — its expectations are pinned to the 2026-12-06 run of 49
   posts, so it is a migration check, not a standing one) and `.preview/check-fixtures.py`, which
   builds a copy with an empty Ledger, an imageless Wire lead and one-field posts. **Never test a
   capture with `!= blank` here**: in this toolchain's Liquid a string is never `blank`, so the
   test is always true (`strip` it and compare with `""`, or count, as `strand.html` does).
   **Full Hand** (since 2026-11-20, first issue: coffee) is a third, occasional format: one
   report on one market that has newly turned 3/3, a section per light plus the news and
   what would switch it off. It sets `edition: "Full Hand"` **and** `category: full-hand`.
   The first is the dateline label (and `docs/title_card.py`'s kicker); the second is the
   only front matter that reaches the Atom feed, where `feed.xslt.xml` labels it. It keys
   as **`wire`** since 2026-12-06 (it is the Wire format at length: one market, its dashboard
   read, the news behind it), so it sits on `/wire/` and may take the cover's second lead; it
   has no hub of its own until there is a run to fill one.
   **Small Print** (since 2026-11-22, first issue: US diesel and crude stocks, "Flat Out and Still
   Short") is a fourth, occasional format, the operator's "über den Tellerrand" request: a report
   that starts from a **public statistic** at a multi-year extreme (EIA, Treasury, Fed …) rather
   than from the week's headlines or the desk's own signals, and comes back to the desk's markets
   only where one is involved. The angle is off-headline, the tone is not: no calls, no alarm,
   and every claim rests on a number charted from the public data, with the original publisher
   in the caption and the source named in prose, never linked. Topics come from the monorepo's
   `livermore blog scout` (Telegram list); the report is written in a session, never generated.
   Wired like Full Hand: `edition: "Small Print"` + `category: small-print`, keys as
   **`explainer`** since 2026-12-06 (it starts from a number, not a headline, and ages slowly),
   a `feed.xslt.xml` branch, a line in `edition.html`'s comment, and `/about/` lists it
   as the Explainers' statistical form, where the "computed from end-of-day futures and CFTC
   data" sentence names the sections it is true of. Its title card uses a motif and a trace of the
   statistic itself (the first issue: `energy`, distillate stocks), not a price.
   The post body is **only** the article — the `post` layout supplies
   the `<h1>`, the dek, and the trailing educational/risk disclaimer automatically.
   Optional **SEO-only** front matter (never shown on-page, just feeds `<head>` meta — see
   "SEO" below): `seo_title` (keyword-rich `<title>`/`og:title`), `description` (search meta
   description, overrides `subtitle`), `image` (social-share image, abs path under `/assets/...`),
   `image_alt`. Without `image`, the site default `og_image` (`_config.yml`) is used.
   **Writing rule for new posts** (operator call, 2026-09-13): keep em-dashes rare (a comma,
   colon, parenthesis or full stop nearly always does the job) and skip stock flourishes such
   as "… theater". An Impeccable critique counted 25 em-dashes in one Tape note and 34 in a
   Ledger; to the readers this paper is for, that cadence reads as generated copy. Published
   posts were deliberately left as they are.
2. Put images under `assets/posts/<slug>/...` and reference them with the `cards` var,
   e.g. `![alt]({{ page.cards }}/wti_crude.webp)`. **In-body charts are WebP** (~67% smaller
   than the PNGs they replaced); only the card used as the OG `image:` keeps a PNG twin,
   because share-card crawlers are the one audience whose WebP support isn't worth betting
   on. The upstream bot does this automatically — `content/livermore/blog/publish.py`
   writes both and prunes the unused PNGs.

   Weekly Tape and Explainer posts get a **title card** (a Wire report leads with its dashboard
   chart card instead): `docs/title_card.py` composites a dark
   photographic motif (`--motif`) with the week's price action drawn across it
   (`--chart`; `--no-chart` for a post without one) and the headline set into the image,
   1280×720. The motifs themselves live in the private content repo, resolved through
   `$CH_CONTENT` — only the finished card is committed here. **The kicker prints the section**
   (`edition:`), so a post that changes section needs its card re-lettered: re-render only if
   you still have the chart source (they are usually pruned after publishing); otherwise use
   `compose(slug, motif, None, edition=…)` to render the old and new kicker over the bare motif
   and swap just the pixels where they differ, as was done for 23 cards on 2026-12-06 (motif
   identified from the card's top rows, above the price band). That card becomes the post's
   `image:`, and therefore its share image. **The cover does not show it** since 2026-12-06:
   `title_card.py` also writes **`title-bare.webp`**, the same motif and price band with no
   lettering, and the cover lead uses that whenever it exists (`lead-figure.html` looks it up in
   `site.static_files`), because the lettered card printed the headline in caps 13px above the
   same headline in type. For a post published before, render only the twin with `--bare-only`
   (and `--chart-path` for a price source pruned from `cards/`, e.g. a `title_src.png`
   regenerated from the post's own data script); check the recomposed lettered card against the
   published `title.jpg` first, as was done for "Hike Anyway" (mean difference ~1/255). The
   lettered card is written as
   `title.jpg` (q86, the WebP-incompatible-crawler twin) + `title.webp` (what the page
   loads) — **JPEG, not PNG**, because a title card is a photograph and PNG's lossless
   encoding mostly buys size for grain it doesn't need to keep (the nine cards ran 8.5MB
   as PNG, 1.1MB as JPEG at q86). The **chart cards** under `assets/posts/*/cards/` stay
   **PNG**: they're flat line art (solid fills, hard edges, text), which is what PNG is
   actually for and where JPEG would add ringing around every line for no size win. The
   **Hedgers' Ledger deliberately keeps its chart card** instead of a title card, so the
   two editions read as visibly different at a glance. Since 2026-09-14 both generators shoot
   their cards with `&paper=1`, which sets the dashboard's card mode to this site's newsprint
   (paper ground, `--bull`/`--bear` candles and COT bars, ink labels, a gold-ink category and a
   muted wordmark; `PAPER_CARD_COLORS` in `dashboard/app/web/core.js`). A card in the app's
   blue/salmon under an orange wordmark read here as a screenshot pasted onto the page. Issues
   published before keep the colours they shipped with.
   **On 2026-12-29 182 published dashboard cards were redrawn** (operator call) with the panes as the
   dashboard draws them now: the calendar spread over the whole window with its rolls, each COT
   report against the midpoint of the six months up to it. Card mode had kept the old panes until
   that day. COT and open interest are those of the card's own day, and so is the price, except that
   48 Ledger cards shot before the settlement now end on the settled close. 121 cards kept the old
   panes: 118 whose front contract Yahoo has purged, plus gold of 2026-08-04, the dollar index of
   2026-08-08 and `btc_futures_6m` of 2026-12-05. An alt text describes the COT bars **as drawn**,
   report by report, never against one line.

   **Wire and Full Hand posts get a chart card** (operator call, 2026-12-26): `docs/chart_card.py`
   draws the market's own candles as the picture, name, price and change along the top, and the
   headline on a slightly translucent plate at the bottom left. **Full Hand is always drawn from
   the dashboard's data** (`--market`/`--contract`/`--last`/`--cot`), as the Futures tab shows it
   **at 6M with COT Hedging 6M and Spread on**: six months of candles, every COT report as a bar
   from the midpoint of the six months up to itself, today's spread pair over the whole window with
   the rolls marked, and since the evening of 2026-12-26 (operator call) the panes' own headings and
   margin values in the dashboard's words. It is a second drawing of those panes, so a change to
   them in `chart.js` has to be made here too. The cover twin carries the two names only. **Never
   from TradingView.** For a pair that has rolled since, name the other leg with `--next`. **The
   Wire takes a TradingView snapshot** (`--snapshot`, shot with `tools/shoot_tv_intraday.py` in the content
   repo **on the day of the move**, because the widget always ends at the latest bar); the logo
   and "Chart: TradingView" are printed on that card and have no switch, since TradingView's
   policy asks for visible attribution. It writes `chart.jpg` (the `image:`), `chart.webp` and
   `chart-bare.webp`; the cover shows the last one, which has no headline, in either lead. No
   `image_w`/`image_h`: always 1280×720. Use `--save` and keep the JSON with the release files,
   because the dashboard empties a contract once it expires and the card could not be redrawn.
   The dashboard chart card stays in the body as before.

   A Tape post **may point `image:` at one of its own chart cards instead** (2026-08-18
   "Funded in Euros" does, at `cards/jpy_cot.png`). The cover then renders that lead
   **uncropped** — see `.lead-figure-plate` under "Architecture" — and the post must carry
   `image_w`/`image_h`, because only a title card has a shape the template can assume.
   Doing it costs the edition contrast above, so it is a per-post decision, not a default.
   Note the share card is unchanged by any of this: X and Facebook crop a near-square plate
   to ~1.91:1 from the centre, which loses the card's own headline — the Ledger has always
   shared this way, so a chart-card Tape lead is consistent with it, not a new problem.
3. **Commit** the post, then publish with `ops/website-build.sh --from-head &&
   ops/website-deploy.sh`. Committing is what makes it live: `--from-head` builds the
   committed tree, not the working tree, precisely so the drafts `publish.py` stages into
   `_posts/` are not published the moment they are written. (The nightly `ops/daily-update.sh`
   runs the same two commands, so a committed post also goes out on its own that evening.)
   A `git push` is backup only — it deploys nothing, so it never substitutes for the two
   commands above. "Committed and pushed" is not "published".
   The post appears on the cover automatically: the newest Tape is the lead, the newest Wire
   report the second lead, and everything else a strand row in its section.
   `permalink` is `/:year/:month/:day/:title/`.
   **The cover shows eighteen post links, not simply the eighteen most recent**: two derived
   leads (the newest Weekly Tape, the newest Wire report) plus four of each section in the four
   strands below — capped so no section's cadence can turn an uncapped `site.posts` loop into a
   hundred-row ladder within a year. (Ten until 2026-12-06, with the Ledger as second lead.)
   Everything older is on the archive page, grouped by year and month.

> **Bump `css_version` in `_config.yml` whenever you touch `assets/css/blog.css`.** It is
> the stylesheet's cache key. It used to be `site.time`, which made every daily FX push
> re-download the CSS for every returning reader.

## Architecture

- **`_layouts/default.html`** — the page shell for every page: `<head>` (self-hosted Newsreader
  `@font-face`/preload, favicon, cookieless Cloudflare Web Analytics beacon), the centred
  **broadsheet masthead** (inline horizon SVG mark + `CHARTHORIZON` wordmark + a
  `Futures Desk` sub-line from `site.tagline`, closed by a 3px double rule, then a dateline row —
  the sub-line read "The Weekly Tape · Futures Desk" until 2026-12-06, which named one of the
  four sections as the paper; `feed.xslt.xml` carries its own copy of it —
  nav **Front Page** (home; "The Tape" until 2026-09-13, a name that belongs to one of the two
  editions; active on the cover only) / **FX Map** (`/fx/`) / **Dashboard** (`/dashboard/`) /
  **Resources** (`/resources/`) / **About** (`/about/`) + edition date + Support pill; the date
  alone since 2026-12-06, when "No. 49" went: it was the ISO week, not an issue count), and the footer (risk disclaimer +
  RSS feed/Impressum/Datenschutz links; the feed link since 2026-09-14, when the Atom feed was
  otherwise only a `<link>` in the head — and since 2026-09-19 it leads somewhere legible, see
  `feed.xslt.xml` below). A page widens to 1080px by setting `wide: true` in its front
  matter — today only `index.html` does. The layout puts `wide-page` on `<body>` and `wide` on
  `<main>`; the 760px cap lives on `body` (`assets/css/blog.css`), not on a wrapper, so a class
  on `main` alone would do nothing, and the CSS lifts the cap there and hands it back to
  `.site-head`/`.site-foot`, which stay at 760px so the masthead and footer read as the same
  narrow paper while the cover steps out from under them.
- **`_layouts/post.html`** — wraps `default`, renders a `.post-head` (the headline, the
  `subtitle` dek, a `.post-meta` dateline of edition · date, then the `sources` line), the
  section name in that dateline **links its hub** since 2026-12-06 (underlined, because the same
  gold label is plain text in every list dateline), the
  content and the per-post disclaimer. The dateline sits **under the dek, not over the
  headline**: until 2026-09-13 an article showed no date anywhere on the page, and a label
  above the heading is the eyebrow pattern the rest of the site moved away from the same day.
  **Three phone affordances since 2026-12-06** (critique: the "Hike Anyway" Tape ran 13,008px on
  a phone with its conclusion at y=11,373): a **"Skip to the read ↓"** link in the dateline,
  printed only when the body has the `id="the-read"` anchor a `## The read` heading produces;
  the **`sources` line is a `<details>`** that a script closes under 560px and leaves open
  everywhere else (and without JavaScript); and **every `.post-body` image is wrapped in a link
  to its own file** by a script at the end of the article, so a reader can open a 1200px card
  whose labels render at 4-5 CSS px on a phone. Both scripts are enhancements: without them the
  page is what it was before. Small print is capped in its own `em` (sources 36em, disclaimer
  and footer 31em, `.board figcaption` 34em), not in `--measure`, which is sized for 19px prose.
  **An older Ledger points at the newest one** (`.post-newer`, the last line of the head, since
  2026-12-26): "There is a newer Ledger, from <date>: <title>". Derived from `site.posts` at build
  time, so the generator writes nothing and all issues move on with each new one; the newest issue
  prints none. Ledger only: a Tape or an Explainer is not superseded by the next one.
  Then the **"Elsewhere in the paper"** block: 4-6 links to other editions, all
  derived, so no post needs front matter. It exists for crawling — before it, a post was
  reachable only from the home page (10 most recent) and `/archive/`, and Google left 15 of
  22 URLs at "discovered, currently not indexed". Two rules there are load-bearing and
  commented in place: picks walk **down** the run from the current post (taking the section's
  three newest instead skews inbound links 8-9 on new posts against 1-2 on old ones — the
  opposite of the point), and they render in a final pass over `site.posts` so the list still
  reads newest-first. Rows come from `_includes/post-teaser.html`, which reuses the index and
  archive dateline markup. Verify changes by rendering, not by eye — see "Developing locally".
- **`index.html`** — the cover: `default` layout with `wide: true`. A lead story (the newest
  Weekly Tape, usually shown as its **title card** — a dark photographic motif with the
  market's own price action drawn across it and the headline set into the image, cropped to
  16:9) and a
  second lead (the newest Wire report, with its picture set small beside the text — a floated
  thumbnail on phones, where stacking made it as large as the Tape's). **That picture is a chart
  card or nothing** (`plates_only` in `lead-figure.html`, since 2026-12-06): a title card at
  thumbnail size printed its kicker at 3-6px and repeated the headline beside it, and most of the
  Wire's archive leads with one. Then the four sections as
  strands of four headlines each, two to a row (The Wire | Hedgers' Ledger, Explainers | The
  Weekly Tape), each ending in its own hub link, then a rail carrying
  the FX standing from
  `_data/fx.json`, a dashboard plate, and an **"On video"** card from `_data/videos.yml`
  (newest entry only). **The FX standing is `_includes/fx-standing.html`, rendered twice**
  (`where="rail"` and `where="main"`) and shown once: below 940px, where the rail drops under all
  four strands, the main copy sits between the leads and the strands instead (it was at
  y≈2,600 on a 390px phone, now ≈1,030); `display:none` keeps the idle copy out of the
  accessibility tree. **Every list row is its own target** since 2026-12-06: the headline link's
  `::after` covers its row in the strands, "Elsewhere in the paper", `/archive/` and the hubs,
  because a one-line headline was a 24px strip in a 75px row. Keep those rows free of any other
  link or button, or the overlay will swallow it. That card is a **link, never an embed**: its still is a copy committed
  under `assets/video/<id>.webp`, because an iframe — or even a thumbnail pulled from
  `i.ytimg.com` — would put Google on the most-visited page of a site whose standing promise
  is zero third-party requests, and would make `privacy.html` wrong. `videos.yml` is
  hand-maintained; the upload pipeline records no video ids anywhere to read from.
  The still is set in **grey** and takes its colour back on hover or focus (`.video-shot img` in
  `blog.css`, since 2026-09-14): a thumbnail made for a YouTube feed was the loudest thing on the
  cover, neon type on a paper whose one accent is gold. Grey rather than a gold duotone, because
  gold is the slot the desk's own signal sits in. **Since 2026-12-06 the still is the cover's
  chart without its lettering** (the video run's `thumbchart.png`, cropped the way
  `Thumbnail.tsx` frames it; recipe in `videos.yml`): grey or not, "FUTURES CURVE SECRETS" in
  neon caps was a voice the paper never uses. The rail's FX block prints the currency scale
  in its meta line ("Currency strength −5…+5"), because "AUD +3" means nothing without it.
  The standfirst under the masthead dropped its closing "Data: ChartHorizon." the same day and
  steps down to 16.5px on phones, where it ran four lines above the lead.
  **The one exception is `cover_lead: true`** in a post's front matter (since 2026-12-08, first
  used for the book review "Buying All the Way Down", operator: "ausnahmsweise … ganz oben"): that
  post takes the first lead, picture and all, **only while it is newer than the newest Tape**. The
  next Tape takes the lead back by itself, so the flag never needs removing and cannot pin a stale
  story on top. The displaced Tape drops into the Tape strand, and the flagged post leaves its own.
  The lead is the newest *Tape*, not simply the newest
  post: the Tape is the paper's weekly fixture, and a cover whose top story changed with every
  Wire report would bury it by Tuesday — the same reason the generated Ledger lost the second
  lead on 2026-12-06 ("option A", operator call). Eighteen post links total (2 leads + 4 × 4);
  a "Back issues" link closes the page to `/archive/`. Both leads' pictures come from
  `_includes/lead-figure.html` and the strands from `_includes/strand.html`, which renders
  nothing for a section without posts; an odd last strand takes the whole row in `blog.css`.
  **The lead picture is a link to its own story** — readers click the picture before the
  headline, and a cover plate that goes nowhere is a dead target. It is a plain `<a>`, not
  the `aria-hidden`/`tabindex="-1"` decoration trick usually used for a link that repeats the
  headline beneath it, because `image_alt` describes a chart with real numbers in it and
  hiding the link would take that away from screen readers to save one tab stop.
  **The lead shows the unlettered twin `title-bare.webp`** when the post has one (see
  "Publishing a post"), and then its dateline is visible like a chart-card lead's, markets
  included. Only under a **lettered** title card (an older lead without a twin) is the dateline
  `.visually-hidden`: that card prints the edition, the date and the headline into the picture.
  `index.html` decides by testing the rendered figure for `/title.webp`, not by repeating the
  include's rules.
  **`.lead-figure-plate`**: when the lead's `image:` is a chart card (path contains
  `/cards/`) the 16:9 crop is dropped and the card renders whole. A title card is *built* to
  be cropped — headline in the lower half, motif carrying the rest — but a chart is read, and
  cropping one cuts the data (on the COT card the cut severed the bar pane mid-annotation and
  left a leader line pointing at nothing). Such a post carries `image_w`/`image_h` so the
  browser can still reserve the space; a title card needs no front matter, being always
  1280×720.
- **`tape.html`** / **`wire.html`** / **`explainers.html`** / **`ledger.html`** (`/tape/`,
  `/wire/`, `/explainers/`, `/ledger/`) — one hub per section: that section's full run, grouped by year, reusing `/archive/`'s list markup. **An edition can have
  an empty run** — the Ledger did from 2026-08-30, when the eleven old releases were retired
  (they 301 to `/ledger/` from `_redirects`, spelled out date by date because the bot reuses the
  `hedgers-ledger` slug every week), until the first issue of the reworked edition. Both places
  that would otherwise render a heading over nothing carry a state for it: the hub shows
  `.hub-empty` saying why, and the cover's `strand.html` renders no strand at all for a section
  without posts, the odd strand left over taking the full row.
  The hubs exist because Google left 15 of 22 URLs at "discovered, currently not indexed" and
  thin internal linking was the half of that problem fixable here — every post's foot
  (`_layouts/post.html`) now links its own hub, and so does the cover's matching strand.
  Since 2026-08-30 a Ledger post carries a second half, **"The hedging program"**, from the
  upstream generator (`content/livermore/blog/hedgeboard.py`). It reports the **change, not the
  state**: one `.program-board` table listing only the markets whose COT net crossed the midpoint
  of its own trailing six-month range with that week's report, then a card and a fact paragraph
  per turn. It shipped for one afternoon as nine per-category tables covering all 39 markets and
  was cut the same day — a reader cannot act on 37 unchanged rows, and the two with news in them
  were findable only by scanning a `Turned` column that is empty in every cell on a quiet week.
  The fixed column geometry stays (a week's longest market name would otherwise set the header
  width and make it jump between issues), but the widths are now 34/36/30, not 44/40/16: both
  right-hand columns carry a phrase now, and at 16% the last one wrapped its own heading. On
  phones (≤560px) the shares are 30/36/34 with tighter padding, and the program mark may wrap
  before "midpoint" there: auto layout had squeezed `Turned` to one word per line (~196px rows).
  A week with **no** turn keeps the section and says so in a line — the whole-board counts are
  there anyway, and a half that vanishes without visible cause reads as a bug.
  **The extremes table, since 2026-12-06** (generator `assemble._cot_overview`): Market · Side ·
  Percentile · **Net** (contracts, U+2212 minus, right-aligned). The fourth column was "New" and
  was empty in 11 of 12 rows; a market new to the list now carries a `.row-new` mark behind its
  name, which `publish._extremes` strips before the title and dek read the names. The table
  carries `{: #extremes}` and every market section ends in a "↑ Back to the table" line
  (`.to-table`); the turns table is `#program-board`, with "↑ Back to the turns" under each turn.
  Card alts lead with the reading (cohort, percentile, net, date, record) instead of twelve
  copies of "<market>: commercials net positioning", and the first one is the post's
  `image_alt`. Below 360px table cells tighten to 5px/12.5px: at 320px the Net column made the
  table 301px wide in a 276px column. The 2026-12-05 issue was brought to this form by hand;
  older issues keep the table they shipped with.
  The turn cards are **not** the extremes cards: they are shot at `range=6m` with the hedging
  overlay ON, because that overlay is range-relative and only at 6M is its midpoint the one the
  verdict comes from. Hence `prog_<key>.webp` alongside `<key>.webp` — a market can be an extreme
  and a turn in the same issue, and the two pictures are not the same picture.
- **`about.html`** (`/about/`) — the anonymous "About the Desk" page (`default` layout, normal
  indexed page): the three-signal method, the sections (Tape, Wire with Full Hand, Explainers with Small Print, Ledger), each linked to its hub, the not-advice stance, and the
  deliberate no-byline statement. Links only X (`@ChartHorizon`) — support/social only, per the
  public-repo constraint. Gets an `AboutPage` JSON-LD branch in `default.html`.
- **`dashboard.html`** (`/dashboard/`, the **Dashboard** tab) — `default` layout, normal indexed
  page for the **local-first dashboard**: it installs on your machine and runs **in the browser**.
  Setting `dl_version` in the front matter is the single switch that flips the whole page from
  coming-soon copy to launched copy and derives the three platform download URLs from `dl_repo`
  (see the comment block at the top of the file). **Live at v1.3.3 on all three platforms** — macOS and Windows
  since 2026-09-13, **Linux since 2026-09-19**. Linux is built on a rented GitHub runner
  (`workflow_dispatch` only, artifact not Release asset, no credentials — see
  `dashboard/packaging/README.md` in the monorepo), because PyInstaller cannot cross-compile
  and there is no Linux machine; the upload and the hosting did not move, and a tag trigger
  or a release step there would be the deleted release CI growing back.
  The page `description` names the platforms too, and said "macOS, Windows and Linux" until
  2026-09-07 while `dl_linux` was `"soon"` — a promised download that does not exist, in the
  search snippet of the one page whose job is the download. **Keep the description in step
  with the `dl_*` switches**; nothing checks this for you. When Linux joined it on
  2026-09-19 the three-platform line ran 162 characters against the ~158 a SERP prints, so
  "charting" went rather than a platform: it sat two words from "charts" and `seo_title`
  carries the term. **The `.dl-arch` line stays three terse architectures** — the AppImage's
  real constraint is a glibc 2.35 floor (the runner is pinned to `ubuntu-22.04` for exactly
  that reason), and that belongs in the build docs, not on a download button.
  **The installers are hosted on Cloudflare R2, not in this repo and not on GitHub**, at
  `https://dl.chart-horizon.com/v<version>/`. They were on GitHub Releases until 2026-08-21,
  which the account flag turned into three 404s for every logged-out visitor — the page sat at
  coming-soon from 2026-08-15 for exactly that reason. Committing them here was never an option
  either: Cloudflare Pages refuses any file over 25 MiB and these are 34–71 MiB. **The 2026-09-19
  reinstatement does not move them back**, and the four leftover v1.1.x releases were deleted that
  day so the mirror's Releases tab cannot offer a July build as "Latest" beside this page's R2
  download. Binaries are R2's job; the repo's job is the source.
  Publish a new release with **`ops/website-installers.sh <version>`** in the monorepo (it pulls
  the assets, uploads them under an immutable versioned key, and verifies all three over HTTPS),
  **then** bump `dl_version`. That order is load-bearing — reversed, the page ships buttons
  pointing at objects that do not exist yet. Since 2026-09-19 a third step joins it, **first**:
  re-sync and tag the public mirror (`dashboard/tools/publish-dashboard.sh --tag v<version>`),
  because the foot of this page now offers that mirror as the source these builds were frozen from.
  **The buttons do not link the files directly since 2026-12-30**: `dl_repo` is
  `https://chart-horizon.com/get`, where a worker (`ops/worker-downloads` in the monorepo) counts
  the click and answers 302 to the same path on `dl.chart-horizon.com`. Internal only, nothing of
  it shows on the page. It stores day, version, platform, bot yes/no and a count, no IP, so
  `privacy.html` is unaffected. The address is absolute on purpose (the build check reads a
  root-relative href as a file in `_site`), `/get/*` in `_redirects` is the uncounted fallback
  should the worker be off, and `robots.txt` keeps crawlers out of `/get/`. The GitHub-era numbers
  survive as a frozen baseline CSV in the monorepo.
  **The `.dl-source` line** under the first-run disclosure is the AGPL source offer: one link,
  to the public mirror, styled as the block's closing furniture rather than a second CTA. See the
  constraint note at the top of this file for why it is allowed to exist at all.
  One download affordance, reachable from two places: the full `.dl` platform block at
  `#download`, and a `.dl-top` release line set as dateline furniture directly under the masthead
  rule that **jumps to it** (above the fold — the page is ~5,300px and the foot is a fine place to
  *end* but a poor place to be the only one). That line used to start the file itself and no
  longer does: the buttons carry the architecture each build is and the first-run notes for an
  unsigned one, and a reader who downloaded from up top arrived at neither. It is **one** link,
  not one per platform — three links with three names and one destination read as three different
  places to anyone tabbing or listening through them — with the platform names moved into the
  label beside it, derived from the same three URLs as the buttons.
  Each live button carries a `.dl-arch` line under its version (**macOS = Apple Silicon**, the dmg
  being arm64-only; **Windows = 64-bit (x64)**; Linux would be x86_64). The labels are hardcoded,
  not derived — a universal2 dmg or an arm64 exe would turn one into a lie — and coming-soon
  buttons deliberately carry none, so `.dl-btn` needs `justify-content:center` to keep the shorter
  card balanced. Note the Windows *setup* stub reports 32-bit (`file` says PE32/i386) as every
  Inno stub does; the payload is the x64 freeze, verified upstream by PE machine field `8664` on
  `dist\ChartHorizon\ChartHorizon.exe`, never on the `…-Windows-Setup.exe`.
  Under it sits a `.dl-size` line from `dl_size_macos` / `dl_size_windows` / `dl_size_linux`
  (decimal MB, as Finder shows them). **They belong to `dl_version` and are bumped with it**: a
  size left over from the last release is a quiet lie on the one line a reader checks before
  clicking. `ops/website-installers.sh` prints both lines once an upload verifies, plus a
  **`dl_sha256:` block** (since 2026-12-06) for the **"Checking the download"** card, a second
  `.dl-firstrun` under the first: per platform the command to type and the SHA-256 it must print.
  The script hashes the **HTTPS download**, i.e. what a reader gets, and refuses to print anything
  if that differs from the file it uploaded (or the `--from-dir` file under `--verify-only`). The
  block carries **`version:`, and the card renders only while it equals `dl_version`**: a bump
  that forgets the sums hides the card instead of telling careful readers their good download is
  bad. Since
  2026-09-14 the `.dl-note` under the buttons says the builds are **not code-signed yet**; it
  used to repeat "local-first / no account" while the unsigned fact surfaced only inside the
  collapsed first-run notes, and the page said "local-first / no account" nine times in all.
  The `.dl-firstrun` disclosure is a card at `.dl-grid`'s own 440px so it lines up under the
  buttons as their fourth element rather than reading as a footnote; it stays collapsed by
  default. Editorial broadsheet treatment (centred `.notice-head` + a `.dash-reads`
  chip strip of the three lights plus the FX rate bias), reusing `.fx-chips`. The strip listed
  five chips, "Positioning" among them, until 2026-09-14, two lines under prose that says three;
  positioning is the COT data the hedging program is read from, not a light of its own, and
  `_data/resources.yml` keeps it only as a topic tag. The tracked-caps kicker over its h1
  was removed on 2026-09-13, as on /resources/ and the 404. Contact is X-only (`@ChartHorizon`) —
  no email/waitlist, so **zero third-party requests** stays intact (no `privacy.html` change).
  Screenshots are the product imagery; still **no link to the dashboard source/repo**. Gets a
  `WebPage` JSON-LD branch in `default.html`.
  **Every plate exists twice** — `board-<name>.webp` and `board-<name>-dark.webp` — because the
  app has a dark theme of its own and a dimmed light screenshot is not it. `_includes/board.html`
  emits both `<img>`s and `blog.css` shows one per edition; `loading="lazy"` on a `display:none`
  image never fires, so a reader still downloads exactly one set. Regenerate them with
  **`ops/website-plates.sh`** in the monorepo (the dashboard must be serving on :8000) — it
  shoots both editions from one session at one viewport and refuses to finish if the pair comes
  out at different pixel sizes, because the page swaps between them on a click and any drift in
  data or framing reads as a jump. Never hand-replace one edition on its own.
  **The page's share card is a screenshot too** (since 2026-12-19): `image:` points at
  `assets/dashboard/og-dashboard.png`, which the same script shoots: the Charts tab, dark
  edition only, at 1440×756 CSS (exactly 1200×630's shape, so nothing is cropped), PNG for
  the crawlers. Before it, a link to `/dashboard/` on X showed the site-wide logo card. The
  Charts tab because it fills the window's height; the Futures tab's chart keeps its aspect,
  and a 1.91:1 frame cut its COT pane off.
- **`version.json`** (`/version.json`, since 2026-11-08) — what the dashboard app's update check
  reads (`dashboard/app/update_check.py`). **Never edit it**: it is rendered from the `dl_*`
  switches in `dashboard.html`, so it changes in the very publish that bumps `dl_version`, after
  the R2 upload, and a platform held at `"soon"` comes out `null` (a macOS-only release does not
  tell Windows users about a download the page still shows as Coming soon). Its shape —
  `{"version", "platforms": {"macos", "windows", "linux"}}` — is a contract with every installed
  app that has the check; extend it, never rename a key. The app asks only when its user says so
  (off by default) and sends nothing about them; `privacy.html` §7 says so in both languages,
  keep the two in step.
- **`resources.html`** (`/resources/`, the **Resources** tab) — "The Reading Room", which has
  also been its h1 since 2026-09-13 (it was a kicker over a generic "Resources" before): outside
  material that explains the mechanics behind the desk's signals, added 2026-09-06. `default`
  layout, normal indexed page, `CollectionPage` JSON-LD branch in `default.html` — which
  since 2026-09-07 carries a `mainEntity` `ItemList` of the entries, flattened across sections
  first so `position` runs continuously (a nested loop restarts it at every heading), plus a
  `dateModified` from the page's `last_modified_at`. That front-matter date is also the only
  thing that puts a `<lastmod>` on a standing page in `/sitemap.xml`: `jekyll-sitemap` derives
  one from a post's date but takes it from `last_modified_at` for a page, and this page says in
  print that it grows. **Bump it whenever `resources.yml` changes.**
  **All content comes from `_data/resources.yml`** — sections in file order, items in file
  order — so adding a resource is a YAML entry and no template change; that file's header
  comment documents every field. Two are optional and the template is written for their
  absence (and a title is a **citation**, printed as published however much it oversells:
  where it says something the desk would not, the `take` says so in its first clause, as on
  the ICT "Secrets & Smart Money" video and Williams' "$1,000,000" book since 2026-12-06):
  `signal` (which of the desk's own lights the piece speaks to — Positioning,
  Hedging program, Term structure, Rate bias — rendered in the gold slot of the same
  `.post-dateline` furniture the index and `/archive/` use, so an off-site link still reads
  as an entry in this paper) and `topics` (**omit it when the only topic would restate the
  title**; a bullet repeating the headline above it reads as a bug — `Importance of
  Multi-Asset Analysis` is the live example, and `take` carries that entry on its own).
  **`take` is optional to the template and mandatory in practice** (added 2026-09-07): the
  desk's own sentence or two on a piece, set in full `--ink` while every borrowed line around
  it — title, byline, source, topics — stays muted, which is the same distinction said
  visually. Without it the page is other people's titles wrapped around paid links, which is
  Google's own definition of a thin affiliate page and a named category in its spam policy,
  not a matter of taste; it also took `<main>` from 455 words to 848. Write one for every entry.
  A contextual inbound link lives in `about.html` under "The three lights" — the nav counts
  for crawling but is discounted, and this page had no other way in.
  **One link per item, the headline**, carrying a decorative `aria-hidden` `↗` — the same
  rule as `/dashboard/`'s download line: a second "watch it here" under the same headline is
  two names for one destination. That the links go to YouTube is said in *words*, in the
  section note, because an arrow is a hint and not a sentence.
  **Nothing here is embedded**, so the page still makes zero third-party requests (verified:
  origin + the two Cloudflare beacon hosts, nothing else) and `privacy.html` needs no change.
  Keep it that way — an embedded player would make §3/§6 wrong, the same trap `videos.yml`
  documents for the cover's "On video" card.
  **Paid links, since 2026-09-06.** The paid section ("The desk's shelf", three Amazon books)
  sits **first in the file and renders as a plate** — a commercial decision by the operator,
  not an editorial ranking, which is why the page says so in as many words (see the standing
  paragraphs below). `affiliate: true` and `featured: true` are **separate flags on purpose**:
  a section can be paid without being promoted, and the legal disclosure must never depend on
  the decoration. `affiliate: true` on a *section* marks every item in it —
  section-level so it cannot be forgotten on one entry. Two things follow and neither is
  styling: an "Affiliate link" chip prints **at the link**, because § 5a Abs. 4 UWG wants the
  commercial purpose recognisable there and not only in a note further up; and the link gains
  `rel="sponsored nofollow"`, which is Google's requirement for a paid link (without it the
  site is running undisclosed paid links and risks a manual action). Such a section's `note`
  must carry the Amazon Associates sentence **verbatim** — "As an Amazon Associate I earn from
  qualifying purchases." — which the Operating Agreement prescribes; do not paraphrase it. The
  chip is deliberately **not** gold: gold is the slot the desk's own signal sits in, and a
  disclosure wearing the accent colour reads as a recommendation. Its tone is `--muted`, not
  `--muted-2`, which measured exactly 4.50 on the chip ground — a legal notice does not sit on
  the AA floor.
  **Store redirection is Amazon's job, not this site's.** The links point at amazon.com and
  Amazon's own OneLink forwards visitors to their local marketplace, configured account-side
  (confirmed by the operator 2026-09-06). **Never embed the OneLink JavaScript widget** as the
  alternative — it is a third-party script on every page carrying it, and it would break the
  zero-third-party-request promise and make `privacy.html` §3 wrong for a redirect Amazon
  already performs for free.
  **Check the Associates tag before adding an Amazon link**: resolve the short link and read
  the tag out of the destination — **anchored**, because an Amazon search URL also carries
  `dib_tag=se` and an unanchored `grep -io 'tag=[^&]*'` reports *that* first and looks exactly
  like a wrong tag:
  `curl -sSI https://amzn.to/<id> | grep -io '[?&]tag=[^&]*'`. It has to be `charthorizon-20`.
  One of the three links supplied on 2026-09-06 carried `elevati09-20` — copied from someone
  else's page, so it would have paid a stranger; it was held back until a fresh link was cut.
  All three were re-verified on 2026-09-07 and are correct.
  **`link.amazon/<id>` short links** (the Intermarket and Williams entries since 2026-11-29) answer a HEAD with
  **404**, which looks like a dead link and is not: GET them and follow the chain
  (`link.amazon` → `amzlinks.in` → the local store) with a browser user agent, then apply the
  same anchored grep to the last hop. From here that hop lands on amazon.de, which is the
  geo-redirect doing its job, not a hardcoded marketplace.
  **Book reviews carry the shelf's paid link into an article** (since 2026-12-08, first:
  "Buying All the Way Down", Williams' COT book, an Explainer). Operator's aim: promote the
  shelf's affiliate links with something a reader would want anyway. Two includes do the legal
  part and must both be used: `_includes/affiliate-notice.html` at the top of the body (the
  article itself is written with a commission attached, so it says so before the first
  paragraph; an `<aside>`, because the drop cap is `.post-body>p:first-of-type`), and
  `_includes/book-plate.html book="<exact title>"` wherever the buy box goes. The plate pulls
  title, URL, byline and source from the **affiliate section of `resources.yml`**, so a review
  never holds its own copy of a link and a checked tag stays checked; a title it cannot match
  renders nothing, so look at the page. The shelf entry links back with `review:` (a
  permalink, printed as "Read the desk's review →"; a different destination from the headline,
  so the one-link rule is not broken). A review must say what has aged and where the book is
  weak: a puff piece around a paid link is the thin-affiliate pattern this page's `take`
  exists to avoid. Copyright: describe ideas in the desk's own words, quote a few words at
  most, never reproduce the book's figures or its cover; the pictures are the desk's own cards.
  The two standing paragraphs at the top are load-bearing and were rewritten twice the same
  day: the first says none of it is the desk's work; the second says which links are paid and
  states outright that **the shelf leads the page because it pays**. The original single
  paragraph said flatly that nothing here was an endorsement, which a commission makes untrue;
  the first rewrite then claimed "nothing is on this page because it pays", which the promotion
  to first position made untrue in turn. Both are the same failure — copy that outlived the
  arrangement it described. If the commercial arrangement changes again, this paragraph is the
  first thing to check. On phones (≤560px) both step down to 16px so the first entry is not
  1,150px down the screen; that is a size change only, never a reason to shorten them.
  Adding this fifth nav tab is also what forced `white-space:nowrap` on `.dateline .site-nav a`
  plus `flex-wrap` on the nav under 560px: a flex row shrinks its items before it wraps, so
  without the pair the narrow masthead broke the labels themselves ("THE / TAPE") instead of
  moving a whole tab to a second line. Wrapping then stranded **About** alone under the other
  four (the row needs ~425px since the first tab became "Front Page"), so **under 440px the nav
  is a 3 + 2 grid** — six tracks, each
  tab spanning two, the second row starting on track two. Under 560px every dateline control
  also drops to 7px of vertical padding over 14px row gaps: targets stay ≥24px (WCAG 2.5.8)
  and meet the row below instead of overlapping it. The masthead's top padding drops from 38px
  to 24px there to pay for it, so no page's content starts lower on a phone than before.
- **Every hub carries a `.hub-intro`** under the dek — how the section is read,
  in body ink rather than the dek's muted italic, because two muted italic blocks in a row read
  as one long subtitle nobody finishes. It exists because both hubs were nearly contentless
  (the Ledger was 80 words, most of them post titles) and because it is the natural place for
  each hub's one prose link to `/about/`.
- **`archive.html`** (`/archive/`) — every post grouped by year and then by month (an italic
  serif month head with its issue count; since 2026-12-06, when one year was a single column of
  51 rows), with a month line under the dek that jumps to each (`#m-YYYY-MM`) and the same
  edition dateline as the index. Indexed, in the sitemap. **`404.html`** — broadsheet not-found page (`noindex`,
  `sitemap: false`); without it GitHub Pages serves its own GitHub-branded 404, on a site whose
  standing constraint is that it never points at its own repository.
- **`feed.xslt.xml`** — the human view of `/feed.xml`, added 2026-09-19. `jekyll-feed` looks for
  exactly that filename at the site root and, finding one, stamps an `<?xml-stylesheet?>` into the
  feed it generates: a browser then renders the masthead, the address to paste into a reader and
  the ten issues with their deks, while a feed reader parses the same bytes as before. It exists
  because the footer's RSS link landed a reader on raw Atom XML — browsers dropped their feed
  viewers years ago, so the one link on the page that looked broken was the one that worked.
  Delete the file and the feed falls back to that raw XML, which is the correct fallback, not a
  failure. Three things the page may not do: **no script** (Firefox has never run one in an XSLT
  result, so the dark edition here reads `prefers-color-scheme` rather than `ch_theme_mode` — the
  one page where the site's edition switch and the page disagree, and why it carries no theme
  toggle), **no third-party request** (no beacon, so `privacy.html` needs no change), and **no
  outbound link** (NetNewsWire, Feedly and the rest are named in the copy, never linked). It
  links `blog.css` without the `?v=` key — Liquid never touches this file, so a hardcoded one
  would rot — and copies that file's dark tokens into an inline `@media` block, which nothing
  checks for drift. **The edition label comes off the `/hedgers-ledger/` slug, not the title**:
  the Ledger's headline stopped naming the series and a feed carries no `edition:` front matter,
  so the title test alone labelled every Ledger a Tape note. Every other label comes off
  `<category term>` (`full-hand`, `small-print`, `wire`, `explainer`), the one piece of front
  matter jekyll-feed carries. XSLT is 1.0 (hence the substring
  date arithmetic), and Chrome has announced its intent to remove it — when that lands, the page
  degrades to the XML it replaced and the feed is untouched.
- **`fx.html`** (`/fx/`, the **FX Map** tab) — `default` layout; renders ChartHorizon's daily
  FX currency-strength scoreboard (bias columns + neutral + pairs grid + interest-rate table)
  natively in the paper theme from **`_data/fx.json`**, interleaved with two **TradingView**
  widgets (ticker tape, economic calendar). See "The FX Map page" below.
- **The dark edition is warm carbon, not navy** (operator call, 2026-12-06, after the critique
  of that day; it reverses the September decision to keep the app's navy): `--paper #12110e`, `--card #1b1915`,
  warm-grey hairlines and a light tramline (`--rule-strong #aaa293`), every text tone
  re-measured against all three grounds (figures in the comment above `[data-theme="dark"]`).
  Navy under a gold accent was the "navy-and-gold fintech" look PRODUCT.md rejects first; the
  app's navy now appears only inside the dark dashboard plates, where it is the app. The same
  tokens are copied into `feed.xslt.xml` and into `fx.html`'s TradingView `PALETTE.dark`, and
  nothing checks either copy for drift.
- **`assets/css/blog.css`** is the single source of truth for the look — a cool-newsprint
  financial-broadsheet theme: tokens in `:root` (`--paper #f5f4f1`, `--ink #17150f`, gold
  `--gold #c8a24a`, `--rule-strong` for the masthead double rule, `--card`, `--bull`/`--bear`,
  hairlines, muted, quote bg, and `--measure` for the prose column). Three rules worth knowing
  before editing it: **both** muted tones clear 4.5:1 on every surface they sit on (gold is
  2.19:1 on paper — never body text, never a focus ring there); `:focus-visible` is one ink
  ring defined once, not per-component; and prose is capped at `--measure` (~72 chars/line)
  while figures, boards and tables break out to the full 760px sheet. A fourth, since
  2026-09-13: **tracked capitals belong to the masthead, the nav, section rules and section
  labels, and table headers only.** Datelines, link feet ("All Tape notes →"), meta lines and
  button sublabels are sentence case, because the caps had become the cover's single voice
  (15 of the first screen's 36 text runs). Both layouts and the index pull from it, so the index and every
  page match. Type is **Newsreader**, self-hosted under `assets/fonts/` and declared via
  `@font-face` at the top of `blog.css` (preloaded in `default.html`), so the site still makes
  **zero third-party requests** on content pages — Georgia is the fallback.
- **`impressum.html` / `privacy.html`** are Jekyll pages on the shared `default` layout
  (front matter `noindex: true`; `.legal` styles live in `blog.css`, so they
  match the light theme). The layout reads per-page `lang` and `noindex`.
  **Both are bilingual since 2026-09-19**: English first, then the German original, which each
  page names as **the authoritative one** — so the statutory text is the one that governs and
  the site stops reading as two German pages bolted onto an English paper. Neither § 5 DDG nor
  Art. 12 GDPR prescribes a language; the test in both is whether the addressed audience
  understands it, which for an all-English paper would have made English-only defensible and,
  for a controller sitting in Bavaria, German-only equally so. Carrying both is the answer that
  needs no argument, and it costs one page each. Three things follow. The page `lang` is now
  **`en`**, and the German half is a `<div lang="de" id="deutsch">` — a language block, not a
  page-level claim, so a screen reader switches voice at the boundary. Each half opens with an
  `h2.legal-edition` (a tracked-caps label over a double rule) and its sections are **`h3`**,
  which is why `blog.css` now gives `.legal h3` what `.legal h2` used to look like, gold tick
  included: the level moved, the type did not. Do not flatten it back — the h2 boundary is what
  keeps a heading-by-heading reader from sliding out of English section 8 into German section 1.
  Both halves must be edited **together**; a change to one alone is the same
  failure the `/resources/` paragraphs document, copy outliving what it describes.
  **The footer labels are English** — `Legal Notice`, `Privacy Policy` — an operator call on
  2026-09-19, and they live in **two** files: `_layouts/default.html` and the footer
  `feed.xslt.xml` reproduces, which nothing checks for drift. They shipped German for an hour
  first, on the argument that § 5 DDG wants the statutory page recognisable and "Impressum" is
  the word a German reader looks for. What makes English safe is that the word did not
  disappear: each page's `h1` reads "Legal Notice · Impressum" and "Privacy Policy ·
  Datenschutzerklärung", so the term a German reader or the BayLDA searches for is on the page
  itself, one click from a footer that no longer speaks a language the rest of the paper does
  not. **So keep both halves of those two h1s** while the footer is English — dropping the
  German half would leave the statutory page with no German name anywhere. The tab titles follow
  the footer, which is why `title:` is `Legal Notice` / `Privacy Policy`: a tab that renames the
  page the reader just clicked reads as the wrong page.
  The `Stand`/last-updated date is **24 August 2026 in both halves** and stays there — a
  translation is not a revision, and bumping it would claim the substance changed.
  **Both carry real
  legal and contact data as of 2026-08-24** — operator name and postal address, the
  `kontakt@chart-horizon.com` address (Cloudflare Email Routing, not a mailbox of its own),
  USt-IdNr., and BayLDA as the competent authority. They were an unfilled placeholder template
  until then; the amber `.ph` field styling is gone with it, so a returning `[...]` would now
  render as plain body text rather than announcing itself.
  Note this is the one place the site names its operator: `about.html` still says the desk
  publishes under the masthead and not a byline, which stays true, but the Impressum is a legal
  obligation and the anonymity is therefore editorial, not actual.
  **Privacy §3 and §6 track what the site actually loads** — see the coupling note below.
  **Cloudflare's Email Address Obfuscation must stay OFF for this zone** (Security → Settings,
  formerly Scrape Shield). It rewrites `mailto:kontakt@chart-horizon.com` to a
  `/cdn-cgi/l/email-protection#…` link reading `[email protected]`, restored by an injected
  script — so with JavaScript off the Impressum shows no address at all, and § 5 DDG wants the
  contact leicht erkennbar und unmittelbar erreichbar, not conditional on a script running. It
  was on by default and was turned off on 2026-08-24; verify with a JS-disabled render, not by
  reading the source you deployed. The trade is that the address gets harvested — that is the
  correct trade for a statutory contact.
- **TradingView is click-to-load, and nothing fetches it before the reader asks.** The embeds
  set third-party cookies, so `/fx/` renders a first-party `.tv-consent` card in place of the
  calendar, and the pair overlay asks too. **The ticker has no ask of its own and is not
  rendered while unconsented, at any width**: on a phone its bar was 162px of permission copy
  above the board, and on a desktop (until 2026-09-14) its "Live prices are off." was the first
  line under the masthead, above the h1. The calendar card asks once for all three embeds with
  the full explanation. A
  bootstrap script at the **top of `fx.html`**, not in `<head>`, stamps `tv-ask`/`tv-ok` on
  `<html>` before the widget markup is parsed — same pre-paint reason as the theme script, since
  the ask and the frames are mutually exclusive. Consent lives in `localStorage` under
  `ch_tv_consent` and is withdrawable from the `.tv-revoke` line under the calendar; withdrawing
  **unmounts the live frames**, because leaving them up would keep TradingView served by a reader
  who just said no. `mountAllTv()` and `probe()` both return early while unconsented — without
  that second guard the blocked-embed copy would blame a filter for the reader's own choice.
  This is what keeps §6 of `privacy.html` (consent under § 25 Abs. 1 TDDDG) true; the two move
  together.
- **Third-party embeds fail loudly, not silently.** Privacy extensions and DNS filters block
  TradingView outright. `fx.html` probes for the widget frames after a grace period and toggles
  `.no-tv` on `<html>`; the CSS then hides the empty widget shells, reveals a first-party
  `.tv-fallback` note, and suppresses the "select a pair for its live chart" hint (the chart modal
  shows `.fx-modal-empty` instead of an empty frame). The probe keeps watching, so frames that
  arrive late undo the fallback. It runs off `DOMContentLoaded`, **not `load`** — a proxy that
  black-holes the request rather than refusing it never fires `load` at all.
  `.fx-modal-empty` sizes its overlay with `height:fit-content`, **never `auto`**: a `<dialog>`
  is fixed with both block insets at 0, so an auto height makes the box stretch to the viewport
  instead of centring — it framed 856px around two lines of text, taller than the panel with a
  chart in it.
- **Analytics ↔ privacy coupling:** two third-party scripts must stay disclosed in
  `privacy.html` — the cookieless Cloudflare beacon in `default.html` (loads on **every** page)
  in §3, and the **TradingView** widgets on `/fx/` (that **one** page only) in §6. Keep them in
  sync if you add/remove third-party scripts — and note §4 enumerates **both** `localStorage`
  keys by name (`ch_theme_mode`, `ch_tv_consent`), so a third one is a documentation change too.
  Since the page went bilingual, **every one of those sections exists twice**: a disclosure added
  to one half only is a policy that is wrong in one language, which is worse than not having it
  translated at all.
  (The Newsreader web font is **self-hosted** under `assets/fonts/`, not loaded from a CDN — so
  it adds no third-party request and needs no disclosure. Keep it that way.)

## The FX Map page (`/fx/`)

A second content surface besides the cover and the editions. It's a **hybrid**: ChartHorizon's own
"FX Strength & Pairs" scoreboard (bias columns, neutral row, top-6 bullish/bearish pairs,
filter-logic note, interest-rate table) rendered natively in the paper theme from a daily
snapshot, **interleaved** with two light-theme **TradingView** widgets (ticker tape, economic
calendar) that carry their own licensed live data — the strength read with a live FX price band
and the rate-decision calendar next to it.

- **Data**: `_data/fx.json` (`site.data.fx`) — `as_of`, `bullish`/`bearish`/`neutral` (currency +
  score + display `label`), `bullish_pairs`/`bearish_pairs` (top 6 each, with a `Bull/Bear ±x/<pair_max>`
  label such as `Bull +8/10`), `rate_table` (policy rate, central bank, instrument, rate-bias + tone, as-of), and the
  score scale. `fx.html` iterates it at build time; **the snapshot half is static daily, not
  live** (a public static site can't query the local dashboard) — the live half is the TradingView
  widgets.
- **A pair needs a point.** `fx.html` drops pairs whose spread is under `fx_pair_floor` (1 on the
  ±10 scale) since 2026-12-06: the export takes the top six per side whatever their size, and a
  quiet day filed EUR/USD at −0.1/10 under "Bearish pairs". The filter lives in the template, not
  the export, because the dashboard's own tab keeps the full ranking. `as_of` is printed as a
  `<time datetime>` in the site's own date forms ("December 4, 2026" on /fx/, "Dec 4, 2026" on
  the cover rail) rather than the export's "Dec 04, 2026"; `ops/website-build.sh` checks the
  `datetime` attribute.
- **Bias, never calls.** The heads say `Bullish bias` / `Bearish bias` and `Bullish pairs` /
  `Bearish pairs`. Until 2026-09-14 they said "Long bias" and "Bullish pairs · buy" / "Bearish
  pairs · short": the only imperative on the site, on the page a reader is likeliest to mistake
  for a signal service, while `/about/` says in so many words that there are no trade calls. The
  method note under the board uses `/about/`'s vocabulary for the same reason (season, hedging
  program, term structure, rate bias), not the dashboard's internal names (Seasonals, COT-Hedging).
  These labels live in `fx.html`, not in the export, so the nightly `fx.json` push cannot undo them.
- **Head, ledger, overlay (2026-09-14).** The board has no heading of its own: its as-of line is a
  `.fxmap-meta` dateline under the dek, the way an article's sits under its dek. A 13px sans-caps
  "FX Strength & Pairs" h2 stood there before, restating the h1 in a heading voice nothing else on
  the site uses. The rate table's currency column is **sticky**, which is why that one table draws
  its borders per cell (`border-collapse:separate`): collapsed borders belong to the table and
  would not move with the stuck cell. The pair overlay names the read in words beside the pair
  ("Bull +8/10", taken from the tile) instead of a bull/bear stripe along its top edge, which said
  the direction in colour alone. Both blocked-embed notes end with the remedy (allowing
  TradingView in the filter, for this page). The phone-only "Scroll the ledger sideways" line
  sits **above** the rate table since 2026-12-06; under it, a reader met it only after scrolling
  past all ~580px of rows.
- **Refresh (cross-repo — runs on the dashboard machine, NOT in this repo):** the private
  dashboard's daily job (`AUTO_UPDATE_CHARTHORIZON.command`, launchd ~23:30) calls
  `content_bot/fx_blog_push.command` → `content_bot/fx_blog_export.py`, which renders the real
  `forex.js` scoreboard headless, writes `_data/fx.json` here, and `git push`es it (only when the
  data actually moved) — the same nightly job then deploys to Pages (there is no CI; the push
  alone rebuilds nothing). So the FX numbers refresh once a day, hands-off. To edit the
  snapshot by hand, change `_data/fx.json`; the next dashboard run overwrites it.
- **TradingView = third-party scripts**, loaded only on this page, and **only after the reader
  clicks** (`ch_tv_consent`; see the click-to-load note under "Architecture") → disclosed in
  `privacy.html` §6 (see the coupling note above). So the page's default state is the strength
  board plus one first-party ask (the calendar card), not two live widgets — screenshot it accordingly. Constraint-safe: the page shows dashboard *output*, never
  links to dashboard source/installers/releases.
- It's a normal indexed page (no `noindex`/`sitemap:false`) → in `/sitemap.xml`, with its own
  `seo_title`/`description`. Not a post, so it's absent from `/feed.xml`.

## SEO

All hand-rolled in `default.html`'s `<head>` (no `jekyll-seo-tag` — its title logic fights the
`seo_title`/`subtitle` scheme), plus two `github-pages` plugins. Nothing here loads third-party
scripts, so the analytics↔privacy coupling is untouched.

- **Meta**: `<title>`, `description`, `canonical`, Open Graph + Twitter Card, and JSON-LD
  (`BlogPosting` on posts, `WebSite` on the home page) — all derived from one set of `meta_*`
  Liquid vars so they never drift. JSON-LD is inline metadata, not a script that runs.
- **Lengths are the author's job, and they had drifted.** A SERP line shows roughly 60
  characters of `<title>` and ~158 of `description`; nothing here truncates either (see the
  head comment in `default.html` for why truncating would only lose text). On 2026-09-07 all
  21 posts were over on the title and 18 of 21 on the description — the worst ran 113 and 387
  — and every standing page was over on one or both. All of them were rewritten to fit.
  **Write to the limit, don't discover it later.**
- **The brand goes first in a title, and the entity is declared once (2026-09-19).** Until
  that day the home page and `/dashboard/` carried the brand in neither `<title>` nor
  `description` — a deliberate call, argued in `default.html`'s head comment and again in
  `index.html`, that a brand-led title spends the strongest page on the domain on a name
  nobody searches. The premise expired the moment the operator searched it and found
  nothing. Two things make that query hard and **neither is fixable in this repo**: every
  engine reads "chart horizon" as the generic data-viz term **horizon chart** (Wikipedia,
  Tableau, D3, Observable all rank for it), and the unhyphenated `charthorizon.com` is
  somebody else's site. So both titles now lead with `ChartHorizon — `, **in front and not
  appended**, because a SERP line cuts at ~60 characters from the right and a trailing brand
  is exactly the half that disappears. Both run 61 characters: that is the price, and it is
  paid out of the generic tail rather than out of the name. **Posts keep the trailing
  `· ChartHorizon`** — they are found by their own headline, where the brand is context and
  not the query.
  The markup half is an `@graph` on the home page: `WebSite` + `Organization`, `sameAs` to X
  and the public mirror, `alternateName` carrying the **spaced** spelling a reader actually
  types (it held the tagline before, which is the paper's edition name and not a second name
  for the site), and a 512×512 `logo` at `assets/logo-512.png`, rendered from
  `assets/favicon.svg` because Google's logo guidance does not list SVG. `/about/` and every
  post now **reference** that `#org` `@id` instead of each emitting its own same-named
  Organization, and the list pages reference `#website` — three nodes that merely share a
  name are not an entity. The identity fields live in `_config.yml` (`brand_alt_name`,
  `brand_same_as`, `brand_logo`) because two branches emit them and a drifting pair is worse
  than one list. **A `sameAs` that 404s is worse than no `sameAs`** — which is what the X
  link was for five weeks under the account flag — so re-check every entry **logged out**
  before adding a third.
  **None of this wins the query by itself**, and it is not meant to: it is the half that is
  ours to say, and it was simply missing. The other half is the backlink count in the bullet
  below, which is still the bottleneck. Measure in Search Console, on the query `chart
  horizon`: impressions at position 20-50 mean indexed but buried (this helps), zero
  impressions mean the entity does not exist yet (only off-site mentions help).
- **Do not put the date in a post's `seo_title`.** Nineteen of the twenty-one carried one
  ("— Aug 28, 2026"), spending ~14 characters on something Google prints beside the result
  anyway. **The Hedgers' Ledger posts are the exception and keep theirs**: the generator
  reuses the same slug every week, and although the on-page headline now says what changed
  (`content/livermore/blog/headline.py`), a quiet week can repeat one, so the date is what keeps
  their titles reliably distinct. Strip it and you risk manufactured duplicate titles, which is
  worse than an overlong one. That also means the durable fix for the Ledger's title length is
  upstream in `content/livermore/blog/` (`cot_seo`), not here.
- **`last_modified_at` puts a `<lastmod>` on a standing page** — `jekyll-sitemap` takes a
  post's from its date and a page's from this field and nothing else. It is set on `/about/`,
  `/dashboard/` and `/resources/`, and **deliberately not** on `/`, `/archive/`, the four hubs
  or `/fx/`: those redraw from the posts or from the daily `_data/fx.json`, so a
  hand-typed date is wrong by the next build — and an inaccurate lastmod is discarded outright
  rather than merely being stale, which is worse than having none.
- **Every indexed page now carries a JSON-LD branch** in `default.html`: `BlogPosting`,
  `WebSite` (home), `AboutPage`, `WebPage` (`/dashboard/`, `/fx/`), `CollectionPage`
  (`/resources/`, `/archive/` and the four hubs). Only `/resources/` adds an `ItemList`,
  because its entries are off-site and exist nowhere else on the domain; on the other list
  pages the posts already carry their own `BlogPosting` markup, so a list there would restate
  what the crawler has.
- **The nav does not count for much.** Crawlers discount site-wide chrome, and on 2026-09-07
  `/about/` and `/dashboard/` had exactly one contextual inbound link each. `/about/` now links
  `/dashboard/` where it names the research dashboard, and both hubs link `/about/` from their
  standing paragraph. When a page is added, give it a link from prose somewhere, not just a tab.
- **Per-post knobs**: `seo_title`, `description`, `image`, `image_alt` (see "Publishing a post").
  Site-wide default share image: `og_image` in `_config.yml` → `assets/og-default.png`.
- **Plugins** (`_config.yml`, bundled with `github-pages`): `jekyll-sitemap` → `/sitemap.xml`,
  `jekyll-feed` → `/feed.xml`. `robots.txt` points crawlers at the sitemap. Pages with
  `sitemap: false` + `noindex: true` (impressum, privacy) stay out of both index and sitemap.
- **Search Console**: both providers are verified and crawling as of 2026-08-15. Google uses the
  `google_site_verification` token in `_config.yml`; **Bing needs no token** — its property was
  imported from Google Search Console, which carries the ownership proof across, so
  `bing_site_verification` stays empty on purpose. Verification and the sitemap only decide
  *whether* pages are crawled; the meta tags above shape *how* they appear.
- **The bottleneck is not technical.** Bing reported 14 URLs indexed, 0 errors, 0 excluded — and
  4 impressions with 0 clicks over six months, against **1 backlink**. Crawling works; nothing is
  blocked. What the site lacks is authority, which no amount of front-matter tuning buys. Treat
  new SEO ideas against that fact before spending effort on them.

## Developing locally

A static server (`python3 -m http.server`) will **not** render Liquid/posts — you need Jekyll.

**`bundle install` does not work on this Mac and never will**: it wants the `github-pages`
metagem, which needs Ruby ≥ 3.0 (via `ffi`/`i18n`), and only system Ruby 2.6.10 is installed —
no Homebrew, no rbenv. Use the monorepo scripts instead, which run **Jekyll 3.10.0, the exact
version `github-pages` pins**, on 2.6 by holding every dependency at its last 2.6-compatible
release:

```bash
ops/website-toolchain.sh              # once: gems -> ~/.local/share/charthorizon/jekyll-gems
ops/website-build.sh                  # build the WORKING TREE  -> _site/ + verify
ops/website-build.sh --from-head      # build the COMMITTED tree (what the nightly job does)
ops/website-deploy.sh                 # upload _site/ to Cloudflare Pages
```

`website-build.sh` verifies what it produced — post count, local-only file leaks, CNAME,
sitemap, feed, broken internal refs, the `/fx/` snapshot date — and fails loudly, because a
green build has never meant a correct one here. To preview without deploying, serve `_site/`
(`python3 -m http.server`) and screenshot with `.preview/shot.mjs`.

Three traps the scripts already handle, worth knowing before touching them: RubyGems on 2.6
reports a *misleading* "last version to support your Ruby" (it names one that still needs 3.0);
`JEKYLL_NO_BUNDLER_REQUIRE=true` is mandatory or Jekyll loads the Gemfile and demands
github-pages; and Psych 3.1 cannot parse `_config.yml`'s unquoted `permalink: /:year/…` inside
a flow mapping, so the build patches a *copy* of the config rather than the file. On macOS the
`--from-head` export must also be resolved with `pwd -P`, or Jekyll's `/var` vs `/private/var`
prefix check silently fails to load the layouts.

Keep `CNAME` intact on every change — it is what the Pages custom domain is matched against.
The `Gemfile` is unused — there is no CI and none is coming back. Leave it anyway: it is the
written record of the versions `github-pages` pinned, which is what the toolchain script
reproduces by hand.
