# C. Source verification register

**Machine data:** `source-check.csv` (36 rows, run 2026-12-12T20:04Z). **Method:** HTTP GET with a browser
user agent, 15 s timeout, first 200 kB read, `<title>` captured. A status of 200 is **reachability**, not
retrieval of the cited content.

## 1. Results by status

| Status | Count | Meaning |
| --- | --- | --- |
| Retrieved, real page | 22 | 200 with a title that matches the cited work (4 are PDFs with no title) |
| Retrieved but a block page | 2 | 200 whose title is "Request Rejected" or a bot check |
| HTTP 403 | 10 | publisher refused this client |
| HTTP 429 | 1 | rate-limited (Met Museum) |
| Network error | 1 | `chs.harvard.edu` (URLError) |
| **Total** | **36** | |

**The important negative result:** a 200 does not mean the source was obtained. Two entries returned 200
with a rejection page. Any future check that counts 200 as "verified" will be wrong.

## 2. Every entry

| # | Source (host) | Status | Content checked |
| --- | --- | --- | --- |
| 1 | blogs.loc.gov, Friday the 13th | retrieved | no |
| 2 | chs.harvard.edu, tetraktys | **network error** | no |
| 3 | en.wikipedia, Adityas | retrieved | no |
| 4 | wiktionary, *ainalif | retrieved | no |
| 5 | wiktionary, thirteen | retrieved | no |
| 6 | festival.si.edu, Friday 13th | **block page (200)** | no |
| 7 | fulir.irb.hr, Pogliani PDF | retrieved (PDF) | no |
| 8 | archive.org, Hopper PDF | retrieved (PDF) | no |
| 9 | archive.org, Kroonen PDF | retrieved (PDF) | no |
| 10 | journal.eahn.org | **bot challenge (200)** | no |
| 11 | journals.iai.spk-berlin.de PDF | retrieved (PDF) | no |
| 12 | mathworld, abundant number | retrieved | no |
| 13 | mathworld, highly composite number | retrieved | **yes** |
| 14 | penelope.uchicago.edu, uncia | retrieved | no |
| 15 | plato.stanford.edu, Pythagoreanism | retrieved | **yes** |
| 16 | ahdictionary, eleven | retrieved | no |
| 17 | bbc.com, why we avoid 13 | retrieved | no |
| 18 | britannica, Pythagorean metaphysics | **403** | no |
| 19 | britannica, Friday the 13th | **403** | no |
| 20 | britannica, Twelve Tables | **403** | no |
| 21 | cambridge.org, twelve in ancient India | retrieved (abstract) | no |
| 22 | chabad.org, 13 attributes | **403** | no |
| 23 | chabad.org, 13 principles | **403** | no |
| 24 | etymonline, dozen | **403** | no |
| 25 | etymonline, eleven | **403** | no |
| 26 | etymonline, thirteen | **403** | no |
| 27 | etymonline, twelve | **403** | no |
| 28 | hko.gov.hk, stems and branches | retrieved | no |
| 29 | iranicaonline, zodiac | retrieved | no |
| 30 | maajournal.com PDF | **403** | no |
| 31 | metmuseum.org, Tell Halaf | **429** | no |
| 32 | museoegizio.it, star tables | retrieved | no |
| 33 | newadvent.org, numbers in the church | retrieved | no |
| 34 | sefaria.org, Rosh Hashanah 17b | retrieved | no |
| 35 | torchweb.org | retrieved | no |
| 36 | worldwidewords.org, eleven and twelve | retrieved | no |

## 3. The two content checks

**SEP, *Pythagoreanism* (§4).** Cited for: the One and Indefinite Dyad are Plato's, and Neopythagoreans
attributed them to Pythagoras. The page says: "Neopythagoreans typically emphasize the role of number in
the cosmos and treat the One and Indefinite Dyad as ultimate principles going back to Pythagoras, although
these principles in fact originate with Plato." **Claim supported.**

**MathWorld, *Highly Composite Number*.** Cited for: 12 is highly composite. The page defines it and lists
"1, 2, 4, 6, 12, 24, ...". **Claim supported.** It also shows that 12 is the fifth such number only if 1 is
counted, which the project's wording should state.

## 4. What is verified

- 36 URLs are enumerated and classified.
- 22 were retrieved; 2 of those were read against their claims and both held.
- 12 are inaccessible from this network with this client. They are **not** disproved; they are unread.

## 5. What is not verified

- **34 of 36 claims are unchecked.** A working URL is not support for a claim.
- The bibliography must not be described as independently verified.
- The 10 `403`s and 1 `429` may be client or region blocking. A human with a browser may reach them.

## 6. Verdict

**Source support: 2 of 36 checked and holding, 20 retrieved but unread, 12 inaccessible, 2 false 200s.**
The register is honest and complete. Independent verification of the bibliography remains **OPEN**, and is
listed as a condition for release.
