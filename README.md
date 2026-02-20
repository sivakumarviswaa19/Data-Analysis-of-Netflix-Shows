# Netflix Content Strategy Analysis

## 📌 Project Overview

This project analyzes Netflix's content library to identify trends in content growth, genre dominance, country contributions, and strategic shifts over time.

The main objective is to explore whether Netflix shifted focus toward TV Shows after 2016 and understand overall content expansion patterns.

---

## 📂 Dataset

Dataset used:
Netflix Movies and TV Shows dataset from Kaggle.

Columns include:
- Title
- Type (Movie / TV Show)
- Country
- Date Added
- Release Year
- Rating
- Duration
- Genre

---

## 🧹 Data Cleaning Steps

- Removed rows with missing `date_added`
- Converted `date_added` to datetime format
- Extracted `year_added` and `month_added`
- Converted duration values into numeric format
- Split and exploded multi-value columns like `country` and `listed_in`

---

## 📊 Key Analyses Performed

### 1️⃣ Post-2016 Growth
Content additions significantly increased after 2016, indicating aggressive expansion of Netflix's catalog.

### 2️⃣ Movies vs TV Shows Trend
TV Shows show accelerated growth after 2016, suggesting a strategic shift toward episodic content.

### 3️⃣ Country Dominance
The United States dominates content production, but other countries show increasing contribution over time.

### 4️⃣ Genre Dominance
Certain genres such as International Movies and Dramas appear frequently, reflecting audience demand.

### 5️⃣ Rating Distribution
TV-MA and mature ratings are common, indicating strong focus on adult-oriented content.

---

## 📈 Visualizations Included

- Movies vs TV Shows per Year (Line Plot)
- Content Added per Year (Bar Chart)
- Top 10 Genres (Horizontal Bar Chart)
- Top 10 Countries (Bar Chart)
- Rating Distribution (Bar Chart)

---

## 🧠 Key Insights

- Netflix experienced rapid content growth after 2016.
- TV Shows expanded faster than Movies post-2016.
- The content library remains US-dominant but increasingly international.
- Mature content ratings are highly prevalent.
- Netflix appears to invest heavily in episodic formats for audience retention.

---

## 🛠 Tools Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn

---

## 📌 Future Improvements

- Calculate percentage share trends over time
- Analyze international growth more deeply
- Add predictive modeling for content type
- Perform sentiment analysis on descriptions

---

## 👤 Author

Sivakumar Viswaa ✌️
