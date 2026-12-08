# France 2027 — Electoral Landscape

Version 0.2 · 2026-12-08 · descriptive research, not a forecast.

![Electoral landscape](output/electoral-landscape.svg)

## Reproduce

Run `node chart.js` (Node.js 18+, no dependencies). Optional PNG export: `inkscape output/electoral-landscape.svg --export-filename=output/electoral-landscape.png`.

Data: [ENEF wave 4 official report](https://www.ipsos.com/sites/default/files/ct/news/documents/2026-12/enquete-electorale-francaise-2026-vague-4-rapport-complet-web.pdf), [CEVIPOF project](https://www.sciencespo.fr/cevipof/fr/etudes-enquetes/l-enquete-electorale-francaise-2026-2027-election-presidentielle/). See [methodology](methodology.md) and [source registry](sources.csv).

The first release visualises five scenario-specific vote-intention distributions, two demographic contrasts, the decomposition of Lisnard's score and voter stability. The second release adds a party-proxy ideological map and two separate transition matrices; individual candidate scores remain unassigned.

## Ideology and electoral transitions (v0.2)

![Ideology and electoral transitions](output/ideology-transitions.svg)

Run `node ideology-transitions.js`. See [methodology addendum](methodology-v02.md) and [data](data/ideology-transitions.json).
