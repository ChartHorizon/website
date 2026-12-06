---
layout: post
title: "Good for Half"
date: 2026-12-05 14:30:00 +0100
edition: "Explainer"
category: explainer
subtitle: "Bitcoin already secures loans at exchanges, lenders and, since last December, US futures brokers; measured the way banks measure stocks and gold, it would count for about half its price."
sources: "Futures through 3 December (bitcoin) and 4 December (others); bitcoin spot through 15:00 CET on 5 December · Data: ChartHorizon, CME Group, Bitstamp, Basel Committee, CFTC, SEC filings & press reports"
cards: /assets/posts/2026-12-05-good-for-half/cards
seo_title: "Can Bitcoin Be Collateral? Volatility and Haircuts"
description: "Collateral explained, and what bitcoin's volatility means for it: a 30% two-week cushion since 2018, three times the S&P 500's, and no Basel recognition."
image: /assets/posts/2026-12-05-good-for-half/title.jpg
image_alt: "Title card: an assay balance and bars of metal, with bitcoin's price since 2018 drawn across it"
markets: ["Bitcoin"]
---

Bitcoin lost 23 per cent in two days this week, from $58,858 on Wednesday to $45,199 on Friday,
and on Saturday it kept falling. At $40,782 on Bitstamp it touched its lowest price since January
2024, 31 per cent below Wednesday's close and two-thirds below its record of October 2025.

It fell just as more of the regulated financial system had begun to take it as security for
loans. A year ago the staff of the Commodity Futures Trading Commission let US futures brokers
accept it as customer margin. On 23 November they told exchanges and clearing houses that it may
count toward their financial reserves. JPMorgan, Bloomberg reported in October 2025, plans to lend
against it. And on Friday, Reuters reported, Trump Media paid $25 million to meet a margin call on
a loan it had taken against its bitcoin four days earlier.

So the question is a fair one for a week like this. What is collateral, how does a lender decide
what it is worth, and what does bitcoin's own record say about the cushion it needs?

## What collateral is

Collateral is an asset a borrower hands a lender as security. If the borrower does not pay, the
lender sells it and keeps what it is owed. That changes the lender's question from "will they
pay?" to "will the pledge still be worth enough when I have to sell it?", and so turns most of a
credit risk into a market risk.

There are two ways to hand it over. Under a pledge, a security interest in legal terms, the
borrower keeps ownership and the lender gains the right to sell on default; a margin loan against
a share portfolio works this way. Under a title transfer the lender owns the asset outright and
owes back an equivalent one at the end. A repo works this way, and the receiver can usually reuse
what it was given, which the trade calls rehypothecation.

Three numbers run every collateralised deal. The market value is marked at least daily. The
haircut is the discount the lender applies to that value. The loan-to-value ratio divides the loan
by the market value, so a 20 per cent haircut allows a loan of at most 80 per cent. Take a
$100,000 portfolio pledged for an $80,000 loan at that haircut. If the portfolio falls to $90,000,
it is worth $72,000 as collateral. The lender asks for $8,000 more, the margin call, and if the
money does not come it sells shares until the sums work again.

## Where it does the work

Collateral sits under most of finance. It lowers the rate a lender charges, because the lender
risks less, and it lets strangers deal with each other at all.

| Where | Who posts what | What for |
| --- | --- | --- |
| Bank loans | a house for a mortgage, a portfolio for a margin loan | a lower rate; something to sell on default |
| Repo | a bank or fund sells bonds and buys them back at a fixed price, often the next day | short-term funding; the base layer of the money markets |
| Futures | traders post initial margin with the clearing house in cash or government bonds, and settle gains and losses in cash every day | covers the loss a position could run up before it is closed |
| Swaps and options | both sides, under an ISDA master agreement and its credit support annex | covers counterparty risk that would otherwise be unsecured |
| Central banks | commercial banks pledge eligible assets to borrow from the ECB or the Fed | funding, and liquidity in a crisis |
| Securities lending | the borrower posts cash or bonds worth 102 to 105 per cent of the loan | short selling, delivery |
| Crypto lending | users lock coins with a lender or in a smart contract | dollars or stablecoins without selling the coins |

In futures, the market this desk follows, collateral is not a side issue but the mechanism. A
buyer does not pay the contract's value. They post a margin of a few per cent of it, gains and
losses are settled every evening, and a position whose margin call goes unpaid is closed by force.

Collateral also travels. A Treasury bond that a hedge fund posts with its broker can be passed on
in a repo, and passed on again from there. Which assets count as collateral is therefore not only
a question for each contract. It decides how much credit a financial system can build on a given
stock of safe assets.

## What makes good collateral

Good collateral can be sold quickly, at a predictable price, at the worst possible moment. Six
tests follow from that, and the right-hand column gives bitcoin's result ahead of the numbers
below.

| Test | Why it matters | Bitcoin |
| --- | --- | --- |
| Liquidity | the lender must be able to sell on default without moving the price itself | billions traded every day, around the clock; order books thin out fast in a crash |
| Price discovery | without a reliable price there is no daily valuation and no margin call | many venues and reference rates; prices can part company between exchanges under stress |
| Volatility | sets the size of the cushion between loan and collateral | about three and a half times as volatile as the S&P 500 since 2018 |
| Wrong-way risk | the collateral must not fail exactly when the borrower does | acute when the borrower is a crypto firm, whose fortunes rise and fall with the coin |
| Legal certainty | the lender's claim must survive the borrower's insolvency | still being built: the EU's MiCA rules have covered crypto custodians since the end of 2024, and Article 12 of the US Uniform Commercial Code provides for security interests in such assets; there is little case law yet |
| Custody | whoever holds the collateral must be able to hand it over, and nobody else | holding means controlling private keys; custodians, multi-signature schemes and insurance cost money and bring risks of their own |

Government bonds pass all six almost perfectly, which is why they are the world's standard
collateral. Stocks and gold fall short on volatility and carry larger haircuts for it. Bitcoin
passes on liquidity and price discovery, falls well short on volatility, and is young on law and
custody.

## How a haircut is set

A haircut is the loss the collateral can suffer before the lender has sold it. It depends on two
things: how much the price moves, and how long the sale takes.

That stretch of time is the holding period, or the margin period of risk. It runs from the last
margin call that was paid to the moment the collateral is sold. It covers the missed call, the
declaration of default and the sale itself, which for a large holding may take days so as not to
swamp the market.

The Basel Committee prescribes fixed haircuts for banks that do not use their own estimates. They
assume daily valuation, daily margin calls and a holding period of ten business days.

| Collateral | Supervisory haircut |
| --- | --- |
| Cash in the same currency | 0% |
| Top-rated government bonds (AAA to AA-), up to one year | 0.5% |
| The same, more than five years | 4% |
| Equities in main indices, and gold | 20% |
| Other listed equities | 30% |
| Add-on when loan and collateral are in different currencies | 8% |
| Bitcoin and other unbacked cryptoassets | not recognised |

The haircuts come from the Basel Framework's
[CRE22](https://www.bis.org/committees/bcbs/basel-framework/standard/cre/22/inforce/2023-01-01/published/2020-11-26),
paragraphs 22.49 to 22.57, in force since January 2023, and the crypto line from
[SCO60](https://www.bis.org/committees/bcbs/basel-framework/standard/sco/60/inforce/2026-01-01/published/2024-11-27),
in force since January 2026.

The last row matters. Under the Basel crypto standard, unbacked cryptoassets "are not eligible
forms of collateral", and a bank that takes them "will receive no recognition" for them when it
measures its exposure. A bank may lend against bitcoin, but for capital purposes the loan counts
as unsecured. Secured in economic terms and naked in regulatory ones, such a loan is expensive for
a bank to hold.

The holding period differs by deal: five business days for repos, ten for derivatives and margin
loans, twenty for ordinary secured loans without daily margin calls. Between them the haircut
scales with the square root of time, so a period four times as long needs a haircut twice as
large. That is the point to hold on to for bitcoin. A lender that can sell in minutes needs a far
smaller cushion than one that needs two weeks.

## Bitcoin's two weeks

Over two weeks, the standard holding period, bitcoin lost more than 30 per cent in one window in a
hundred since 2018. For the S&P 500 the same line sits just under 10 per cent, for gold just
over 7.

<figure class="board">
  <img src="{{ page.cards }}/two_week_loss.webp" width="1200" height="760" loading="lazy"
       alt="Horizontal bars for six assets showing the loss over 14 calendar days that was not exceeded in 99 per cent of windows from January 2018 to December 2026, each with a line to the worst loss and a tick at the Basel supervisory haircut. Bitcoin: 30.2 per cent, worst 43.0, not recognised by Basel. Nasdaq 100: 10.4, worst 19.7, haircut 20. S&P 500: 9.8, worst 22.5, haircut 20. Gold: 7.2, worst 16.0, haircut 20. Euro against the dollar: 3.2, worst 6.3, haircut 8. Ten-year Treasury note: 2.4, worst 4.1, haircut 4.">
  <figcaption>Loss over 14 calendar days, measured from every trading day from 2 January 2018 to 4 December 2026 (bitcoin to 3 December) · front-month futures, CME Group · Basel supervisory haircuts from CRE22.49 and 22.52 · ChartHorizon</figcaption>
</figure>

Basel's haircuts for stocks and gold sit at two to three times these 99 per cent figures. They also
cover nearly every one of the worst stretches since 2018; only the S&P 500, in March 2020, fell
further, by 22.5 per cent. Applied with the same margin of safety as stocks, the rule would give
bitcoin a haircut of about 60 per cent. Measured against its worst two weeks since 2018, it would
be at least 43.

The three worst two-week stretches each had a cause of their own: November 2018 (43 per cent, the
capitulation that followed the Bitcoin Cash split), March 2020 (41 per cent, the pandemic crash)
and June 2022 (35 per cent, the collapse of Celsius and Three Arrows Capital).

The holding period decides the cushion. Over a single trading day, bitcoin lost no more than 11.7
per cent on 99 days out of a hundred; over four weeks, no more than 38.2 per cent. A lender that
can sell in minutes gets by with a fraction of the cushion that one with twenty days needs.

What that means for the loan-to-value ratio shows up in a simple test: a loan against bitcoin,
left for two weeks without a margin call. How often would the cushion have failed since 2018?

| Loan-to-value | Cushion | Two-week windows since 2018 in which bitcoin fell further |
| --- | --- | --- |
| 80% | 20% | 4.1% (91 of 2,226) |
| 70% | 30% | 1.1% (24 of 2,226) |
| 60% | 40% | 0.1% (3 of 2,226) |
| 50% | 50% | none |

This fortnight now belongs in that table. From the close of 21 November to Saturday's low, bitcoin
fell 32 per cent, through the cushion of the second row, before it recovered a little. Only 16 of
the 2,226 windows since 2018 fell further, all in four earlier episodes: November 2018, the
pandemic crash of 2020, May 2021 and June 2022. Over four weeks, from 7 November, the fall reached
46 per cent; only eight windows went deeper, all in 2018 and early 2020.

<figure class="board">
  <img src="{{ page.cards }}/volatility_by_year.webp" width="1200" height="760" loading="lazy"
       alt="Lines of annualised weekly volatility by calendar year from 2018 to 2026. Bitcoin runs from 74.3 per cent in 2018 to a peak of 79.1 in 2020, falls to 38.8 in 2025 and ends at 47.7 in 2026. The S&P 500 moves between 10.7 and 29.1 and ends at 16.0. Gold runs from 9.5 in 2018 to 27.6 in 2026, its highest in the period.">
  <figcaption>Annualised volatility of weekly returns by calendar year, 2018 to early December 2026 · front-month futures, CME Group · ChartHorizon</figcaption>
</figure>

Bitcoin's volatility has come down over the years, from 74 per cent in 2018 to 39 per cent in
2025, and it rose back to 48 per cent this year. Gold swung more in 2026 than in any year
since 2018. The gap to stocks has barely changed: bitcoin still moves about three times as much
as the S&P 500.

*The figures come from the desk's archive of daily closes on the continuous front-month futures of
CME Group (bitcoin, the E-mini S&P 500 and Nasdaq 100, gold, euro FX and the ten-year Treasury
note) from 2 January 2018 to 4 December 2026. Bitcoin's run ends on 3 December, so the falls of
Friday and Saturday are not in it. The paragraph on this fortnight measures them on Bitstamp's
spot price and to Saturday's intraday low, where the archive uses closing prices; at 15:00 CET the
fall from 21 November stood at 28 per cent, and from 7 November at 43. Contract rolls shift single
readings by a few percentage points and leave the picture unchanged.*

## Where bitcoin already serves

Bitcoin is collateral already, so far mostly outside the banks. Since 2025 regulated US markets
have begun to open to it, with haircuts set by whoever has to do the selling.

On crypto exchanges bitcoin has long been the standard margin for derivatives. On so-called
inverse contracts it is the currency of settlement too: margin, profit and loss are all paid in
the coin. A trader who posts bitcoin to buy bitcoin doubles the risk, because position and
collateral fall together.

- **4 December 2026.** Trump Media
  [sent $25 million](https://www.theblock.co/news/business/2026-12-04-trump-media-25-million-margin-call-blockchain-com-bitcoin-loan-450761)
  to Blockchain.com to meet a margin call, Reuters reported, citing a person familiar with the
  matter. On 30 November the company had
  [borrowed](https://www.sec.gov/Archives/edgar/data/0001849635/000143774926038691/djt20261201_8k.htm)
  $200 million there at 74 per cent of the value of bitcoin it handed over by outright transfer of
  title, and $250 million from Coinbase at 70 per cent, with an options collar built in. Bitcoin
  stood near $60,000 then, so on paper the Blockchain.com loan's cushion of 26 per cent ran out at
  about $44,400, a price bitcoin crossed on Friday evening.
- **23 November 2026.** CFTC staff
  [advised](https://www.cftc.gov/PressRoom/PressReleases/9331-26) that US exchanges and clearing
  houses may count bitcoin, ether and payment stablecoins toward the financial resources they must
  hold to cover twelve months of operating costs, "subject to appropriate haircuts". Not toward
  their separate liquidity requirement, and as staff guidance, not a rule.
- **6 February 2026.** [Staff Letter 26-05](https://www.cftc.gov/csl/26-05/download) reissued
  December's no-action position, widening only the definition of a payment stablecoin.
- **8 December 2025.** Staff Letter 25-40, written in response to a request from Coinbase
  Financial Markets, let US futures brokers accept crypto as customer margin, limited for the first
  three months to payment stablecoins, bitcoin and ether. The clearing house sets the value and the
  haircut; where several accept the same coin, the broker applies the highest.
- **24 October 2025.** Bloomberg reported that JPMorgan
  [plans to let](https://www.theblock.co/amp/post/376038/jpmorgan-to-let-institutional-clients-pledge-btc-eth-loan-collateral)
  institutional clients borrow against bitcoin and ether, held by a third-party custodian. Earlier
  in 2025 the bank had begun accepting crypto ETFs as collateral.
- **30 September 2025.** Coinbase
  [passed $1 billion](https://www.theblock.co/news/defi/2025-10-01-coinbase-tops-1-billion-in-bitcoin-backed-onchain-loans-via-morpho-373032)
  in bitcoin-backed loans, eight months after launch.
- **16 January 2025.** Coinbase
  [began lending](https://www.theblock.co/post/335007/coinbase-bitcoin-backed-onchain-loans-morpho)
  USDC against bitcoin through the lending protocol Morpho. The coins are converted one for one
  into cbBTC; a loan needs at least 133 per cent collateral at the start, a ratio of 75 per cent at
  most, and the collateral is sold once the loan reaches 86 per cent of its value.

That last line shows how crypto lenders live with the volatility. Their cushion, 14 per cent, is
little more than one bad day for bitcoin. It works only because a smart contract sells the
collateral around the clock, within minutes, with no margin call and no grace period. The thin
cushion is not a sign that bitcoin is safe collateral. It is the price of a very hard sale.

In ordinary banking bitcoin remains the exception. Basel does not recognise it, and regulated
sellers such as clearing houses set the haircut themselves. So the road runs round the side: ETF
shares instead of coins, custodians instead of keys, case-by-case permission instead of rules.

## What the table leaves out

Bitcoin's biggest problem as collateral is not volatility alone but what happens when many lenders
have to sell at once.

- **Liquidation cascades.** Forced sales push the price down, the next loan drops below its
  threshold, the next forced sale follows. On 10 October 2025 more than $19 billion of leveraged
  positions were liquidated,
  [Reuters](https://www.tradingview.com/news/reuters.com,2025:newsml_L6N3VU0T7:0-after-record-crypto-crash-a-rush-to-hedge-against-another-freefall)
  reported, which analysts called the largest wipeout in the market's history. The harder and
  faster the sale, the stronger the loop.
- **The clock.** Bitcoin trades all week; banks settle on weekdays. A crash on a Saturday meets a
  lender who can call for margin on Monday at the earliest. Taking bitcoin as collateral means
  valuing it at weekends too, or holding a larger cushion.
- **Moving with the borrower.** In 2022 Celsius, Three Arrows Capital and FTX failed as the price
  fell: collateral and borrower lost together. Bitcoin also moves with stocks when it matters. The
  correlation of its weekly returns with the Nasdaq 100 was 0.39 in 2026, after 0.08 in 2024, by
  the desk's count. In a crisis it does little to spread a collateral pool's risk.
- **Custody and reuse.** Whoever holds the keys holds the collateral. In 2022 several crypto
  lenders lent on or commingled their customers' coins, and in insolvency those customers stood in
  line as ordinary creditors. Segregated custody and a ban on reuse belong in any such contract.
- **Technology.** A government bond does not depend on cryptography; bitcoin does. This week a
  joint statement on post-quantum cryptography from the NSA, CISA and the White House's cyber
  office was enough to set off
  [a fall of nearly a third in three days](/2026/12/05/the-lock-nobody-picked/), though it said
  in terms that it saw no immediate threat. No haircut table carries a risk of that kind.

## What it would take

Bitcoin can be collateral, and in many places it already is. Its volatility does not rule that
out; it sets the price. Where stocks and gold get by with a 20 per cent haircut, bitcoin, handled
with the same care, would need 45 to 60.

Five conditions make it work:

1. **A haircut that fits the holding period.** With two weeks to sell, that means lending no more
   than 40 to 55 per cent of the value. Thin cushions of 15 to 25 per cent work only with automatic
   sales within hours.
2. **Valuation around the clock.** The market never closes, so the monitoring cannot stop on
   Friday evening.
3. **Clean custody.** A regulated custodian, segregated accounts and a contractual ban on reuse.
4. **Distance from the borrower.** Lending to crypto firms against bitcoin doubles the risk, and a
   collateral pool needs a cap on its share of the coin.
5. **Enforceable law.** The lender's claim has to hold in insolvency, and the lender has to control
   the coins in fact.

For the borrower the arithmetic runs the other way. A loan at 50 per cent of value would have
survived every two-week window since 2018 without a margin call, but not every four-week one:
between 8 January and 5 February 2018 bitcoin fell 51 per cent, and in the four weeks to
Saturday's low it fell 46. Borrowing against bitcoin is, in effect, a promise to find cash quickly
after a fall of 30 per cent. This week such a fall took three days.

Bitcoin, then, is not collateral like a Treasury bond. It is closer to a very volatile stock:
saleable, liquid, priced around the clock, and usable only with a deep haircut and a lender ready
to sell the moment it has to.
