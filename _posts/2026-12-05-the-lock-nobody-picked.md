---
layout: post
title: "The Lock Nobody Picked"
date: 2026-12-05 05:30:00 +0100
edition: "The Wire"
category: wire
subtitle: "Bitcoin had its worst week since June 2022 on a cryptography warning that, in its own words, saw no immediate threat, and it fell into a futures market the ETF buyers and the carry trade had spent two months leaving."
sources: "Prices through the 4 December UTC close · COT through the 1 December report · Data: ChartHorizon, CFTC, CME Group, Yahoo Finance, SoSoValue & press reports · Charts: TradingView (Bitstamp), ChartHorizon"
cards: /assets/posts/2026-12-05-the-lock-nobody-picked/cards
image: /assets/posts/2026-12-05-the-lock-nobody-picked/title.jpg
image_alt: "Title card: an open bank vault door, with bitcoin's price since its October 2025 record drawn across it"
seo_title: "Bitcoin's Worst Week Since 2022, on a Quantum Warning"
description: "Bitcoin fell 24.5% in a week on a cryptography warning that saw no immediate threat, into a futures market the carry trade and ETF buyers had already left."
markets: ["Bitcoin"]
---

Bitcoin lost a quarter of its price this week. It closed Wednesday at $58,858 and Friday at
$45,199 on the composite spot price, and late on Friday it traded as low as $41,666 on Bitstamp.
That is 24.5 per cent below the previous Friday's close, the worst week since the one to 17 June
2022, when the lender Celsius froze withdrawals. Friday's close was the lowest since 7 February
2024, and it leaves bitcoin 64 per cent below its record close of $124,753 on 6 October 2025.

It was bitcoin's own week. The S&P 500 ended it at 7,297.07, less than half a point below where
it began. The Nasdaq 100 gained 0.6 per cent and gold 3.9 per cent. Whatever sold bitcoin did not
sell much else.

<figure class="board">
  <img src="{{ page.cards }}/btc_weekly_tv.webp" width="1200" height="760" loading="lazy"
       alt="Weekly candles of bitcoin against the US dollar on Bitstamp from January 2022 to 5 December 2026. The price falls from about 47,000 dollars to a low near 15,500 in late 2022, climbs through 2023 and 2024 past 100,000, peaks near 126,000 in October 2025, falls to about 60,000 by February 2026, rallies to about 87,000 in September and then drops in an unbroken run of red candles. The last candle, the week still open, runs from an open of 59,927 to a low of 41,666 and stands at 44,509, down 25.75 per cent.">
  <figcaption>Bitcoin / US dollar on Bitstamp · weekly · January 2022 to 5 December 2026, 04:40 UTC; the last bar is the week still open, counted from Monday · Chart: TradingView</figcaption>
</figure>

## What the warning said

The selling followed a statement that said, in as many words, that nothing was about to break.
On Wednesday the National Security Agency, the Cybersecurity and Infrastructure Security Agency
and the Office of the National Cyber Director wrote that American AI companies had "disclosed
discoveries that impact the security of some cryptography currently in use", and that their
assessment, made with those companies, was that the advances "do not present an immediate and
widespread threat to that cryptography". The same day the NSA told the owners and operators of
national security systems to "immediately accelerate" their move to post-quantum cryptography.
Eight companies, Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI and Oracle,
followed with two sentences supporting a move to the new NIST standards "as soon as possible".
None of them said what had been found.

Research that Anthropic published a few days earlier, which some of the coverage tied to the
warning, was about the replacements rather than about bitcoin. It described a theoretical quantum
attack on the lattice mathematics under some of the new post-quantum standards, and Anthropic said
the results "do not have practical, real-world consequences for today's security systems".
Bitcoin signs its transactions with elliptic curves. Nothing published this week says those have
been broken, and Coinbase's head of cryptography, Yehuda Lindell, read the government's wording as
saying that blockchain assets are not currently at risk. Rob Joyce, who used to run cybersecurity
at the NSA, called the advisories "a strategic call to arms", not "a tactical emergency".

Bitcoin fell 10.4 per cent on Thursday anyway, and 14.3 per cent on Friday.

The market did not price a break. It priced a deadline. That a large enough quantum computer could
forge elliptic-curve signatures has been known for decades; what changed on Wednesday is that the
US government told its own systems to hurry. A bank or a website can change its keys on its own
schedule once its vendors ship the new standard. Bitcoin cannot change its holders' keys for them.
The network first has to agree on a new kind of signature, and then every holder has to move their
coins to it, which the coins whose owners are gone never will (estimates cited by Yahoo Finance put
those at 2.3 to 4 million bitcoin). Bitcoin has no date for any of it. A draft proposal, BIP-360,
would close one of the gaps, and Matt Corallo, one of the protocol's developers, said on Thursday
that they intend to draft a set of proposals by the end of January 2027.

Coins sold as quantum-resistant went the other way: Zcash rose about 25 per cent and Algorand 14
per cent in the 24 hours to Friday midday, Proactive reported. Gus Galá of Monness, Crespi & Hardt
put the difference from earlier crashes to Yahoo Finance in one line: this time the doubt
"attaches to the base layer, not a counterparty".

## The market it fell into

The warning landed on a market that had been emptying for two months. By Wednesday's close bitcoin
was already 53 per cent below its record and 33 per cent below its September high of $87,364. US
spot bitcoin ETFs lost $4.18 billion in the ten sessions to 1 December, 86 per cent of it from
BlackRock's IBIT, and a further $715.6 million on Thursday, the largest one-day outflow since 27
May, by SoSoValue's count. Strategy, the company that holds about 850,000 bitcoin, closed Friday
at $64.40, down 21 per cent on the week and, The Block reported, its first close under $70 since
February 2024.

The futures show the same exit. In the CFTC's report for 1 December, two days before the crash,
open interest in CME's bitcoin contract was 16,424 contracts, the lowest since October 2023 and
less than 40 per cent of its December 2024 peak. The leveraged funds were short a net 868
contracts, their smallest net short since April 2020. At the end of 2024 their gross short was
26,850 contracts; on 1 December it was 6,079.

That short has long been read as the hedge leg of a carry trade: buy ETF shares, sell the future,
collect the difference. On 2 December the curve was paying about 5 per cent a year from the
December to the January contract, little more than a three-month Treasury bill, and when the trade
comes apart both legs close at once. The ETF shares are sold and the futures shorts are bought
back. The asset managers' net long in the futures, 963 contracts, was the lowest since October 2021.

<figure class="board">
  <img src="{{ page.cards }}/btc_futures_6m.webp" width="1200" height="911" loading="lazy"
       alt="Daily candles of the December 2026 CME bitcoin futures contract from June to 4 December 2026, with two panels beneath. The price trades near 65,000 dollars through July, jumps to about 88,000 in late September, slides from early October to about 60,000 in late November, then drops to 52,570 on 3 December and to 44,025 on 4 December. Open interest falls from about 22,000 contracts in September to 16,000 in the last report. The leveraged funds' net position, drawn against the midpoint of its six-month range at minus 4,000 contracts, sits below that line from June to October and above it from the end of October, reaching about minus 900 in the last report.">
  <figcaption>Bitcoin futures, CME December 2026 contract · daily · six months to 4 December 2026 · panels: CFTC open interest; leveraged funds net against the midpoint of its six-month range · the dashboard's calendar-spread panel is left out, because its 4 December reading came from a stale January quote · CME Group via Yahoo Finance, CFTC · ChartHorizon dashboard</figcaption>
</figure>

On the desk's board all of this adds up to nothing. Bitcoin scores zero: the hedging program reads
bullish because the leveraged funds sit at the least-short end of their six-month range, the term
structure reads bearish because the front contract trades under the next, and there is no season.
Both lights need a footnote here. A short that shrinks because a carry trade is leaving is not a
buyer arriving, and a front month under the next is bitcoin's normal state, the cost of carry,
rather than a verdict on it. And the positions are those of 1 December. Nobody's response to the
crash is in them yet.

## Where the calendar stands

Holders measure a bear market against the last two. The 2017 peak of $20,089 was followed 363
days later by a low of $3,191, 84 per cent down. The 2021 peak of $68,790 was followed after 376
days by $15,599, 77 per cent down. Friday was day 424 after the record of $126,198 on 6 October
2025, and its low was 67 per cent below it. This one has run longer than either and, so far, less
deep. Two cycles are not a law, and the desk draws no call from them. They are simply the yardstick
most of this market carries.

## What comes next

The Federal Reserve meets on Tuesday and Wednesday. A rate rise had been the market's expectation
for weeks, and Friday's payrolls made it a harder call: the economy lost 6,000 jobs in November
against about 90,000 expected, and 78,000 more came off the two months before. A hike would raise
the yield a carry trade has to beat and the cost of holding an asset that pays nothing; a pause
would ease both. Consumer prices follow on Thursday.

On Friday the CFTC publishes positions as of 8 December, the first report taken after the crash.
It will show whether the leveraged funds' short came back, which would be the carry trade
returning at a wider spread, or whether the asset managers cut further. The ETF flows answer the
same question every day.

The deadline will not move this month. Bitcoin's developers have given themselves until the end of
January to put proposals on the table, and until then the question the market sold this week has
no number to price. It is not whether the lock has been picked. It is how long it takes to change
it.
