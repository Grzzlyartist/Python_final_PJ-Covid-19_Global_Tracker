# 🌍 COVID-19 Global Data Tracker

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Pandas](https://img.shields.io/badge/Pandas-1.5%2B-orange)
![Matplotlib](https://img.shields.io/badge/Matplotlib-3.7%2B-green)
![License](https://img.shields.io/badge/License-MIT-yellow)

A comprehensive data analysis project that tracks and visualizes global COVID-19 trends, cases, deaths, and vaccination rates across multiple countries.

## 📊 Project Overview

This project analyzes COVID-19 data from **Our World in Data** to provide insights into:

- 📈 **Time trends** of cases and deaths
- 🌍 **Country comparisons** and regional analysis
- 💉 **Vaccination rollout** progress
- 📉 **Death rate** patterns and anomalies
- 🗺️ **Global distribution** through interactive maps

## 🚀 Features

### 🔍 Data Analysis

- **Automated data collection** from reliable sources
- **Data cleaning** and preprocessing
- **Exploratory Data Analysis (EDA)** with statistical insights
- **Time series analysis** of pandemic waves

### 📊 Visualizations

- **Line charts** for temporal trends
- **Bar charts** for country comparisons
- **Choropleth maps** for global distribution
- **Interactive HTML reports**

### 📋 Key Metrics Tracked

- `total_cases` & `new_cases` 📈
- `total_deaths` & `new_deaths` ⚰️
- `vaccination_rate` 💉
- `death_rate` 📉
- `reproduction_rate` 🔄
- `stringency_index` 🚧
- `hospitalizations` 🏥

## 🛠️ Installation & Setup

### Prerequisites

- Python 3.8+
- pip (Python package manager)

### 1. Clone the Repository

```bash
git clone https://github.com/Grzzlyartist/Python_final_PJ-Covid-19_Global_Tracker.git
cd covid-19-tracker
2. Create Virtual Environment
bash
# Windows
python -m venv covid-env
covid-env\Scripts\activate

# macOS/Linux
python -m venv covid-env
source covid-env/bin/activate
3. Install Dependencies
bash
pip install -r requirements.txt
4. Run the Analysis
bash
python covid_analysis.py
📁 Project Structure
text
covid-19-tracker/
├── 📄 covid_analysis.py          # Main analysis script
├── 📄 requirements.txt           # Python dependencies
├── 📄 README.md                  # Project documentation
├── 📂 data/                      # Data storage
│   ├── owid-covid-data.csv       # Raw dataset
│   ├── cleaned_covid_data.csv    # Processed data
│   └── final_analysis_summary.csv # Summary statistics
└── 📂 visuals/                   # Generated visualizations
    ├── total_cases_over_time.png
    ├── total_deaths_over_time.png
    ├── death_rate_over_time.png
    ├── daily_new_cases_comparison.png
    ├── top_countries_cases.png
    ├── global_cases_choropleth.html
    └── key_insights.txt
🎯 Usage
Basic Analysis
bash
# Run complete analysis pipeline
python covid_analysis.py
Customize Countries
Edit the countries list in covid_analysis.py:

python
countries = ['United States', 'India', 'Brazil', 'United Kingdom',
             'Germany', 'Malawi', 'Kenya', 'South Africa', 'Australia']
Generate Specific Visualizations
The script automatically creates:

📈 Time series plots for cases and deaths

📊 Comparative charts between countries

🌍 Interactive world maps

📋 Statistical summaries

📊 Sample Insights
🔥 Key Findings
🇺🇸 United States had the highest total cases but 🇮🇳 India experienced the most intense wave

💉 Vaccination rates varied dramatically between developed and developing nations

📉 Death rates showed significant correlation with healthcare infrastructure

🌊 Pandemic waves occurred at different times across regions

📈 Example Output
text
Total Cases Across Analyzed Countries: 250,456,789
Total Deaths Across Analyzed Countries: 3,456,123
Average Death Rate: 1.38%

TOP COUNTRIES BY CASES:
1. United States: 85,234,567 cases
2. India: 78,456,123 cases
3. Brazil: 45,678,901 cases
🛠️ Technologies Used
🐍 Python - Core programming language

🐼 Pandas - Data manipulation and analysis

📊 Matplotlib - Static visualizations

🎨 Seaborn - Enhanced statistical graphics

🌍 Plotly - Interactive maps and charts

📅 NumPy - Numerical computing

🤝 Contributing
We welcome contributions! Please feel free to:

🍴 Fork the project

🌿 Create your feature branch (git checkout -b feature/AmazingFeature)

💾 Commit your changes (git commit -m 'Add some AmazingFeature')

📤 Push to the branch (git push origin feature/AmazingFeature)

🔀 Open a Pull Request

📝 License
This project is licensed under the MIT License - see the LICENSE file for details.

🙏 Acknowledgments
📊 Our World in Data for providing comprehensive COVID-19 datasets

🏫 Johns Hopkins University for initial data collection efforts

🐍 Python community for excellent data science libraries

📞 Support
If you have any questions or need help:

📋 Check the Issues page

📧 Email: your-email@example.com

💬 Create a new discussion in GitHub

🔄 Update Frequency
The analysis can be run daily to get the latest data. The script automatically downloads the most recent dataset from Our World in Data.

⭐ If you find this project useful, please give it a star on GitHub!

Last updated: December 2023
Data source: Our World in Data COVID-19 Dataset
```


