<div align="center">

# 🎬 Netflix Data Analysis Dashboard

### Data Analysis and Visualizations of Netflix Content

**Developed by Kinza Arshad**

[![Kaggle](https://img.shields.io/badge/Kaggle-kinzaarhsad4646-20BEFF?logo=kaggle&logoColor=white)](https://www.kaggle.com/kinzaarhsad4646)
[![GitHub](https://img.shields.io/badge/GitHub-kinza--arshad46-181717?logo=github)](https://github.com/kinza-arshad46)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Kinza%20Arshad-0A66C2?logo=linkedin&logoColor=white)](https://www.linkedin.com/in/kinza-arshad-49a241373)
[![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io/)

</div>

---

## 🖼️ Project Preview

<div align="center">
  <img src="assets/dashboard-preview.png" alt="Netflix Data Analysis Dashboard Preview" width="100%">
</div>

---

## 📑 Table of Contents

- [Overview](#-overview)
- [Features](#-features)
- [Tech Stack](#️-tech-stack)
- [Project Structure](#-project-structure)
- [How It Works](#️-how-it-works)
- [Running Locally](#️-running-locally)
- [Dataset](#-dataset)
- [Future Improvements](#-future-improvements)
- [Author](#-author)

---

## 📌 Overview

**Netflix Data Analysis Dashboard** is an end-to-end data science project that turns a raw Netflix content dataset into an interactive, real-time analytics dashboard. It covers the complete workflow — from **data cleaning and exploratory data analysis (EDA)** in a Jupyter notebook to a fully deployed **Streamlit web application** with dynamic filters, KPI cards, and interactive charts.

The goal is to explore the trends, distributions, and patterns of movies and TV shows available on Netflix — content type split, top content-producing countries, growth over time, and maturity ratings — all viewable through a clean, filterable dashboard.

---

## 🚀 Features

| Feature | Description |
|---|---|
| 📊 **Dynamic KPI Cards** | Real-time counts for Total Titles, Movies, TV Shows, and unique Countries |
| 🥧 **Content Type Breakdown** | Interactive pie chart comparing Movies vs. TV Shows |
| 🌍 **Top Countries Analysis** | Bar chart ranking the top 10 content-producing countries |
| 📈 **Content Growth Trend** | Line chart showing content added to Netflix year over year |
| 🎟️ **Ratings Distribution** | Bar chart of content spread across maturity ratings |
| 🔍 **Sidebar Filters** | Filter the entire dashboard by country with a single dropdown |
| 🧹 **Full Data Cleaning Pipeline** | Missing values handled, duplicates checked, cleaned dataset exported |

---

## 🛠️ Tech Stack

<div align="center">

| Layer | Tools |
|---|---|
| **Language** | Python |
| **Data Manipulation** | pandas, NumPy |
| **Data Visualization** | Plotly Express |
| **Web Framework** | Streamlit |
| **Environment** | Jupyter Notebook (EDA & cleaning) |

</div>

---

## 📂 Project Structure

```
netflix-data-analysis/
│
├── assets/
│   └── dashboard-preview.png       # Dashboard preview image
├── analysis.ipynb                  # Jupyter notebook: EDA & data cleaning
├── app.py                          # Streamlit dashboard application
├── netflix_titles.csv              # Original raw dataset
├── netflix_titles_cleaned.csv      # Cleaned dataset used by the dashboard
├── requirement.txt                 # Required Python packages
├── .gitignore
└── README.md
```

---

## ⚙️ How It Works

### 1. Data Cleaning & EDA (`analysis.ipynb`)
The raw dataset is loaded and inspected for shape, data types, missing values, and duplicates. Missing values are then handled column by column:

```python
df["country"] = df["country"].fillna("unknown")
df["director"] = df["director"].fillna("Not Available")
df["cast"] = df["cast"].fillna("Not Available")
df["rating"] = df["rating"].fillna("Unknown")
df.dropna(subset=["date_added"], inplace=True)
df.dropna(subset=["duration"], inplace=True)
```

The cleaned dataset is then exported for use in the dashboard:

```python
df.to_csv("netflix_titles_cleaned.csv", index=False)
```

### 2. Interactive Dashboard (`app.py`)
The Streamlit app loads the cleaned dataset and renders:
- Four KPI metric cards (Total Titles, Movies, TV Shows, Countries)
- A country filter in the sidebar that updates every chart on selection
- A pie chart (Movie vs. TV Show split), a bar chart (top 10 countries), a line chart (content growth by year), and a bar chart (ratings distribution) — all built with Plotly Express

---

## ▶️ Running Locally

```bash
# 1. Clone the repository
git clone https://github.com/kinza-arshad46/Netflix-data-analyzer-dashboard.git
cd Netflix-data-analyzer-dashboard

# 2. Install dependencies
pip install -r requirement.txt

# 3. Launch the dashboard
streamlit run app.py
```

Then open the local URL shown in your terminal (typically `http://localhost:8501/`) to view the dashboard.

---

## 📈 Dataset

The project uses the **Netflix Titles** dataset (`netflix_titles.csv`), containing metadata for thousands of Movies and TV Shows available on Netflix — including title, director, cast, country, date added, release year, rating, duration, and genre listings.

<div align="center">

| Metric | Value |
|---|---|
| Total Titles | 8,794 |
| Movies | 6,128 |
| TV Shows | 2,666 |
| Countries Represented | 749 |

</div>

---

## 🔮 Future Improvements

- Add genre-based filtering and analysis (`listed_in` column)
- Add a search bar to look up specific titles
- Deploy the dashboard live (e.g., Streamlit Community Cloud)
- Add year-range and multi-country filter support
- Include cast/director-level insights (most frequent collaborators)

---

## 👩‍💻 Author

<div align="center">

**Kinza Arshad**
Data Science Student | Building in Public on Kaggle, GitHub & LinkedIn

[![GitHub](https://img.shields.io/badge/GitHub-kinza--arshad46-181717?logo=github)](https://github.com/kinza-arshad46)
[![Kaggle](https://img.shields.io/badge/Kaggle-kinzaarhsad4646-20BEFF?logo=kaggle&logoColor=white)](https://www.kaggle.com/kinzaarhsad4646)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Kinza%20Arshad-0A66C2?logo=linkedin&logoColor=white)](https://www.linkedin.com/in/kinza-arshad-49a241373)

⭐ If you found this project interesting, consider giving it a star on GitHub!

</div>
