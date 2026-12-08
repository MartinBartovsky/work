# France 2027 — Electoral Landscape

Version 0.3 · 2026-12-08 · descriptive research, not a forecast.

![Electoral landscape](output/electoral-landscape.svg)

## Reproduce

Run `node chart.js` (Node.js 18+, no dependencies). Optional PNG export: `inkscape output/electoral-landscape.svg --export-filename=output/electoral-landscape.png`.

Data: [ENEF wave 4 official report](https://www.ipsos.com/sites/default/files/ct/news/documents/2026-12/enquete-electorale-francaise-2026-vague-4-rapport-complet-web.pdf), [CEVIPOF project](https://www.sciencespo.fr/cevipof/fr/etudes-enquetes/l-enquete-electorale-francaise-2026-2027-election-presidentielle/). See [methodology](methodology.md) and [source registry](sources.csv).

The first release visualises five scenario-specific vote-intention distributions, two demographic contrasts, the decomposition of Lisnard's score and voter stability. The second release adds a party-proxy ideological map and two separate transition matrices; individual candidate scores remain unassigned.

## Ideology and electoral transitions (v0.2)

![Ideology and electoral transitions](output/ideology-transitions.svg)

Run `node ideology-transitions.js`. See [methodology addendum](methodology-v02.md) and [data](data/ideology-transitions.json).

## Interactive Electoral Observatory (v0.3)

[Open/download the standalone HTML dashboard](dashboard.html). GitHub file preview does not execute JavaScript; download the file and open it locally, or serve this directory as a static site. No external dependencies or network calls. The previous SVGs remain as historical snapshots. See [dashboard methodology](methodology-v03.md) and [dashboard data](data/dashboard-v03.json).

## Longitudinal history (8 December 2026)

[Live dashboard](https://martinbartovsky.github.io/work/dataviz/france-2027/dashboard.html) · [Manifest](data/manifest.json) · [History methodology](methodology-history.md). ENEF September and December scenario observations, weekly retrospective pointers and one separate Harris scenario. No interpolation.
