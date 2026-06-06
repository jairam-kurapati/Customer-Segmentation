# Customer Segmentation Using Machine Learning

## Project Description

Customer Segmentation is a Machine Learning project that groups customers based on their purchasing behavior, annual income, age, and spending patterns. The project uses clustering algorithms to identify similar customer groups, helping businesses improve marketing strategies, customer retention, and personalized recommendations.

This project implements the K-Means Clustering algorithm to divide customers into meaningful segments without requiring labeled data.

---

## Objectives

- Analyze customer behavior and purchasing patterns.
- Group customers into distinct segments.
- Identify high-value and low-value customers.
- Support targeted marketing campaigns.
- Improve business decision-making through data analysis.

---

## Features

- Customer data preprocessing.
- K-Means clustering implementation.
- Elbow Method for optimal cluster selection.
- Customer segment visualization.
- Cluster analysis and interpretation.
- Simple and beginner-friendly code structure.

---

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-Learn

---

## Project Structure

CustomerSegmentation/

├── data/

│   └── customers.csv

├── models/

│   └── kmeans_model.pkl

├── src/

│   ├── train.py

│   ├── predict.py

│   └── visualization.py

├── outputs/

│   ├── elbow_plot.png

│   └── customer_clusters.png

├── requirements.txt

└── README.md

---

## Dataset Information

The dataset contains customer details such as:

| Feature | Description |
|----------|-------------|
| CustomerID | Unique customer identifier |
| Gender | Male or Female |
| Age | Customer age |
| Annual Income | Income in thousands |
| Spending Score | Spending behavior score |

### Sample Dataset

CustomerID,Gender,Age,AnnualIncome,SpendingScore

1,Male,19,15,39

2,Male,21,15,81

3,Female,20,16,6

4,Female,23,16,77

5,Female,31,17,40

---

## Machine Learning Algorithm

### K-Means Clustering

K-Means is an unsupervised Machine Learning algorithm used to group similar data points into clusters.

### Steps

1. Select the number of clusters (K).
2. Initialize cluster centroids.
3. Assign customers to the nearest centroid.
4. Update centroid positions.
5. Repeat until convergence.

---

## Finding Optimal Number of Clusters

The Elbow Method is used to determine the best value of K.

The point where the WCSS (Within Cluster Sum of Squares) starts decreasing slowly is chosen as the optimal number of clusters.

---

## Installation

### Clone Repository

```bash
git clone https://github.com/your-username/customer-segmentation.git

cd customer-segmentation
