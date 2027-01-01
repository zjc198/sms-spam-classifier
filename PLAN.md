# 寒假项目计划：SMS 垃圾短信分类器

**时间：** 2026/12/29 → 2027/1/18（3 周）
**最终目标：** 一个部署在网上的网页。输入一条短信，显示"垃圾 / 正常"和概率；GitHub 上有清楚的 README。

---

## 从 project-based-learning 仓库里选的教程

那个仓库只是链接清单，所以只挑跟这个项目直接相关的几篇。每篇都标了**什么时候用、学什么**。

| # | 教程 | 什么时候用 | 学什么 | 对应文件 |
|---|---|---|---|---|
| 1 | [Step-By-Step Machine Learning In Python](https://machinelearningmastery.com/machine-learning-in-python-step-by-step/) | 第 1 周前两天（热身） | 完整的 ML 流程：看数据 → 画图 → 划分数据 → 比较模型 → 评估 | `notebooks/00_warmup_iris.ipynb` |
| 2 | Learn Twitter Sentiment Analysis：[Part I 数据清洗](https://towardsdatascience.com/another-twitter-sentiment-analysis-bb5b01ebad90)、[Part II EDA](https://towardsdatascience.com/another-twitter-sentiment-analysis-with-python-part-2-333514854913)、[Part IV CountVectorizer](https://towardsdatascience.com/another-twitter-sentiment-analysis-with-python-part-4-count-vectorizer-b3f4944e51b5)、[Part V TF-IDF](https://towardsdatascience.com/another-twitter-sentiment-analysis-with-python-part-5-50b4e87d9bdd) | 第 1 周 | 文本数据怎么清洗、怎么探索、怎么变成数字 | `notebooks/01_eda_baseline.ipynb` |
| 3 | [Detecting Fake News with Python and Machine Learning](https://data-flair.training/blogs/advanced-python-project-detecting-fake-news/) | 第 1–2 周 | 跟我们的任务几乎一样：TF-IDF + 线性分类器 + 混淆矩阵 | `notebooks/01_eda_baseline.ipynb`、`02_model_comparison.ipynb` |
| 4 | Build Your First Streamlit Data App（仓库 Web Applications 部分；现在的官方版本：[Streamlit: Create an app](https://docs.streamlit.io/get-started/tutorials/create-an-app)） | 第 2 周末 | 把模型做成网页 | `app.py` |
| 5 | （选做）[Build Your Own Neural Net from Scratch](https://towardsdatascience.com/how-to-build-your-own-neural-network-from-scratch-in-python-68998a08e4f6) | 第 3 周有空时 | 用 NumPy 理解神经网络内部在做什么 | — |

**跳过的：** OpenCV 和大部分 Deep Learning 教程（2014–2018 年写的，库版本旧，第二个项目再考虑）、Twitter 系列的 Part VI–XI（Doc2Vec / Word2Vec 太绕）、Web Scraping / Bots / Misc（跟 ML 无关）。

> **用教程的正确方式：** 先读一遍理解思路，然后**在自己的 notebook 里自己写**，不要复制粘贴。教程的数据跟我们的不一样，代码本来就不能直接照搬。

---

## 第 1 周（12/29 – 1/4）：跑通

- [ ] 装好环境（见 README 的 "Setup"），能打开 Jupyter
- [ ] 读教程 1，完成 `00_warmup_iris.ipynb`
- [ ] 运行 `python src/download_data.py` 下载数据
- [ ] 读教程 2 的 Part I、II，完成 `01_eda_baseline.ipynb` 的第 1–5 部分（看数据）
- [ ] 读教程 2 的 Part IV、V 和教程 3，完成第 6–10 部分（第一个模型）
- [ ] 在 GitHub 上建仓库，第一次 push
- ✅ **本周完成标准：** 知道 baseline 模型的 precision、recall 和 F1 分数

## 第 2 周（1/5 – 1/11）：做好

- [ ] `02_model_comparison.ipynb`：比较朴素贝叶斯、逻辑回归、线性 SVM、随机森林（5 折交叉验证，看 F1）
- [ ] 试 1–2 个改进：调 TF-IDF 参数（`ngram_range`、`min_df`），或用 `GridSearchCV` 调参
- [ ] 分析分错的短信，写下原因
- [ ] 把最好的流程整理到 `src/train.py`，用 `joblib` 保存到 `models/`
- [ ] 读教程 4，写出 `app.py`，本地能运行 `streamlit run app.py`
- ✅ **本周完成标准：** 本地网页能用

## 第 3 周（1/12 – 1/18）：上线 + 包装

- [ ] 部署到 Streamlit Community Cloud，拿到公开链接
- [ ] 写完 README：Demo 链接、截图、结果表、学到了什么、局限
- [ ] 清理代码，更新 `requirements.txt`
- [ ] （选做）教程 5，或者换成 IMDB 影评数据集做情感分析版本
- ✅ **最终完成标准：** 别人点开链接就能用，看 README 就能看懂你做了什么

---

## 每天的习惯

1. 开始前看一眼这份清单，做完一项就打勾
2. 每天至少 `git commit` 一次
3. 卡住超过 1 小时就停下来：查文档、搜报错，或者问 Claude
4. 在 notebook 最后的"学习记录"里写两三句今天学到了什么，写 README 时会用到
