# GasNER

Named entity recognition for the hydrothermal synthesis parameters of metal oxide gas sensors. This repository holds the data, annotation guide, notebooks and saved outputs behind the paper *NER-Based Extraction of Metal Oxide Synthesis Parameters for Gas Sensitivity Using BERT Models*, which has been accepted at OAU TekConf.

## The study in brief

SciBERT and MatSciBERT were fine-tuned on 498 templated sentences labelled for nine entity types. The models were then evaluated in three settings: on a held-out templated split and in five-fold cross-validation, on 99 records taken from 74 published papers, and after continued fine-tuning with literature records added to training, using folds grouped by source paper. A regular-expression baseline is also scored for temperature and reaction time.

| Evaluation | Data | SciBERT F1 | MatSciBERT F1 |
|---|---|---|---|
| Templated held-out split | 51 templated sentences | 1.000 | 1.000 |
| Templated five-fold cross-validation | 498 templated sentences | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Real literature, single pass | 99 literature records | 0.253 | 0.268 |
| Real literature, five-fold baseline | paper-grouped folds | 0.270 ± 0.089 | 0.284 ± 0.100 |
| Real literature, after mixing | paper-grouped folds | 0.614 ± 0.067 | 0.686 ± 0.100 |

All scores are entity-level micro-averaged F1 computed with seqeval, so a prediction counts only when both the span and its type match. The ± values are standard deviations across folds. The continued fine-tuning also included three further epochs on the templated sentences, and no control run without the literature records was made, so the improvement after mixing cannot be credited to the literature records alone.

## Entity types

`MATERIAL`, `PRECURSOR`, `PRECURSOR_CONCENTRATION`, `TEMPERATURE`, `REACTION_TIME`, `PRESSURE`, `PH`, `SENSOR_RESPONSE` and `ADSORPTION_ENERGY`, encoded with the BIO scheme as 19 labels. The rules for each type are in `annotation/annotation_guide_v1.md`.

## Repository layout

```
data/
  frozen/        the files used for every experiment, with SHA-256 checksums in MANIFEST.json
  raw/           the original templated CSV and the real records before the revision audit
annotation/
  annotation_guide_v1.md
  real99_audit_v1.csv   per-record verification, original and revised labels, and the reason for each change
notebooks/
  01_data_collection.ipynb      CrossRef retrieval, value extraction and templating, kept as it was run
  02_finetune_and_evaluate.ipynb  all 22 model fits and evaluations, with outputs
scripts/
  build_templated.py   raw templated CSV  -> templated corpus with character spans
  build_audit.py       real records before audit -> audited records and audit CSV
  freeze.py            audited files -> data/frozen/ and paper-grouped folds
  pooled_scores.py     saved predictions -> pooled before/after scores and bootstrap intervals
results/
  settings.json  hyperparameters, software versions and run times
  tables/        per-entity scores for every evaluation, pooled scores and bootstrap intervals
  predictions/   saved predictions for every evaluated record
  figures/       confusion matrices and summary chart
```

## Reproducing the results

**Training and evaluation.** Open `notebooks/02_finetune_and_evaluate.ipynb` in Google Colab with a GPU runtime, upload the four files in `data/frozen/` to `/content/`, and run every cell in order. The notebook checks the checksums, confirms that every label span matches its sentence and that no paper appears on both sides of a fold, and stops if any check fails. It writes all tables, predictions and figures to `MyDrive/GasSensorNER_v2/`. The 22 fits took about 25 minutes on an NVIDIA T4. Small differences in the scores can come from different library versions or GPUs, and the versions used are listed in `results/settings.json`.

**Pooled scores and bootstrap intervals.** The pooled before-and-after scores, false-positive counts and 95% bootstrap intervals reported in the paper come from the saved predictions:

```
pip install seqeval pandas numpy
python scripts/pooled_scores.py results
```

The script runs from the repository root and takes a few minutes. The intervals use 2,000 resamples of records drawn with Python's `random` module (seed 42), taking the 2.5th and 97.5th percentiles of micro-averaged F1.

**Rebuilding the frozen data.** From the repository root:

```
mkdir -p rebuild/frozen && cd rebuild
python ../scripts/build_templated.py ../data/raw/synthesis_sentences_data.csv templated_v1_draft.json
python ../scripts/build_audit.py ../data/raw/real99_before_audit.json real99_audit_v1.json real99_audit_v1.csv
python ../scripts/freeze.py
```

This writes into `rebuild/frozen/` and reproduces `templated_v1.json`, `real99_v1.json` and `real99_folds_v1.json` byte for byte, which can be confirmed against the checksums in `data/frozen/MANIFEST.json`. The manifest written by `freeze.py` is unsigned, and the training notebook will not run with it, so keep the committed manifest.

## About the data

The templated sentences were produced by writing values extracted from CrossRef abstracts into a small family of sentence patterns. The collection notebook did not record which paper supplied each value, so the templated sentences cannot be traced back to individual papers.

Of the 99 real-literature records, 30 were collected by the authors from 10 open-access papers and 69 were collected with a Python pipeline built on LangChain and then checked by the authors against their sources. During revision, the 21 records still marked as unverified were checked again against the published articles. Every record carries its source citation and a DOI-based `paper_id`. The records are short quotations from published papers, and copyright in the original text remains with the publishers.
