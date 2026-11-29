# France: how each parliamentary group voted on the Ukraine resolution

![Chart: French National Assembly groups on the CHES 2024 map, with a ring showing how each group voted](france-ukraine-vote-988.png)

One roll-call vote, drawn so that nobody disappears. The result was reported as 288 for and 54 against. That leaves out 233 of the 575 members: 132 abstained and 101 did not vote.

## How to read it

- **Circle** - one parliamentary group. Its area is the number of members.
- **Ring** - how the members split, clockwise from twelve o'clock: against, did not vote, abstained, for. The bar under the map uses the same order and works as the legend.
- **Percentage** - share of all members of the group who voted for.
- **Position** - the party the group is built around, on two scales of the Chapel Hill Expert Survey 2024: economic left-right (`lrecon`) and libertarian/green to traditional/authoritarian (`galtan`).
- **Dashed whiskers** - plus and minus one standard deviation of the individual expert ratings. They show how much the experts disagree with each other. They say nothing about differences between MPs.

## What the picture shows

- Four groups show 0% in favour. Two got there mostly by voting against, two by abstaining. A single percentage would make them look the same.
- The experts disagree most about where the Rassemblement National sits economically. Its whisker covers more than half of the axis.

## Method notes

- Vote: scrutin public n° 988, 12 March 2025, European resolution calling for stronger support for Ukraine (it also called for the seizure of frozen Russian assets).
- "Did not vote" is the group size minus the votes cast.
- Group to reference party: LFI - FI, SOC - PS, EcoS - LE/EELV, DEM - MoDem, EPR - RE, HOR - Horizons, DR - LR, RN - RN. GDR uses PCF as a proxy.
- LIOT, the non-attached members and UDR have no reference party in CHES 2024. They are shown in a box at the same scale, without a position.
- DEM overlaps EPR, so its circle is moved aside. A small dot marks its position and its whiskers are left out.
- Whiskers are clipped to the 0-10 scale. A clipped end has no cap.
- It is one vote on one text. It does not describe anyone's policy as a whole.

## Sources

- Assemblée nationale, compte rendu de la 2e séance du mercredi 12 mars 2025, analyse du scrutin n° 988: https://www.assemblee-nationale.fr/dyn/17/comptes-rendus/seance/session-ordinaire-de-2024-2025/deuxieme-seance-du-mercredi-12-mars-2025-annexe.pdf
- The same vote on Datan: https://datan.fr/votes/legislature-17/vote_988
- Chapel Hill Expert Survey 2024, files `CHES_2024_final_v2.csv` and `CHES_2024_ALL_Stacked_Expert.csv`: https://www.chesdata.eu/ches-europe/
- Rovny, J., Polk, J., Bakker, R., Hooghe, L., Jolly, S., Marks, G., Steenbergen, M., Vachudova, M. A. (2025). The 2024 Chapel Hill Expert Survey on political party positioning in Europe: Twenty-five years of party positional data. *Electoral Studies* 97, 102981.

The CHES files are not in this repository. Download them from the link above.

## Run it

```
pip install -r requirements.txt
python chart.py data/CHES_2024_final_v2.csv data/CHES_2024_ALL_Stacked_Expert.csv france-ukraine-vote-988.png
```

The last optional argument switches how the "for" segment is drawn (`rim_out` is the default). The chart uses the Inter typeface and falls back to DejaVu Sans when Inter is not installed.

## How it was made

The code was written with Claude (Anthropic). The vote counts and group sizes were checked against the official record of the sitting, and the party positions are computed directly from the CHES files by the script.
