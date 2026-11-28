# Faceless YouTube niche ranking for the 5-minute 3D pipeline

Date: 2026-11-28
Budget reference: about €50/month, five 5-minute 480p videos, about $9.60 per video.

## Method

- `/last30days` ran with a three-query plan across Reddit, YouTube, Hacker News,
  Polymarket, GitHub, and web. Result: 6 items from Reddit and GitHub, mostly off-topic.
  YouTube failed with `CERTIFICATE_VERIFY_FAILED`; keyless web grounding was unavailable.
  That run is not the ranking basis.
- `/agent-reach` web search supplied the niche data: RPM bands, median RPM, saturation,
  production effort, policy safety, demand medians, and YouTube monetization rules.
- Scores are 1-5. Weights: RPM 25%, competition 15%, pipeline fit 20%, policy/rights 15%,
  demand 10%, evergreen 5%, monetization speed 10%. Weighted score is out of 100.
- Pipeline fit means: can a 5-minute, 480p, 3D blockout-and-stitch video carry the niche
  without expensive live footage, rights, or a presenter?

## Evidence table

RPM bands and saturation/effort/policy come from Unfaced's 25-niche ranking. Median RPM comes
from Returbe unless marked otherwise. Demand is Cookstudio's sample: median views per video
and outlier count.

| Niche | RPM band | Median RPM | Saturation | Effort | Policy / rights | Demand |
|---|---|---|---|---|---|---|
| Business case studies | $5-12 | $10.95 | Medium | High | Safe; fact-check/defamation risk | 16,750 views; 18/30 outliers |
| Science / space | $2-6 | $6.50 | Medium | Very high | Safe | 7,950 views; 16/38 |
| History documentaries | $2-6 | $5.50 | Medium | High | Safe; war/graphic ad limits | 23,000 views; 29/40 |
| Engineering / megaprojects | $2-6 | $2.1-3.1 sample | Medium | High | Safe; disaster sensitivity | 15,000 views; 26/40 |
| Unexplained mysteries / disasters | $2-5 | $3.2-5.9 sample | High | Medium | Safe | 24,250 views; 26/34 |
| Real estate / housing | $4-9 | $9.1-17.55 (NicheRPM) | Low-medium | Medium | Safe | No sample |
| Personal finance | $6-20 | $13.97 | Very high | High | Safe, but YMYL accuracy risk | No sample |
| Psychology / human behavior | $2-5 | $2.2-4.4 sample | High | Medium | Safe | 13,500 views; 19/36 |
| True crime | $3-8 | $5.00 | High | High | Ad limits; sensitive | 16,500 views; 22/40 |
| Geopolitics / maps | $2-6 | No median | Medium | Medium | Sensitive topics | No sample |
| AI / tech commentary | $4-10 | $7.90 | High | Medium | Safe; fast news cycle | No sample |
| Health / longevity | $4-8 | $4.86 | Medium | High | YMYL, careful | No sample |
| Video game lore | $1-3 | $2.7-4.5 sample | High | Medium | IP/footage risk | 17,000 views; 28/37 |
| Kids education | $1-3 | $1.50 | High | Very high | COPPA, limited ads | No sample |
| Motivation / stoicism | $1-3 (Unfaced); $5.95-11.48 (NicheRPM) | $6.00 | Very high | Low | Template/inauthentic risk | No sample |
| News / politics | $4.2-8.1 | $3.85 | Very high | High | Reused footage, sensitive ads | 230,000 median subs; daily uploads |

## Ranked table

Scores: RPM 25%, competition 15%, pipeline fit 20%, policy/rights 15%, demand 10%,
evergreen 5%, speed 10%. Higher is better; competition is scored inversely.

| Rank | Niche | RPM | Competition | Fit | Policy | Demand | Evergreen | Speed | Score | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Business case studies | 5 | 3 | 4 | 4 | 4 | 5 | 4 | **83** | Best overall balance |
| 2 | Science / space | 4 | 3 | 5 | 5 | 3 | 5 | 3 | **81** | Best visual fit, slower RPM |
| 3 | History documentaries | 4 | 3 | 4 | 4 | 5 | 5 | 3 | **78** | Best demand-to-size ratio |
| 4 | Engineering / megaprojects | 3 | 3 | 5 | 4 | 4 | 5 | 3 | **75** | Strong visual fit, lower RPM |
| 5 | Unexplained mysteries | 4 | 2 | 4 | 4 | 5 | 4 | 3 | **74** | High views, saturated |
| 6 | Real estate / housing | 4 | 4 | 2 | 4 | 3 | 3 | 4 | **69** | High RPM, poor 3D fit |
| 7 | Personal finance | 5 | 1 | 2 | 3 | 4 | 4 | 4 | **65** | High RPM, brutal competition |
| 8 | Psychology | 3 | 2 | 3 | 4 | 4 | 5 | 3 | **64** | Good evergreen, mid RPM |
| 9 | True crime | 4 | 2 | 3 | 2 | 4 | 4 | 3 | **62** | Views yes, ad limits |
| 10 | Geopolitics / maps | 3 | 3 | 3 | 3 | 4 | 3 | 3 | **62** | Sensitive, map-heavy |
| 11 | AI / tech commentary | 4 | 2 | 2 | 3 | 4 | 2 | 4 | **61** | Good RPM, bad 3D fit |
| 12 | Health / longevity | 3 | 3 | 3 | 2 | 4 | 5 | 2 | **59** | YMYL risk |
| 13 | Video game lore | 3 | 2 | 2 | 3 | 5 | 4 | 2 | **56** | High demand, IP risk |
| 14 | Kids education | 1 | 2 | 3 | 2 | 4 | 5 | 2 | **46** | COPPA, low RPM |
| 15 | Motivation / stoicism | 4 | 1 | 2 | 1 | 3 | 4 | 1 | **46** | Saturated, demonetization risk |
| 16 | News / politics | 3 | 1 | 1 | 2 | 5 | 1 | 2 | **43** | Wrong fit: rights, speed, stale |

## Readout

**Business case studies wins because it is the only niche that scores well on every axis that
matters here.** It has a $10.95 median RPM, medium saturation, safe policy position, strong
5-minute structure, and no footage rights problem. A 3D reenactment of a boardroom, factory,
or product launch is enough. The risk is factual accuracy and defamation, not copyright.

**Science/space is the best pure pipeline fit.** 3D objects, diagrams, and abstract worlds
are exactly what Blender previz does well. RPM is $6.50 and policy risk is low. It loses to
business on RPM and demand.

**History is the best demand-to-size ratio.** Returbe's median history channel has only 5,685
subscribers at $5.50 RPM, and the Cookstudio sample has the highest view median. It is more
work per video and has war/graphic-content ad limits.

**News is last.** RPM is around $3.85, competition is very high, rights and reused-footage
risk are real, it is not evergreen, and a 3D blockout pipeline cannot match a news cycle.
The median news channel has 230,000 subscribers and posts daily. Not a recoup-fast niche.

**Personal finance has the highest RPM but the worst competition score.** It is a bad fit for
a silent 3D explainer unless the channel has real financial expertise. Affiliate economics
are excellent, but trust is the product.

## Payback math

At $48/month for five videos, after monetization:

- Business at a conservative $4.60 RPM: about 10,400 views/month to cover production.
- Science at $3.50: about 13,700 views/month.
- History at $3.40: about 14,100 views/month.
- Finance at $10.00: about 4,800 views/month, but far harder to reach.
- News at $3.85: about 12,500 views/month, before rights and policy risk.

These are ad-only numbers. Before the YouTube Partner Program, affiliates and sponsors are
the only recoup path. Full ad revenue needs 1,000 subscribers plus 4,000 public watch hours
in 12 months or 10 million public Shorts views in 90 days.

## Recommendation

Pilot **business case studies** first. Publish five 5-minute videos on one narrow subniche,
for example failed consumer-tech companies or supply-chain collapses. Keep the same narrator,
palette, and 3D prop kit. If the first three do not clear 5,000 views each, switch to
science/space or engineering before spending another month.

## Limits

- RPM is estimated, not paid. Returbe and Unfaced use different samples; ranges conflict.
- Cookstudio demand is a 30-40 channel sample per niche, not the whole niche.
- `/last30days` community coverage failed for YouTube and web; Reddit returned only two
  off-topic threads. The ranking relies on web research, not fresh community sentiment.
- No channel-level competitor audit or keyword-volume pull was done.
- Scores are judgment calls on top of published ranges; the order is more reliable than the
  exact gap between adjacent niches.

## Sources

- Unfaced niche ranking, RPM/saturation/effort/policy: <https://unfaced.app/en/blog/faceless-youtube-niches-ranked/>
- Returbe median RPM by niche: <https://returbe.com/blog/youtube-rpm-by-niche>
- NicheRPM US RPM bands: <https://www.nicherpm.com/youtube-rpm-by-niche>
- Cookstudio faceless niche demand sample: <https://cookstudio.ai/blog/faceless-youtube-niches-2026-report>
- YouTube channel monetization policies: <https://support.google.com/youtube/answer/1311392>
- YouTube Partner Program eligibility: <https://support.google.com/youtube/answer/72851>
- AI slop policy coverage: <https://techcrunch.com/2026/07/20/youtube-clarifies-policies-around-ai-slop-and-upsetting-videos/>
- last30days raw output: `~/Documents/Last30Days/best-faceless-youtube-niches-2026-rpm-monetization-ai-animation-competition-raw-v3.md`
