# 📊 Task 2: Exploratory Data Analysis (EDA)

## 🎯 Objective

The objective of this task is to explore and understand the dataset using statistical methods and visualizations.
EDA helps in identifying patterns, relationships, missing values, and anomalies in the data before applying machine learning models.

---

## 📁 Dataset

* Dataset used: Titanic Dataset
* File: `data.csv`

---

## 🛠 Tools & Libraries Used

* Python
* Pandas → Data manipulation and analysis
* Matplotlib → Data visualization
* Seaborn → Advanced visualization

---

## 🔍 Steps Performed

### 1. Data Loading

* Loaded dataset using `pandas.read_csv()`
* Displayed first few rows using `df.head()`

---

### 2. Data Understanding

* Used `df.info()` to check data types and structure
* Used `df.describe()` to get statistical summary
* Used `df.isnull().sum()` to identify missing values

---

### 3. Data Cleaning

* Filled missing values in **Age** column using mean
* Removed remaining missing values using `dropna()`

---

### 4. Data Visualization

#### 📊 Histogram

* Plotted histogram for **Age**
* File: `age_hist.png`
* Purpose: Understand distribution of age

#### 📦 Boxplot

* Created boxplot for **Age**
* File: `age_boxplot.png`
* Purpose: Detect outliers

#### 🔥 Heatmap

* Selected only numeric columns
* Created correlation heatmap
* File: `heatmap.png`
* Purpose: Understand relationships between features

---

## 📈 Observations

* Most passengers are in the age range of 20–40
* Some outliers are present in the Age column
* Correlation between most features is weak
* Passenger class and fare show some relationship

---

## 📂 Project Structure

```
Task2-EDA/
│── eda.py
│── data.csv
│── age_hist.png
│── age_boxplot.png
│── heatmap.png
│── README.md
```

---

## 🧠 What I Learned

* How to explore datasets using Pandas
* Handling missing values
* Creating visualizations using Matplotlib and Seaborn
* Interpreting data patterns and relationships

---

## 🚀 Conclusion

EDA helped in understanding the dataset clearly through visual and statistical analysis.
It is an essential step before building any machine learning model.

---

## 📌 Author

* Chetan Vamsi
