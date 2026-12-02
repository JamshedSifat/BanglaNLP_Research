# Bangla NLP Lab — research demonstration

## Windows / macOS / Linux
Use Python 3.10 or 3.11 and Git. Extract the ZIP, then open a terminal in this folder.

```sh
python -m venv .venv
```
Windows: `.venv\Scripts\activate`  
macOS/Linux: `source .venv/bin/activate`

```sh
python -m pip install -r requirements.txt
python setup_models.py
python -m streamlit run app.py
```
Open http://localhost:8501. The dashboard runs without model files; predictions require both original checkpoints (about 885 MB total). No retraining. If Google Drive blocks the automatic download, download and extract the original research folder manually, then run:

```sh
python setup_models.py --research-folder "PATH_TO_Bangla_NLP_Final_Research"
```
Or copy the original `sentnob_weighted_banglabert` folder contents to `models/sentiment` and `BanglaBERT_FINAL` folder contents to `models/emotion`. Keep `config.json`, `model.safetensors`, tokenizer files and vocab together. Do not substitute a base model.

## What is included
Overview, live text inference (softmax sentiment; sigmoid and saved per-label thresholds for emotion), benchmark charts and CSV exports, subgroup/domain/topic analyses. Historical results are separated from corrected final emotion metrics. Model scores are not calibrated confidence guarantees.

## Verification and limitations
The source JSONs establish the label order and emotion max_length=128. Sentiment max_length=128 and BanglaBERT normalization are configurable demo defaults; verify against original training code before presenting. No checkpoint weights are included; live inference and exact preprocessing parity have not been tested in the authoring environment. Python syntax was checked. Dashboard numbers are copied from the original saved reports. Subgroup tables lack checkpoint provenance in the CSVs. The app is local, not publicly hosted. A missing or incompatible checkpoint results in an explicit error rather than fake predictions.

Sources: Google Drive folders `BanglaBERT_FINAL`, `version_2/models/sentnob_weighted_banglabert`, `FINAL_RESEARCH_RESULTS`. Normalizer installation requires Git and internet access; if unavailable, install it separately or disable normalization only after checking training preprocessing.
