# PROJECT_CONTEXT.md

> Context file for AI coding assistants (Claude, Codex, Copilot...). Read it fully before writing or modifying any code in this repository.

## 1. Project Overview

**Name:** Healthy vs Rotten Fruit Classification (classical computer vision)

**Goal:** Classify a fruit image as **healthy** or **rotten** using **classical image processing methods only** (no deep learning in the main pipeline).

**Core methods:**
- Otsu thresholding (global)
- Adaptive thresholding (mean / Gaussian)
- Shannon entropy as a texture / heterogeneity feature
- Morphological operations, color-space analysis (HSV, Lab)
- Lightweight classical classifiers (threshold rule, SVM, Random Forest, k-NN)

**Optional reference:** a small CNN used only as a modern baseline for comparison, never as the main method.

**Scope:** start with 1 fruit (apple), then extend to banana and orange.

## 2. Pipeline

```
Image
 -> Resize (256x256)
 -> Denoise (Gaussian / median blur)
 -> Illumination normalization (CLAHE, optional)
 -> Fruit segmentation (Otsu or adaptive threshold + morphology + largest connected component)
 -> Defect segmentation inside the fruit mask (Otsu on S or V channel -> dark spots)
 -> Feature extraction
 -> Classifier
 -> healthy / rotten
```

### Features
- Shannon entropy of the fruit region (grayscale and per channel)
- Defect ratio = dark-spot area / fruit area
- Color statistics: mean and std in HSV and Lab
- Optional texture: GLCM (contrast, homogeneity), LBP histogram
- Optional shape: circularity, solidity

### Classifiers (compare all)
1. Rule-based threshold on defect ratio + entropy (baseline)
2. SVM (RBF)
3. Random Forest
4. k-NN

## 3. Evaluation Protocol

**Data splits**
- Train 70% / validation 15% / test 15%, stratified by class
- **External test set:** images from a different source (another dataset and/or personal phone photos, 50 to 100 images). It must **never** be used for training, threshold tuning, or hyperparameter selection.

**Metrics:** accuracy, precision, recall, F1-score, confusion matrix. Report per fruit and overall.

**Priority metric:** recall on the `rotten` class (a rotten fruit classified as healthy is the worst error).

**Targets**

| Set | Accuracy | Recall (rotten) | F1 |
|---|---|---|---|
| Internal test | >= 90% | >= 90% | >= 0.90 |
| External test | >= 80% | >= 85% | >= 0.82 |

Acceptable drop from internal to external: <= 10 points. A drop above 15 points means overfitting to dataset conditions.

**Ablations to run:** Otsu vs adaptive, with vs without entropy, with vs without CLAHE.

## 4. Dataset

- Main source: Kaggle "Fruits fresh and rotten for classification" (apple, banana, orange)
- Target size: at least 500 to 1000 images per class per fruit, balanced
- Folder layout:

```
data/
  raw/                 # original images, never modified
    apple/{healthy,rotten}/
    banana/{healthy,rotten}/
    orange/{healthy,rotten}/
  external/            # external test set, untouched until final evaluation
    apple/{healthy,rotten}/
  processed/           # masks, cached features (CSV)
```

## 5. Repository Structure

```
fruit-classification/
├── PROJECT_CONTEXT.md
├── README.md
├── requirements.txt
├── data/
├── notebooks/
│   ├── 01_eda.ipynb
│   ├── 02_segmentation.ipynb
│   ├── 03_features.ipynb
│   └── 04_classification.ipynb
├── src/
│   ├── config.py            # paths, image size, random seed
│   ├── preprocessing.py     # resize, blur, CLAHE
│   ├── segmentation.py      # Otsu, adaptive, morphology, defect mask
│   ├── features.py          # entropy, defect ratio, color stats, GLCM
│   ├── classify.py          # train / predict (SVM, RF, kNN, rule)
│   ├── evaluate.py          # metrics, confusion matrix, plots
│   └── utils.py
├── results/
│   ├── figures/
│   └── metrics/
└── app/                     # optional Streamlit demo
```

## 6. Working Environment

**Hardware requirement:** CPU only is enough for the classical pipeline (OpenCV + scikit-learn). A GPU is needed only for the optional CNN baseline.

**Primary environment (training and experiments): local machine**
- OS: Windows 10/11, Linux, or macOS
- Python 3.10 or 3.11
- Editor: VS Code with the Python and Jupyter extensions
- Isolated virtual environment (`venv` or `conda`)
- Git for version control

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate    Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
```

**Secondary environment (only for the optional CNN baseline): Google Colab**
- Runtime type: GPU (T4)
- Mount Google Drive for the dataset
- Keep the classical pipeline code identical; only the CNN notebook runs on Colab

**requirements.txt**
```
numpy
opencv-python
scikit-image
scikit-learn
scipy
pandas
matplotlib
seaborn
joblib
jupyter
streamlit        # optional demo
tensorflow       # optional CNN baseline only (or torch)
```

## 7. Coding Conventions

- Python 3.10+, type hints on all public functions, docstrings (short, English)
- Follow PEP 8; format with `black`, lint with `ruff`
- Pure functions in `src/`; notebooks only call functions, no business logic inside notebooks
- Fix random seed (`SEED = 42`) in `config.py` and use it everywhere (splits, models)
- Use `pathlib.Path`, never hard-coded absolute paths
- Read images with OpenCV (BGR) and convert explicitly (`cv2.cvtColor`); never mix RGB and BGR silently
- Cache extracted features to `data/processed/features.csv` to avoid recomputation
- Save models with `joblib` in `results/models/`
- Every figure saved to `results/figures/` with a descriptive file name
- Keep code simple and readable; no unnecessary abstractions

## 8. Rules for the AI Assistant

1. Use **only classical methods** in the main pipeline. Do not replace segmentation with deep learning.
2. Never tune thresholds or hyperparameters on the **external test set**.
3. Keep train/validation/test splits stratified and reproducible (fixed seed).
4. When adding a feature or method, also provide the matching ablation or comparison.
5. Always report metrics with the confusion matrix, per fruit and overall.
6. Prefer small, testable functions and show a short usage example.
7. If the dataset conditions (lighting, background) are uncertain, prefer adaptive thresholding and illumination normalization.
8. Do not modify files in `data/raw/` or `data/external/`.

## 9. Work Plan (status checklist)

- [ ] Project setup and environment
- [ ] Dataset download, cleaning, stratified split
- [ ] Preprocessing (resize, blur, CLAHE)
- [ ] Fruit segmentation (Otsu / adaptive)
- [ ] Defect segmentation (spots inside the fruit)
- [ ] Feature extraction (entropy, defect ratio, color, texture)
- [ ] Baseline rule-based classifier
- [ ] SVM / Random Forest / k-NN
- [ ] Internal evaluation + ablations
- [ ] External evaluation (new dataset / own photos)
- [ ] Error analysis
- [ ] Optional CNN baseline
- [ ] Report + optional Streamlit demo
