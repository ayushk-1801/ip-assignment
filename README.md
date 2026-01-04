# Assignment

## How to Run Locally

Follow these steps to set up the environment and run the pipeline on your local machine.

### 1. Start the Database (Docker)
Run the following command to spin up the container with the required credentials:

```bash
docker run --name mysql-container \
  -e MYSQL_ROOT_PASSWORD=rootpassword \
  -e MYSQL_DATABASE=assignment_db \
  -e MYSQL_USER=user \
  -e MYSQL_PASSWORD=password \
  -p 3306:3306 \
  -d mysql:8.0
```

### 2. Install Dependencies
```bash
pip install pandas numpy scikit-learn sqlalchemy mysql-connector-python requests beautifulsoup4 jupyter
```

### 3. Initialize the Database Schema
```bash
python models.py
```

### 4. Run the pipeline
- Open `new.ipynb` and run all cells.

## 1. How would this pipeline break in production?
The current script is designed for a local, interactive environment. In a "real world" production setting, it faces several significant risks:

* **Memory Overload (The "Select All" Problem):**
    The line `pd.read_sql("SELECT * FROM books", ...)` loads the entire database into RAM. As the dataset grows from 1,000 to 1,000,000 rows, the server will inevitably crash with an Out-Of-Memory (OOM) error.
* **Fragile HTML Parsing:**
    The scraper relies on rigid paths like `breadcrumb.find_all("li")[2]`. If the target website changes its layout—even slightly—the scraper will crash or, worse, silently collect garbage data.
* **Blocking Execution:**
    The scraping loop uses `time.sleep(0.5)` and synchronous requests. In production, this is too slow. A network hang on one page stops the entire process.
* **Database Connection Exhaustion:**
    The prediction saving loop opens and commits transactions row-by-row inside a loop. This is extremely inefficient and could lock the database or exhaust the connection pool under load.
* **Rate Limiting & IP Bans:**
    Scraping sites like NCBI (GEO) without robust proxy rotation or strict adherence to `robots.txt` often leads to IP blocking, causing the pipeline to fail permanently.

---

## 2. How would you monitor data quality?
To trust the model's predictions, we need to trust the data coming in. I would implement the following checks:

* **Input Validation (Pydantic/Pandera):**
    Before data enters the database, validate types. For example, ensure `price` is always a positive float and `rating` is an integer between 0 and 5.
* **Drift Detection:**
    Monitor the statistical distribution of the input data. If the average `title_length` changes drastically or if the percentage of "In stock" items drops to 0%, it likely indicates the scraper is broken, not a market shift.
* **Scraping Health Metrics:**
    Track the ratio of successful (200 OK) requests vs. failures (404/500). A spike in failures should trigger an alert (e.g., via Slack/Email).
* **Prediction Confidence Monitoring:**
    Track the `confidence_score` stored in the database. If the model's average confidence starts dipping below a certain threshold, it signals that the new book titles are very different from the training data.

---

## 3. How would you retrain the model periodically?
Manual retraining in a notebook isn't sustainable. I would automate this workflow:

* **Orchestration (Airflow/Prefect):**
    Set up a weekly job that executes the scraping and training scripts independently.
* **Versioning (MLflow/Weights & Biases):**
    Every time the model retrains, log the parameters, accuracy metrics, and the dataset version. This allows us to "rollback" to a previous model if the new one performs poorly.
* **Champion/Challenger Deployment:**
    Don't immediately replace the live model. Compare the new model's performance on a hold-out set against the current "Champion" model. Only promote the new model if its F1-score is higher.
* **Incremental Training:**
    Instead of retraining on the full history every time, consider fine-tuning the existing model on just the new data if the dataset becomes massive.

---

## 4. What improvements would you make with more time?
If I had another sprint to work on this, I would prioritize these upgrades:

* **Asynchronous Scraping:**
    Fetching multiple pages in parallel to speed up data collection.
* **Advanced NLP Features:**
    Currently, we use a simple `TfidfVectorizer`. I would upgrade to pre-trained embeddings (like BERT or simple Word2Vec) to better capture the semantic meaning of book titles, which likely correlates better with price than just keyword frequency.
* **Batch Database Operations:**
    Refactor the prediction saving loop to use bulk inserts (`session.bulk_save_objects` or pandas `to_sql`). Writing 1,000 rows in one transaction is significantly faster than writing 1 row 1,000 times.
* **Model Selection:**
    Logistic Regression is a linear model and fairly basic. I would experiment with Gradient Boosting (XGBoost/LightGBM) or a Random Forest, which handle categorical variables and non-linear text features much better.
* **Handling Class Imbalance:**
    The classification report shows low recall for the "low" price category. I would implement SMOTE (Synthetic Minority Over-sampling Technique) or adjust class weights to help the model identify cheaper books more accurately.


