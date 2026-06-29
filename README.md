# Ethiopian Banks Reviews Scraper & Sentiment Analysis

This project collects, cleans, and analyzes customer reviews from the Google Play Store for three major Ethiopian banks:
1. **Commercial Bank of Ethiopia (CBE)** - App ID: `prod.cbe.birr` (CBEBirr Plus)
2. **Bank of Abyssinia (BOA)** - App ID: `com.boa.boaMobileBanking` (BoA Mobile)
3. **Dashen Bank** - App ID: `com.dashen.dashensuperapp` (Dashen Bank Super App)

It implements data collection, text preprocessing, a modular NLP pipeline, VADER-based sentiment analysis, TF-IDF thematic keyword extraction, PostgreSQL loading, and visual insights.

## Project Structure
```text
ethiopian_banks_reviews/
├── .github/
│   └── workflows/
│       └── unittests.yml       # CI/CD configuration to run unit tests
├── data/                       # Scraped and processed CSV data (git-ignored)
├── notebooks/
│   └── images/                 # Generated visualization charts (git-ignored/documented)
├── reports/
│   └── insights_recommendations.md # Analysis of satisfaction drivers & recommendations
├── scripts/
│   ├── scrape_reviews.py       # Scrapes reviews from Google Play Store
│   ├── preprocess_data.py      # Cleans reviews (dedupes, drops missing values, formats date)
│   ├── sentiment_thematic_analysis.py # Performs VADER sentiment analysis, TF-IDF, and maps themes
│   ├── insert_data.py          # Inserts preprocessed & analyzed reviews into PostgreSQL
│   └── generate_insights.py    # Generates sentiment and theme distribution plots
├── src/
│   ├── preprocessing.py        # Reusable preprocessing library function
│   ├── nlp_pipeline.py         # Modular tokenization, stop-word removal, and lemmatization
│   └── schema.sql              # PostgreSQL schema defining tables and constraints
├── tests/
│   └── test_preprocessing.py   # Unit tests for the preprocessing stage
├── .gitignore                  # Prevents committing datasets, virtual envs, etc.
├── requirements.txt            # Project Python dependencies
└── README.md                   # Project documentation
```

## Setup and Installation
1. Clone the repository.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run tests to ensure everything is configured properly:
   ```bash
   python -m pytest
   ```

---

## 🗄️ PostgreSQL Database Setup (Task 3)

The database schema is defined in [src/schema.sql](src/schema.sql) and contains two tables: `banks` and `reviews` with appropriate Primary and Foreign Key constraints.

### Schema Description
- **`banks`**: Stores metadata for each bank app.
  - `bank_id` (VARCHAR(50), PRIMARY KEY)
  - `bank_name` (VARCHAR(100))
  - `app_name` (VARCHAR(100))
- **`reviews`**: Stores cleaned and analyzed customer reviews.
  - `review_id` (VARCHAR(100), PRIMARY KEY)
  - `bank_id` (VARCHAR(50), FOREIGN KEY referencing `banks(bank_id)`)
  - `review_text` (TEXT)
  - `rating` (INTEGER)
  - `review_date` (DATE)
  - `sentiment_label` (VARCHAR(20))
  - `sentiment_score` (NUMERIC(5,4))
  - `identified_theme` (VARCHAR(50))
  - `source` (VARCHAR(50))

### Connection & Loading Instructions
Ensure you have a running PostgreSQL instance and a database created (e.g., `bank_reviews_db`).

1. Create the database tables:
   ```bash
   psql -U postgres -d bank_reviews_db -f src/schema.sql
   ```
2. Run the database insertion script:
   ```bash
   python scripts/insert_data.py
   ```
   *Note: Database parameters (`DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER`, `DB_PASS`) can be customized by exporting corresponding environment variables in your terminal shell.*

---

## 📈 Visualizations & Insights (Task 4)

Run the insights generator to create analysis plots:
```bash
python scripts/generate_insights.py
```
This saves visualization charts inside `notebooks/images/` and outputs detailed statistics to your console:
- **`sentiment_distribution.png`**: Breakdown of Positive, Neutral, and Negative sentiments across CBE, BOA, and Dashen Bank.
- **`theme_frequency.png`**: Highlighting frequencies of identified user themes (App Performance, UI & UX Design, Transactions & Payments, Customer Support).

Read the full reports on drivers, pain points, and concrete product recommendations per bank inside [reports/insights_recommendations.md](reports/insights_recommendations.md).
