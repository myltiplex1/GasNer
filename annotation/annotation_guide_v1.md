# Annotation guide (v1)

This guide covers the 99 real-literature records and the 498 templated sentences. The earlier GAS_SENSITIVITY label mixed response values with gas concentrations, so it is replaced by SENSOR_RESPONSE, which covers response values only, and gas concentrations are not annotated. In the templated sentences this means that:

- the 265 percentage labels are kept as SENSOR_RESPONSE;
- the 66 ratio labels are kept, with the word "ratio" left out of the span ("0.7 ratio" → "0.7");
- the 66 "X ppm" labels are removed and their sentences kept, because a concentration cannot be turned into a response value;
- the word "pH" is dropped from all 243 pH labels.

## General rules

1. Every annotation is a character span `[start, end)` in the sentence exactly as published. A value that does not occur in the sentence cannot be annotated.
2. Annotate every mention. If the same entity appears twice, both mentions are labelled.
3. One span per value. Lists and ranges are split: "120°C, 160°C and 200°C" gives three TEMPERATURE spans, and "−0.438 eV and −1.105 eV" gives two ADSORPTION_ENERGY spans.
4. Spans do not include surrounding words such as "about", "approximately", "~", or uncertainties ("± 0.53").
5. Records are kept as published. Chemical subscripts are converted to plain digits (SnO₂ → SnO2) before tokenisation, and this is the only intended change to the text. During the audit, 5 records that had been cut short (26, 86, 87, 93, 98) were restored to the full published sentence; the added text contains no entities. Hyphens that had replaced the source's en dashes in records 88 and 90 were also restored. Record 30 was replaced with the matching abstract sentence.
6. A sentence with no entities stays in the set as a negative example (sentences 53 and 68).
7. Each record is a single sentence, except record 25, which is a passage of three consecutive sentences from the same paragraph. The set is therefore described as 99 literature records.

## Entity types

| Label | What to annotate | What not to annotate |
|---|---|---|
| MATERIAL | The synthesised or sensing material. When a name and a formula are both written ("hematite (α-Fe2O3)", "indium oxide (In2O3)"), each is a separate mention and both are labelled. Composition modifiers stay in the span ("pCNH decorated Co3O4"). Doped or modified forms keep the modifier: "CeO2-doped SnO2", "Sn-doped ZnO", "N-doped tin oxide". Contiguous composites form one span: "CuO/ZnO", "Co3O4-ZnO". | Morphology words such as "nanorods", "nanosheets" or "heterostructures". Non-contiguous composites ("NiO nanosheets (NSs) and ZnO NRs") are two separate MATERIAL spans and are never merged into "NiO/ZnO". |
| TEMPERATURE | Hydrothermal or solvothermal reaction temperature. | Sensor operating temperature, calcination or annealing temperature, drying temperature. |
| REACTION_TIME | Duration of the hydrothermal reaction. | Stirring, ultrasonic treatment, ageing, calcination or drying times. |
| PRECURSOR | A compound whose role in that synthesis is to supply the metal of the target material, e.g. SnCl2·2H2O, Zn(NO3)2·6H2O, FeOOH. The decision is made by role in the sentence, not from a fixed list. | Compounds whose role is pH adjustment, mineralisation, templating or stabilisation (in these sentences: NaOH, HCl, urea, glucose, biuret, citrate). |
| PRECURSOR_CONCENTRATION | Concentration of a precursor solution (M, mM, mol/L). | Masses and amounts (g, mmol), and concentrations of non-precursor reagents (e.g. 3 M HCl). |
| PH | The numeric pH value only ("1.25", "7.0", "10"). | The word "pH", and qualifiers such as "about". |
| SENSOR_RESPONSE | The reported sensor response value: unitless ("53.6", "17.48"), percentage ("55%") or ratio ("0.7" in "0.7 ratio"). | Gas concentrations ("50 ppm", "500 ppb") and detection ranges, which are not annotated. Sensitivity calculated per unit concentration is a different quantity and is not this label. |
| ADSORPTION_ENERGY | Each energy value with its unit as written. In "from 2.62 to 0.16 eV", annotate "2.62" and "0.16 eV". | Energies that are not adsorption energies. |
| PRESSURE | Reaction pressure with unit ("~25 atm" → "25 atm"). | Qualifiers such as "~" or "about". |

## Source identity

Every sentence carries a `paper_id` (P01–P74) mapped to the paper's DOI where one exists. Different citation formats of the same paper share one ID. Folds for any grouped evaluation are built on `paper_id`, and training stops if a paper appears on both sides of a fold.

Papers with more than one sentence in the set (8 papers, 33 sentences):

| paper_id | Sentences (1-based) | Paper |
|---|---|---|
| P01 | 1–5 | Xue et al., Nanomaterials 2018, 8, 1025 |
| P02 | 6–9, 43 | Ren et al., Nanomaterials 2022, 12, 228 |
| P03 | 10–14, 42 | Hjiri et al., Sensors 2019, 19, 167 |
| P04 | 15–19 | Hambir & Jagtap, R. Soc. Open Sci. 2023, 10, 221135 |
| P05 | 20–23 | Dima et al., Processes 2022, 10, 2027 |
| P07 | 25–26 | Zhou et al., Nanomaterials 2025, 15, 25 |
| P08 | 27–28, 55 | Peng et al., Nanomaterials 2020, 10, 774 |
| P44 | 67, 83, 84 | Zhang et al., Microsystems & Nanoengineering 2022, 8, 67 |

## Provenance and source checks

- **Records 1 to 30** were collected by the authors from 10 open-access papers (P01 to P10).
- **Records 31 to 99** were collected with a Python pipeline built on LangChain, in which a large language model with search tools retrieved candidate sentences and their citations from open-access papers. The authors checked these against their sources. A duplicate was removed, leaving 69.
- **Revision audit.** The 21 records still marked as unverified were checked again against the pages listed in `evidence_checked`. Twenty were found in their sources: 5 had been cut short and 2 had altered dashes, and all 7 were restored to the published wording. Record 30 did not match and was replaced with the matching sentence from the abstract. For record 87, the page checked was an abstract copy on peeref.com and not the publisher's page. The other 78 records keep the verification made at collection and were not checked again in this audit.

## Review record

For each record, `real99_audit_v1.csv` gives the verification outcome, the original labels, the revised labels with character offsets and the reason for every change. The 66 label changes and 8 text changes were reviewed by the authors, and v1 was signed off on 3 November 2026. The frozen files are stored with SHA-256 checksums in `data/frozen/MANIFEST.json`, and any later correction creates a new version with its own checksums.
