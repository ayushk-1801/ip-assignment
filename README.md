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

## Why Logistic Regression?
- It's a classification task.
- Fast to train and tune hyperparameters.
- Handles high-dimensional sparse data efficiently.
- Highly interpretable.

## 1. How would this pipeline break in production?
- The `SELECT` queries load all the data in the ram which may cause out of memory error.
- If the layout of the websites are changed then we need to make the changes accordingly.
- Little bit slow as we are not using parallel execution.
- Rate Limiting from target websites may cause issue.


## 2. How would you monitor data quality?
- Using data validation libraries to validate the data type before saving it in the database.
- Using trusted sources to scrape the data from.


## 3. How would you retrain the model periodically?
- Scrape the data on regular interval of time.
- Save the model hyperparams, dataset version, metrics along side the production version.
- If the model performs better than the current production model then replace the model in production else improve the model.


## 4. What improvements would you make with more time?
- Fetching multiple pages in parallel to speed up data collection.
- Using bulk database operations to save db write time.
- Try out other models that can improve performance.
- Currently the recall for `low` is lower than the rest target classes, I would try to improve it by getting more data or generating synthetic data.

