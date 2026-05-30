# Market & Customer Segmentation Analysis Using Machine Learning

## Project Overview

This project uses Machine Learning techniques to analyze customer purchasing behavior and segment customers into different groups. Businesses can use these customer segments to create targeted marketing campaigns, improve customer retention, and increase sales.

The project applies:

* Data Preprocessing
* Feature Scaling
* K-Means Clustering
* PCA (Principal Component Analysis)
* Customer Profile Analysis
* Data Visualization

---

## Objectives

* Identify different customer groups based on purchasing behavior.
* Analyze annual income and spending patterns.
* Visualize customer segments using clustering techniques.
* Generate business insights for marketing strategies.

---

## Dataset

The dataset contains customer information such as:

| Column        | Description                        |
| ------------- | ---------------------------------- |
| CustomerID    | Unique customer identifier         |
| Name          | Customer name                      |
| Gender        | Male/Female                        |
| Age           | Customer age                       |
| AnnualIncome  | Annual income in Indian Rupees (₹) |
| SpendingScore | Spending behavior score (1-100)    |

### Sample Data

| CustomerID | Name       | AnnualIncome | SpendingScore |
| ---------- | ---------- | ------------ | ------------- |
| 1          | Jairam     | 650000       | 78            |
| 2          | Sneha      | 450000       | 65            |
| 3          | Sai Kalyan | 800000       | 90            |
| 4          | Sudeep     | 720000       | 82            |
| 5          | Lakshmi    | 500000       | 55            |

---

## Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Seaborn
* Scikit-Learn

---

## Project Structure

Market_Customer_Segmentation/

├── data/

│ └── customers.csv

├── src/

│ ├── data_preprocessing.py

│ ├── clustering.py

│ ├── pca_visualization.py

│ └── customer_profiles.py

├── outputs/

│ ├── elbow_method.png

│ ├── clusters.png

│ ├── pca_clusters.png

│ └── customer_segments.csv

├── main.py

├── requirements.txt

└── README.md

---

## Installation

### Clone the Project

```bash
git clone <repository-url>
cd Market_Customer_Segmentation
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Running the Project

Execute:

```bash
python main.py
```

---

## Output Files

### 1. Elbow Method Graph

* Determines the optimal number of clusters.
* Saved as:

```text
outputs/elbow_method.png
```

### 2. Customer Clusters

* Visualizes customer groups formed by K-Means.

```text
outputs/clusters.png
```

### 3. PCA Visualization

* Reduces dimensions and displays clusters in 2D.

```text
outputs/pca_clusters.png
```

### 4. Customer Segments Dataset

* Contains cluster assignments for every customer.

```text
outputs/customer_segments.csv
```

---

## Machine Learning Workflow

### Step 1: Data Collection

Load customer dataset.

### Step 2: Data Preprocessing

* Handle missing values
* Select features
* Standardize data

### Step 3: Clustering

Apply K-Means Clustering to group customers.

### Step 4: Cluster Evaluation

Use Elbow Method to determine optimal K value.

### Step 5: Visualization

Generate cluster plots and PCA visualizations.

### Step 6: Business Insights

Analyze each customer segment and derive marketing recommendations.

---

## Business Applications

* Personalized Marketing
* Customer Retention
* Loyalty Programs
* Product Recommendations
* Sales Forecasting

---

## Learning Outcomes

Through this project, you will learn:

* Customer Segmentation
* Data Analysis using Pandas
* Machine Learning with Scikit-Learn
* K-Means Clustering
* PCA Dimensionality Reduction
* Data Visualization
* Business Intelligence Techniques

---

## Future Enhancements

* Flask Web Dashboard
* Interactive Charts
* Real-Time Customer Analysis
* Advanced RFM Analysis
* Predictive Customer Behavior Modeling

---

## Author

Jairam Kurapati

B.Tech – Artificial Intelligence & Machine Learning (AIML)

Machine Learning Project – Customer Segmentation Analysis
