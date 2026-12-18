# 🎬 Movie Rating Analysis (1997–1998 )

An end-to-end data analytics project transforming raw user rating logs into an interactive **Power BI** dashboard. Using **Python** (`Pandas`) for data cleaning and normalization, this project models **99,684 ratings** across **1,663 movies** and **943 users** (Sep 1997 – Apr 1998) into a clean star schema.

🔗 **Live Links & Files:**
* **Interactive Dashboard:** [View on Power BI](https://app.powerbi.com/links/2jZnOOKKDB?ctid=a57f7d92-038e-4d4c-8265-7cd2beb33b34&pbi_source=linkShare)
* **Power BI Desktop File:** [Download `.pbix`](./dashboard/Movie_Rating_Analysis.pbix)
* **Data Cleaning Script:** [`scripts/clean_data.py`](./scripts/clean_data.py)
* **Cleaned Datasets:** [Browse `/data` folder](./data)

---

## 📊 Dashboard Preview

![Movie Rating Analysis Dashboard](./Dashboard_preview.png)

---

## 📦 Data Source & Cleaned Schema
* **Source:** [MovieLens 100K Dataset](https://grouplens.org/datasets/movielens/100k/) by **GroupLens Research**.
* **`Ratings.csv`**: 99,684 rows × 5 cols (`user_id`, `movie_id`, `rating`, `timestamp`, `rated_date`)
* **`Movies.csv`**: 1,663 rows × 5 cols (`movie_id`, `title`, `release_date`, `release_year`, `genres`)
* **`MovieGenres.csv`**: 2,862 rows × 2 cols (`movie_id`, `genre`) — normalized bridge table across 19 genres

---

## 💡 Key Insights
* **Overall Scale:** **99,684 ratings** from **943 unique users** across **1,663 movies** with an average rating of **3.53 / 5.0** (median **4.0**, std **1.13**).
* **Statistical Filtering:** Applied a **50-rating minimum threshold** in DAX to prevent low-sample bias on top-rated films.
* **Date Range:** Ratings span from **20 September 1997** to **22 April 1998**.

---

## 🏗️ Data Architecture & Star Schema

![Power BI Star Schema](./Data%20model.png)

### Python ETL (`/scripts`)
* **`clean_data.py`**: Converts Unix timestamps, validates rating bounds (`1–5`), extracts release years, removes duplicates/nulls, and unpivots genre flags into a normalized `MovieGenres` bridge table.

---

## 🛠️ Tech Stack
* **Data Cleaning & ETL:** Python (`Pandas`)
* **BI & Modeling:** Microsoft Power BI, DAX, Star Schema Design

---

## 👤 Author
**Aman Singh**  
*B.S. in Computer Science & Data Analytics — IIT Patna (CGPA: 9.74 / 10.0)*  
*Microsoft Certified: DP-600 | PL-300*  
[![GitHub](https://img.shields.io/badge/GitHub-AmansinghAI--iitp-181717?style=flat&logo=github)](https://github.com/AmansinghAI-iitp)
