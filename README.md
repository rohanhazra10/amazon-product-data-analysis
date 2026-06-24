# Amazon Product Data Analysis

## About Me

I am a B.Tech Computer Science (AI & ML) student with a strong interest in Data Science, Data Analytics, and Machine Learning. I enjoy working with data to discover patterns, generate insights, and solve real-world problems using analytical and machine learning techniques.

This project is part of my learning journey toward becoming a Data Scientist.

---

# Project Overview

This project performs Exploratory Data Analysis (EDA) on an Amazon product dataset using Python. The objective is to clean and preprocess the data, analyze product ratings, pricing patterns, discounts, and customer engagement, and extract meaningful insights through visualization.

The project follows a structured EDA workflow commonly used in Data Analytics and Data Science projects.

---

# Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Seaborn

---

# Dataset Description

The dataset contains information about Amazon products, including:

* Product Name
* Category
* Actual Price
* Discounted Price
* Discount Percentage
* Product Rating
* Rating Count
* Product Reviews

---

# Project Workflow

## 1. Data Loading

The dataset was loaded using Pandas and initially explored using:

* `head()`
* `tail()`
* `info()`
* `describe()`
* `isnull().sum()`

This helped in understanding the dataset structure, identifying missing values, and examining data types.

---

## 2. Data Cleaning & Preprocessing

### Missing Value Handling

The dataset was checked for missing values.

* Missing values in `rating_count` were identified and replaced using the median value.
* Missing values in `rating` were also handled using median imputation.

### Data Type Conversion

Several columns were originally stored as text and required conversion into numerical format.

Converted Columns:

* discounted_price
* actual_price
* discount_percentage
* rating
* rating_count

### Data Formatting

Special characters were removed before conversion:

* ₹ symbol from price columns
* % symbol from discount percentage
* Commas from numerical values

### Duplicate Check

The dataset was checked for duplicate records to ensure data quality.

---

# Exploratory Data Analysis

## Univariate Analysis

Univariate analysis focuses on understanding the distribution of individual variables.

### 1. Rating Distribution

**Purpose:**
To understand how customer ratings are distributed across products.

**What the graph shows:**

* Frequency of ratings.
* Most common rating ranges.
* Overall customer satisfaction.

**Observation:**
Most products have ratings above 4, indicating generally positive customer feedback.

---

### 2. Discounted Price Distribution

**Purpose:**
To analyze the distribution of product prices after discounts.

**What the graph shows:**

* Common discounted price ranges.
* Price concentration.
* Presence of expensive products.

**Observation:**
Most products fall within lower to medium price ranges, while a few products have significantly higher prices.

---

### 3. Actual Price Distribution

**Purpose:**
To examine original product prices before discounts.

**What the graph shows:**

* Product pricing structure.
* Distribution of premium and budget products.

**Observation:**
The distribution is positively skewed, indicating that a small number of premium products exist alongside many affordable products.

---

### 4. Rating Count Distribution

**Purpose:**
To analyze customer engagement.

**What the graph shows:**

* Number of ratings received by products.
* Popularity distribution.

**Observation:**
Most products have relatively few ratings, while a small number of products receive very high engagement.

---

## Bivariate Analysis

Bivariate analysis explores relationships between two variables.

### 1. Rating vs Discounted Price

**Purpose:**
To investigate whether pricing influences customer ratings.

**What the graph shows:**

* Relationship between discounted price and rating.

**Observation:**
No strong relationship is observed between discounted price and customer ratings.

---

### 2. Actual Price vs Discounted Price

**Purpose:**
To study how original prices relate to discounted prices.

**What the graph shows:**

* Relationship between actual and discounted product prices.

**Observation:**
A strong positive relationship exists because discounted prices are derived from actual prices.

---

### 3. Rating Count vs Rating

**Purpose:**
To examine the relationship between product popularity and customer satisfaction.

**What the graph shows:**

* Whether highly reviewed products tend to maintain high ratings.

**Observation:**
Many highly reviewed products continue to maintain ratings above 4, suggesting consistent customer satisfaction.

---

## Multivariate Analysis

### Correlation Heatmap

A correlation matrix was generated using:

* Rating
* Actual Price
* Discounted Price
* Discount Percentage
* Rating Count

### Purpose

To identify relationships among multiple numerical variables simultaneously.

### What the Heatmap Shows

* Positive correlations
* Negative correlations
* Strength of relationships between variables

### Key Observations

* Actual Price and Discounted Price show strong positive correlation.
* Rating has weak correlation with pricing variables.
* Discount Percentage has limited influence on customer ratings.
* Rating Count shows weak correlation with pricing-related features.

---

# Key Insights

* Most Amazon products have ratings above 4.
* Product prices are concentrated in lower and medium price ranges.
* A few premium products create noticeable price outliers.
* Actual Price and Discounted Price show a strong positive relationship.
* Customer ratings are largely independent of pricing and discount levels.
* A small percentage of products account for a significant share of customer engagement.

---

# Conclusion

This project demonstrates the complete Exploratory Data Analysis workflow using Python.

The dataset was cleaned, transformed, and analyzed using statistical techniques and visualizations. Through univariate, bivariate, and multivariate analysis, meaningful insights were extracted regarding product ratings, pricing behavior, discounts, and customer engagement.

The analysis revealed that most products receive positive ratings regardless of their pricing strategy. While actual and discounted prices are strongly related, customer ratings appear to be influenced by factors beyond price and discounts alone.

As an aspiring Data Scientist with a strong passion for Data Analytics and Machine Learning, this project provided valuable hands-on experience in data preprocessing, visualization, exploratory analysis, and data-driven decision making using Python.

---

# Repository Structure

```text
amazon-product-data-analysis/
│
├── amazon.csv
├── eda.py
├── README.md
├── images/
│   ├── univariate_analysis.png
│   ├── bivariate_analysis.png
│   └── correlation_heatmap.png
```

---

# Future Improvements

* Build interactive dashboards using Power BI or Tableau.
* Perform category-wise analysis.
* Apply statistical testing for deeper insights.
* Develop machine learning models for rating prediction.
* Create automated EDA reports using Python libraries.

---

# Author

**Rohan Hazra**

B.Tech CSE (AI & ML)

Aspiring Data Scientist | Passionate about Data Analytics & Machine Learning
