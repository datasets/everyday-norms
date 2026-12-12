Is it all right to eat on a bus, laugh out loud at work or kiss in a park? It depends where you are. In a survey of 25,000 people in 90 societies in 2023 and 2024, the Global Social Norms network asked how appropriate 15 everyday acts are in 10 places, from a party to a funeral to a job interview, on a scale from 1 (extremely inappropriate) to 6 (extremely appropriate). This dataset has the average answer for each act in each society (up to 150 per society), a worldwide summary and a ranking of societies by how permissive their norms are.

## What stands out

- **Some things are accepted almost everywhere.** Eating in a restaurant is the most accepted act (95% of answers on the appropriate side) and crying at a funeral is fine almost everywhere (91%). Shouting in anger in a library, cursing in a job interview and kissing in a job interview are among the least accepted (about 5% each).
- **Singing at a funeral divides the societies surveyed most.** It averages 1.0 among Saudi respondents, close to "extremely inappropriate", and 4.9 among those in the Caribbean (about 20 ratings each). Flirting and laughing out loud are the other big dividers.
- **Kissing in a public park** scores 5.3 in Finland, 5.1 in Sweden and Denmark, but 1.8 in Yemen and 2.1 in Pakistan.
- **Finnish respondents rate everyday acts most permissively** (average 3.9), ahead of Kazakhstan, Sweden, Costa Rica and the Netherlands; Algeria (2.5), Rwanda, Mongolia and Saudi Arabia are the strictest.

## Data

- `data/norms-worldwide.csv`: the 150 acts, with the worldwide mean, the share of answers on the appropriate side (4 to 6), and the societies with the lowest and highest means.
- `data/norms-by-country.csv`: one row per society and act (13,468 rows), with the number of ratings, mean rating and share appropriate (blank where fewer than 5 ratings).
- `data/societies.csv`: the 90 societies with respondents, ratings and an overall permissiveness score.

## Caveats

- **Some cells rest on few answers.** Each respondent rated a random subset of acts, so a society's mean for one act can rest on a handful of ratings (1,273 cells have fewer than 20); means of fewer than 5 are left blank. Mongolia (16 respondents) and Namibia (18) are thin overall. Filter on `ratings`. The lowest and highest societies in `norms-worldwide.csv` are chosen only among those with at least 20 ratings.
- **Samples are not representative.** Respondents were recruited by email, social media and survey firms; over half were students, the average age was 27 and 58% were women. "Society" means the people surveyed there.
- **Wording matters.** The survey was run in local languages, so an act may not mean exactly the same everywhere.
- **The permissiveness score is a simple average** computed here, not the study's own index, and societies did not all rate the same acts (Kuwait 130, Saudi Arabia 140).
- **Caribbean** pools respondents from several Caribbean countries.

## Source and licence

Global Social Norms network, Everyday Norms study: Eriksson, K., Strimling, P., Vartanova, I., Simpson, B. et al., [How everyday norms vary](https://osf.io/sh4rb/) (OSF, doi:10.17605/OSF.IO/SH4RB), file `gsn-situations-clean-long.csv`; paper: Eriksson et al. (2025), [Everyday norms have become more permissive over time and vary across cultures](https://doi.org/10.1038/s44271-025-00324-4), *Communications Psychology* 3, 145. Survey fieldwork July 2023 to May 2024. Retrieved 12 December 2026; the source file (367 MB, one row per rating) is not stored here, and `archive/` records its SHA-256.

Licence: [Creative Commons Attribution 4.0](https://creativecommons.org/licenses/by/4.0/), the licence of the OSF project. Credit: Vartanova, I. and Eriksson, K., How everyday norms vary (OSF dataset); Eriksson et al. (2025); Global Social Norms network.

Changes made here: individual ratings averaged by society and act, worldwide and per society; labels shortened. The individual responses are public on OSF; this dataset has averages only. The authors have not reviewed these aggregates.

## Upkeep

Frozen snapshot of the published study data, retrieved 12 December 2026. `scripts/build.py` rebuilds every table from the OSF file.
