---
layout: post
title: "The Side Door"
date: 2027-01-01 12:20:00 +0100
edition: "Explainer"
category: explainer
subtitle: "We found no case of an AI breaking into an exchange. The attacks land on the brokers, vendors and websites around it, and in December attackers were using a Microsoft flaw less than a day after the fix."
sources: "Hong Kong SFC circular of 21 December 2026 · CFTC announcements, February and March 2023 · ESRB warning of 25 June 2026 · BIS Financial Stability Institute, Occasional Paper 28 · Japan FSA figures to November 2026 · FIA letter of 1 December 2026 · Microsoft, eSentire, Group-IB · Chart: ChartHorizon"
cards: /assets/posts/2027-01-01-the-side-door/cards
image: /assets/posts/2027-01-01-the-side-door/title.jpg
image_alt: "Title card: the crowded floor of the New York Stock Exchange in 1907, photographed with a hidden camera, with the headline The Side Door"
seo_title: "Cyberattacks on Stock Exchanges: What AI Has Changed"
description: "We found no case of an AI breaking into an exchange. Attacks hit the brokers and vendors around it, and AI has made them faster. What a trader can prepare."
---

On 17 December, 44 clients of Hung Sing Securities, a broker in Hong Kong, bought about 24 million
shares in a company called Global Strategic Group. None of them had placed the order. Somebody was
inside the broker's trading system and used their accounts to buy, while accounts at other brokers
sold. The city's regulator, the Securities and Futures Commission, put the unauthorised trades that
day at HK$35.8 million, sold through 13 firms and all in the same stock.

The exchange itself kept running. It had received orders from a member and matched them, and two
trading days later most of the money was due. Hung Sing has gone to the High Court to get back
HK$12.36 million.

Reports of cyberattacks run by artificial intelligence keep arriving, and for anyone who trades the
obvious worry is that one of them will take down an exchange. We went looking for such a case and
did not find one. There is a long record of attacks on everything around the exchange, and there is
now good evidence that AI has made attacks of that kind cheaper and much faster.

## The doors that were used

| Year | What was hit | What it stopped |
|---|---|---|
| 2010 | Nasdaq: a web service for company boards | Nothing in trading |
| 2020 | New Zealand's exchange: its public website | Trading, on four days in a row |
| 2021 | ICE, owner of the NYSE: a remote-access device | Nothing in trading |
| 2023 | ION, a software supplier to futures brokers | Trade processing at 42 clients |
| 2023 | ICBC's broker in New York | Its settlement of US Treasuries |
| 2025 | Customer log-ins at brokers in Japan | Nothing; the accounts were used to trade |
| 2026 | Brokers in Hong Kong | Online trading at one of them |

In none of these cases is the system that matches orders known to have been reached. New Zealand
comes closest to a closed exchange, and there the trading engine was never touched. The attackers
flooded the public website with traffic. The exchange publishes company announcements through it,
and without announcements it could not let trading go on. The regulator's review called such an
attack foreseeable and the exchange's crisis planning basic.

The 2021 case cost ICE $10 million, but for paperwork: nine of its subsidiaries, the New York Stock
Exchange among them, told the SEC too late. ICE says the intruder had no effect on its markets.

Japan shows what a customer's account is worth to thieves who cannot withdraw the money. By the
usual account they sell what is in it and buy a thinly traded share, which drives up the price of
stock they already hold. From January 2025 to November 2026 the Financial Services Agency counted
10,921 unauthorised trades. Shares worth ¥446 billion were sold in them and ¥390 billion bought.
Those sums are turnover and not losses, and the worst month, April 2025, is long past. But the
trades went through a working market at real prices.

For scale, the ten-hour stop at CME on 28 November 2025, longer than the one in 2019, had no
attacker in it. A data centre near Chicago had overheated. Its operator later put that down to human
error: staff and contractors had not followed the procedure for draining the cooling towers before a
frost.

## The report that stopped

The case closest to this desk is ION. On 31 January 2023 ransomware took out the software that many
brokers use to process futures trades after they are done. Trading went on. Forty-two of ION's
clients were affected, by Bloomberg's count, and several banks and brokers went back to booking
trades by hand. Firms that could not say what their customers held could not tell the regulator
either, and so the CFTC had no Commitments of Traders report to publish.

<figure class="board">
  <img src="{{ page.cards }}/cot_blackout.webp" width="1200" height="1036" loading="lazy"
       alt="Two panels, January to March 2023. Top: the net long position of commercial traders in CME yen futures rises from 18,179 contracts on 31 January to 89,603 on 7 March, while the newest public figure stays near 17,000 until 24 February and reaches 89,603 only on 16 March. Bottom: the age of the newest public report, normally 3 to 9 days, climbs to 30 days in late February and returns to normal on 24 March.">
  <figcaption>Commercial traders' net position by report date, against what had been published on each day · CFTC Legacy report, futures only · ChartHorizon</figcaption>
</figure>

For four weeks nothing came out. Then the missing reports followed one after another, and the last
late one appeared on 21 March. In the yen, the commercial traders' net long position grew from
18,179 contracts to 89,603 in the five weeks after the attack. Speculators were on the other side,
net short by 75,303 at the end of it. On the normal calendar that last figure would have been public
on 10 March. It came out on 16 March, and by then the dollar had already
dropped from 137 yen to 133.

On 10 March, the day Silicon Valley Bank failed, the CFTC published positions from 21 February.
Anyone who wanted to know how the market stood going into that weekend was reading a report 17 days
old.

## What the machines changed

The clearest count comes from Group-IB, a security company. It found signs of AI-driven break-ins at
54 financial organisations between August and early December 2026, and at one in the first half of
the year. At 15 banks and payment companies it considers the break-in confirmed. In one case an
operator attacked ten companies in two weeks and spent between $700 and $1,500 on computing.
Group-IB sells protection against this, and the figures are its own. Its verdict is sober all the
same: AI "has not invented a new attack technique. It has removed the effort."

December gave an example. On the 8th Microsoft published a fix for a serious flaw in its web server
software. Attacks began less than a day later. Microsoft says it saw an AI attack tool called ARTEX,
which scans, breaks in and looks around by itself, in many of them. Another security company,
eSentire, watched one such installation try 27 servers belonging to 15 of its customers in about
four hours.

The trail leads back towards Hong Kong, though not all the way. The regulator's first assessment is that
in some cases the intruders came in through a flaw in the same Microsoft software. A fix was
available before the incidents, and a number of the brokers had not installed it. The circular does
not say which flaw it was, who was behind the attack, or whether an AI had any part in it. Anyone
who calls 17 December an AI attack is guessing.

Caution is in order in general. A working paper from MIT's business school, which said that four in
five ransomware attacks in 2024 used AI, was withdrawn in 2025 after security researchers criticised
it. A more careful survey came out in September from the Financial Stability Institute, which is
part of the Bank for International Settlements. It describes one attacker who got into nine Mexican
government agencies with much of the technical work done by two commercial assistants, Claude Code
and GPT-4.1. It also notes that several of the victims were broken into by hand, that a person
directed the whole campaign, and that ordinary measures would have closed many of the holes.

What the supervisors agree on is time. Writing a working attack for a newly found flaw used to take
experts days or weeks, says the European Systemic Risk Board, and now takes minutes or hours. It
expects the attackers to gain more from this than the defenders in the short to medium term, and it
issued a formal warning in June.

## One hour a day

A broker can take its website down for an evening to install a fix. An exchange has less room, and
it is giving some of it away. Since 6 December Nasdaq and NYSE Arca trade 23 hours a day on
weekdays, with a pause from 8 to 9 p.m. in New York for maintenance. Futures have kept similar hours
for years.

Every fix is also a change to a system that must not fail. The European warning puts the dilemma
plainly: with too many urgent fixes at once, a firm either stays exposed or tests less and risks an
outage of its own making. The futures industry's trade body, FIA, wrote much the same to the
international standard-setters on 1 December. It wants known flaws fixed fast, but not at the cost
of stability in "high-throughput matching and clearing engines".

The same letter deals with a number worth knowing. Under the international standards, a clearing
house should be able to resume critical operations within two hours of a disruption. FIA asks that
this be treated as a reference point and not a deadline, because after a serious attack it may take
"substantially longer" to be sure the intruder is gone and the data can be trusted. That is an
honest thing to write. It also means that the industry running these systems is not promising two
hours.

## The read

An AI that switches off an exchange makes a good headline, and we would not rule it out. The
evidence so far points somewhere less dramatic: a broker that is offline, positions that cannot be
seen or closed for a day, trades in an account that its owner never placed, a report that does not
appear. We also think an outage caused by a hurried fix is at least as likely as one caused by an
intruder. That is our judgement, and no regulator has put it that way.

Most of what a trader can do about it has to be done before the day comes.

- **Find out where your stop order is kept.** Some stops rest at the exchange and work even if your
  broker is offline. Others sit on the broker's server or on your own computer and fail with it. The
  platform's manual says which is which for each order type.
- **Write down the dealing desk's number and your account number, on paper.** When brokers' platforms
  were disrupted in Malaysia in December, AmInvestment told its futures clients to phone. Hung Sing went on
  taking orders by telephone too.
- **If you keep a second broker, keep it funded.** An opposite position there removes the market risk.
  It does not close the first one, so both need margin until the first broker is back.
- **Size for a day without access.** If a position would be ruinous after 24 hours in which you cannot
  touch it, it is too large whether anyone is attacked or not.
- **Save the daily statement somewhere else.** It is the proof of what you held if the broker's records
  are in doubt.
- **Protect the log-in and ask who pays.** A passkey or a security key cannot be typed into a fake
  page; a code from a text message can. In Japan ten large brokers agreed to compensate customers, and
  Hung Sing says its clients will not be charged. Find out beforehand what yours would do.
- **Look at the date on the data.** When a positioning report is late, the last one is not the current
  one. On 10 March 2023 the difference in the yen was more than 40,000 contracts.

The photograph below is from 1907 and shows the floor of the New York Stock Exchange. It was taken in
secret, with a camera hidden in the photographer's sleeve. No lock on the building would have
prevented it.

<figure class="board">
  <img src="{{ page.cards }}/floor_1907.webp" width="1280" height="720" loading="lazy"
       alt="Archive photograph of the New York Stock Exchange floor in 1907, seen from above: a crowd of brokers around the lit trading posts, with tall arched windows behind them.">
  <figcaption>New York Stock Exchange, 1907 · Library of Congress, cropped</figcaption>
</figure>
