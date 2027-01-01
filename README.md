# SMS Spam Classifier

> A machine learning web app that tells you whether a text message is spam.
> **Live demo:** _(add your Streamlit link here in week 3)_

<!-- Week 3: add a screenshot or GIF of the app here -->

## What it does

Type in any SMS message and the app predicts **spam** or **ham** (not spam), with a probability.

## Dataset

[SMS Spam Collection](https://archive.ics.uci.edu/dataset/228/sms+spam+collection) from the UCI Machine Learning Repository:
5,574 English SMS messages, each labeled `spam` or `ham`. About 13% are spam, so the classes are **imbalanced**.

## Approach

1. **Exploratory data analysis:** class balance, message length, the most common words in each class
2. **Features:** turn text into numbers with TF-IDF
3. **Models:** compare _(fill in: Naive Bayes, Logistic Regression, Linear SVM, Random Forest)_ with 5-fold cross-validation
4. **Evaluation:** precision, recall and F1 on the spam class. Accuracy alone is misleading here, because a model that always says "ham" already gets about 87%.
5. **App:** Streamlit, deployed on Streamlit Community Cloud

## Results

_(Fill in during week 2)_

| Model | Precision (spam) | Recall (spam) | F1 (spam) |
|---|---|---|---|
| Always "ham" (dummy) | | | |
| TF-IDF + Naive Bayes (baseline) | | | |
| ... | | | |

## What I learned

_(Fill in from your notebook notes)_

## Limitations

_(For example: what kinds of messages does the model get wrong?)_

## Setup

```bash
cd sms-spam-classifier
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python src/download_data.py
jupyter lab
```

## Project structure

```
sms-spam-classifier/
├── data/raw/              # dataset (downloaded, not committed)
├── models/                # saved models (week 2)
├── notebooks/
│   ├── 00_warmup_iris.ipynb     # warm-up: the full ML workflow on the Iris dataset
│   └── 01_eda_baseline.ipynb    # explore the SMS data and train a first model
├── src/
│   └── download_data.py
├── app.py                 # Streamlit app (week 2)
└── requirements.txt
```

## Credits

The tutorials I learned from are listed in [PLAN.md](PLAN.md).
