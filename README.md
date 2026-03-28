# 🏅 120 Years of Olympic Games: A Data-Driven Analysis

An analytical deep-dive into 120 years of modern Olympic history (1896–2016), examining participation trends, gender equity, country performance, and the relationship between athlete characteristics and medal outcomes.

**Dataset:** 271,116 athlete-event records across 66 sports, 765 events, and 230 countries.

---

## The Question

The modern Olympics have transformed enormously since Athens 1896. But what do the numbers actually reveal? Beyond the medal ceremonies and national anthems, I wanted to understand:

- How has participation evolved — and how close are we to true gender parity?
- Which countries dominate, and why?
- Does experience (more events) actually translate to more medals?
- Can physical attributes like height predict success in a sport like swimming?

## Key Findings

### 1. Gender Parity Is Real — But It Took 120 Years

Female participation went from **1.9% in 1900** to **45% in 2016**. The most dramatic acceleration happened after the 1980s, and the Paris 2024 Olympics finally achieved full gender parity. The data also reveals three distinct dips in male participation — each tied to a specific geopolitical event (the Great Depression in 1932, the Hungary/Suez boycott in 1956, and the Moscow boycott in 1980).

![Gender Participation](visuals/02_gender_participation_summer.png)

### 2. The U.S. Dominance Is Staggering

The United States leads participation in both Summer and Winter Games and holds more than **double** the medal count of any other country. Canada stands out as the most balanced nation between Summer and Winter medals. Australia, despite being a Summer powerhouse, has won only ~1% of its medals in Winter events.

![Medal Counts](visuals/04_medals_by_country_season.png)

### 3. More Events = More Medals (But It's Not Linear)

Regression analysis shows a positive relationship between total events participated and medals won — with each additional event contributing **0.13 medals** in Summer and **0.11 medals** in Winter. Athletes like Michael Phelps (28 medals) and Takashi Ono (13 medals) demonstrate how experience compounds over multiple Olympic cycles.

![Regression](visuals/05_events_vs_medals_regression.png)

### 4. Height Helps in Swimming — But Only a Little

A regression on 19,150 Olympic swimmers shows height has a **statistically significant but tiny** effect on medal success (R² = 0.0088). Michael Phelps at 193cm is taller than 91% of Olympic swimmers, but height explains less than 1% of the variation. The other 99% is skill, training, and technique.

![Height Analysis](visuals/07_height_vs_swimming.png)

### 5. The Greatest Olympians Are Dominated by Two Sports

Of the 209 medals earned by the top 15 Olympians, **40% came from gymnastics** and **36% from swimming**. Phelps leads with 28 medals (82% gold), while Paavo Nurmi holds the highest gold ratio at 75%.

![Greatest Olympians](visuals/06_greatest_olympians.png)

## Project Structure

```
olympic-analysis/
├── data/
│   ├── athlete_events.csv              # Main dataset (271K rows)
│   ├── athlete_events_data_dictionary.csv
│   ├── country_definitions.csv          # NOC-to-country mapping
│   └── country_definitions_data_dictionary.csv
├── notebooks/
│   └── olympic_analysis.py             # Full analysis script (Python)
├── visuals/
│   ├── 01_events_growth_summer.png
│   ├── 02_gender_participation_summer.png
│   ├── 03_top_countries_participation.png
│   ├── 04_medals_by_country_season.png
│   ├── 05_events_vs_medals_regression.png
│   ├── 06_greatest_olympians.png
│   └── 07_height_vs_swimming.png
├── reports/
│   └── Final_Report.pdf                # Original academic report
└── README.md
```

## Tools & Methods

- **Python** (pandas, NumPy, matplotlib, seaborn, SciPy)
- **Statistical methods:** Linear regression, descriptive statistics, trend analysis
- **Data source:** [Maven Analytics](https://app.mavenanalytics.io/datasets)

## How to Run

```bash
git clone https://github.com/yourusername/olympic-analysis.git
cd olympic-analysis/notebooks
pip install pandas matplotlib seaborn scipy
python olympic_analysis.py
```

Visualizations will be saved to the `visuals/` folder.

## Context

This project originated as a team analysis for QM 716 (Quantitative Methods) at Boston University's Questrom School of Business. The original analysis was conducted in Excel. I rebuilt it in Python to make it reproducible, version-controlled, and portfolio-ready — and to push my own technical skills further.

## Author

**Michael Antony**

---

*Data covers the modern Olympic Games from 1896 (Athens) to 2016 (Rio de Janeiro). Dataset contains 271,116 athlete-event observations across 15 variables.*
