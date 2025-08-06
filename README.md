# GasNER

**Named Entity Recognition for Extracting Gas Sensor Synthesis Parameters Using Fine-Tuned BERT Models**

This project presents a Named Entity Recognition (NER) system for automatically extracting synthesis parameters (e.g., materials, precursors, temperatures, gas sensitivity) from scientific literature on metal oxide gas sensors. I fine-tuned two domain-specific language models — **SciBERT** and **MatSciBERT** — on a custom-labeled dataset focused on hydrothermal synthesis techniques.

---

## 🧠 Project Highlights

- 🔬 **Domain**: Materials Science — Gas Sensor Synthesis
- 🤖 **Models Used**: SciBERT, MatSciBERT (via Hugging Face)
- 📝 **Dataset**: 500 labeled sentences annotated using Doccano
- 🎯 **Task**: Named Entity Recognition (NER) for MATERIAL, PRECURSOR, TEMPERATURE, PH, GAS_SENSITIVITY, etc.
- 📊 **Evaluation**: Precision, Recall, F1-Score, Confusion Matrices
- ✅ **Result**: MatSciBERT slightly outperformed SciBERT in overall F1-Score

---

## 📂 File Structure

```bash
.
├── gas_bert_dataset_collection.ipynb   # Collect and annotate dataset using spaCy, regex, and Doccano
├── gas_bert_finetune.ipynb             # Fine-tuning & evaluation scripts for SciBERT and MatSciBERT
├── info.txt                            # Contains links to trained models and dataset
```

---

## 📥 Download Links

check info.txt

---

## 🚀 How to Use

1. Clone the repository:
   ```bash
   git clone https://github.com/myltiplex1/GasNer.git
   cd GasNER
   ```

2. Open and run the Jupyter Notebooks in order:
   - `gas_bert_dataset_collection.ipynb` to collect and annotate data
   - `gas_bert_finetune.ipynb` to fine-tune and test the models

3. Optionally, download the pre-trained models and dataset from `test.txt`.

---

## 📈 Results Summary

| Model        | Micro F1 Score | Best Entity Recognition |
|--------------|----------------|--------------------------|
| **SciBERT**  | 0.94           | MATERIAL, PRECURSOR      |
| **MatSciBERT** | **0.9537**   | MATERIAL, TEMPERATURE    |

MatSciBERT produced cleaner token boundaries and more accurate outputs for chemical entities.

---

## 🧪 Entities Extracted

- `MATERIAL` — e.g., ZnO, TiO2
- `PRECURSOR` — e.g., Zn(NO₃)₂
- `TEMPERATURE` — e.g., 180°C
- `PH` — e.g., pH 7
- `GAS_SENSITIVITY` — e.g., 40 ppm
- `REACTION_TIME`, `PRESSURE`, `PRECURSOR_CONC.`, `ADSORPTION_ENERGY`

---
