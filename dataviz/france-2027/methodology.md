# Methodology and limitations

## Data model
Source: ENEF 2026 wave 4 (Ipsos bva / CESI / CEVIPOF / Fondation Jean-Jaurès / Le Monde / Institut Montaigne), fieldwork 26 Nov–3 Dec 2026, 12,490 registered adults, online quota sample. Scenario A base: 9,376 certain to vote and expressing a choice. Page numbers are printed report pages (one-based).

- `candidates`: [name, five scenario percentages A–E, September recall percentage or null, published scenario-A margin of error in percentage points]. Pages 27–28. Null means not tested; never zero. September had a different candidate field. Differences are descriptive, not isolated changes in underlying preferences. Published margins are retained but not plotted; scenario variation is not a confidence interval. Quota sampling limits probabilistic inference.
- `profiles`: [name, 18–24 %, 70+ %, manual workers %, cadres %], pages 29–30, scenario A. The plotted x = young minus old; y = workers minus cadres. Both are differences in within-group intention rates, not shares of a candidate's supporters. Bubble area proportional to A vote intention. The panel includes the five candidates with A >= 5%, an explicit display cutoff, not a political ranking. Subgroup bases and covariance unavailable here: no fabricated whiskers. Rounded survey values.
- `lisnard`: [source, contribution in percentage points], p. 53. Transfers 11 + differential mobilisation 2.5 = 13.5; not a measured zero in September and not a proportion of the source candidate electorate. Not a full flow matrix.
- `stability`: [category, percent], p. 50. 64 stable, 36 changed; 25 switched candidates (report attributes 14 percentage points of the sample to added candidate options), 6 newly certain, 5 no longer certain. Comparison changes both time and candidate field.

## Validation
Manually transcribed against report screenshots of pp. 27–30, 50, 53. Automated checks: each scenario sums to 100; stability totals 100; Lisnard components sum to 13.5. No claims of independent double-entry validation.

## Next research stage
CHES 2024 provides expert estimates of party positions, not individual 2027 candidates. Source: https://www.chesdata.eu/ches-europe/ ; Rovny et al. (2025), Electoral Studies 97, DOI 10.1016/j.electstud.2025.102981. The official CSV link was located but download failed in the research browser; no coordinates imported. Validate country, party identifiers and candidate-party links, distinguish party proxy from individual measurements, retain expert dispersion (not automatically a confidence interval). Missing candidates remain unplaced. Add issue-level survey cross-tabs with consistent denominators; then add topic rings and comparable-wave time series. Full Sankey requires joint transition counts with compatible weights and denominators; row-conditional percentages alone are insufficient.

## Rights
Source reports remain the property of their publishers. This project contains selected factual numeric observations and original visualisation; no PDF or original figure is redistributed.
