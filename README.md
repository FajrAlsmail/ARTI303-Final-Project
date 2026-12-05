# AI-Powered Book Discovery System




> **Course:** ARTI303 — Programming for Artificial Intelligence
> **Project type:** Final group project (5 students)
> **Project name:** LitMatch
> **Status:** Implemented and tested; ready for final submission.

## 1. Project Overview

LitMatch is an AI-powered book discovery application that helps
readers find books based on their preferences, mood, interests,
and desired reading experience.

The application uses Natural Language Processing (NLP) and
semantic similarity to compare user preferences with actual
book descriptions.

The system is implemented in Python with an interactive
Streamlit interface.

## 2. Problem Statement

Traditional book searches mainly rely on titles, authors,
genres, and popularity. These methods may not capture specific
reading preferences such as atmosphere, mood, or story themes.

**Target users:** Readers seeking personalized book recommendations.

**Goal:** Provide relevant and explainable book recommendations
while reducing the time required to discover suitable books.

## 3. System Features

- Free-text book preference input.
- Mood selection.
- Book category selection.
- Semantic book recommendations.
- Configurable number of recommendations (default: 5).
- Things to Avoid filtering.
- Why This Book? explanations.
- Dataset visualizations.
- Logging and exception handling.
- Automated unit and integration testing.

### Things to Avoid

Users can enter unwanted topics separated by commas.

The system checks available titles, genres, and descriptions
using case-insensitive keyword matching. Matching books are excluded
before semantic ranking.

### Automatic Content Filtering

The system automatically excludes books containing predefined
inappropriate-content keywords in their titles, genres, or
descriptions, even when Things to Avoid is empty.

Testing on the actual dataset excluded 206 out of 6,548
books, leaving 6,342 eligible records.

### Strict Category Filtering

When users select book categories, recommendations are
restricted to their corresponding dataset genres before
semantic ranking.

If no matching books remain, the application displays a
warning instead of recommending unrelated books.

Automatic filtering relies on available metadata and cannot
guarantee the complete absence of inappropriate content.

### Why This Book?

Each recommendation includes an explanation based on available
information:

- Semantic similarity score.
- Book genres.
- Matching description keywords.
- Average rating.

Explanations do not invent missing book information.

## 4. AI Approach

The recommendation engine uses the pretrained
sentence-transformers/all-MiniLM-L6-v2 model.

Book descriptions and user queries are converted into numerical
embeddings. Cosine similarity is used to rank relevant books.

Book embeddings are cached locally to improve subsequent
application loading.

### Recommendation Workflow

1. Collect user preferences.
2. Filter unwanted books.
3. Preserve alignment between books and embeddings.
4. Calculate semantic similarity.
5. Rank eligible books.
6. Generate evidence-based explanations.
7. Display recommendations.

The evaluation module is located in src/evaluation.py.

## 5. Dataset and Processing Workflow

**Dataset:** 7k Books with Metadata

**Source:**
https://www.kaggle.com/datasets/dylanjcastillo/7k-books-with-metadata

**License:** CC0 Public Domain, as documented in data/README.md.

| Dataset information | Value |
| --- | ---: |
| Original records | 6,810 |
| Original columns | 12 |
| Removed incomplete records | 262 |
| Removed duplicates | 0 |
| Cleaned records | 6,548 |

The cleaned dataset includes:

- book_id
- title
- authors
- description
- genres
- average_rating

Raw and processed datasets are excluded from GitHub according
to the team workflow.

See data/README.md for dataset documentation.

## 6. Technology Stack

- Python
- pandas
- NumPy
- Matplotlib
- scikit-learn
- Sentence Transformers
- Streamlit
- pytest
- Git and GitHub

The application was tested using Python 3.13.2.
Dependency versions are specified in requirements.txt.

## 7. Project Structure

```text
ARTI303-Final-Project/
├── app.py
├── src/
│   ├── data_loader.py
│   ├── preprocessing.py
│   ├── eda.py
│   ├── visualizations.py
│   ├── recommender.py
│   ├── evaluation.py
│   ├── filters.py
│   ├── explanations.py
│   ├── integration.py
│   └── config.py
├── data/
├── assets/
├── tests/
│   ├── test_filters.py
│   ├── test_explanations.py
│   └── test_integration.py
├── docs/
├── config.example.json
├── requirements.txt
├── CONTRIBUTING.md
└── README.md
```

The tests directory also contains tests developed by other
team members.

## 8. Installation and Running the Application

### Step 1: Clone the repository

```bash
git clone https://github.com/FajrAlsmail/ARTI303-Final-Project.git
cd ARTI303-Final-Project
```

### Step 2: Create a virtual environment

```powershell
python -m venv .venv
```

Activate it in Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 3: Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 4: Prepare the dataset

Download books.csv from the documented Kaggle source.

Place the file at:

```text
data/raw/books.csv
```

Generate the cleaned dataset:

```bash
python -m src.preprocessing
```

### Step 5: Run the application

```bash
python -m streamlit run app.py
```

Open http://localhost:8501 in your browser.

The first run may require downloading the AI model and
generating book embeddings.

### Configuration

The application reads config.json when available.
Otherwise, it uses config.example.json or default settings.

Configurable settings include:

- Dataset path.
- Recommendation count.
- Embedding model.

The random_seed setting is reserved for future use.

### Automated Testing

Run the complete test suite:

```bash
python -m pytest -v
```

Run filtering, explanation, and integration tests:

```bash
python -m pytest tests/test_filters.py tests/test_explanations.py tests/test_integration.py -v
```

During integration testing, the following results were recorded:

| Test category | Passed |
| --- | ---: |
| Filtering | 13 |
| Explanations | 7 |
| Integration | 10 |
| Existing team tests | 18 |
| Total | 48 |

All 48 automated tests passed successfully, including
automatic content filtering, strict category filtering,
and integration with the recommendation engine.

## 9. Team Collaboration

The project is developed by five students with responsibilities
covering:

- Data preparation.
- Exploratory data analysis and visualization.
- AI recommendation and evaluation.
- Streamlit interface.
- Advanced features, testing, and integration.

Each student contributes through a separate feature branch
and Pull Request.

See CONTRIBUTING.md for collaboration guidelines.

## 10. Deliverables and Limitations

### Deliverables

- Streamlit application.
- Python source code.
- Documented dataset and processing workflow.
- AI recommendation and evaluation modules.
- Automated tests.
- Project report.
- AI Usage Report.
- Presentation.

### Limitations

- Book descriptions may contain incomplete information.
- Genre labels may be inconsistent.
- Keyword-based filtering cannot guarantee the absence
  of unwanted content.
- Keywords may appear in descriptions without representing
  actual book content.
- Semantic similarity scores are not probabilities or
  guarantees of reader satisfaction.
- Recommendations depend on available dataset information.
- Dependency compatibility outside the tested environment
  has not been fully verified.

**Submission deadline:** December 3, 2026.
