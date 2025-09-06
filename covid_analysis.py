# COVID-19 Global Data Tracker - Complete Analysis Script
# Save this as covid_analysis.py and run in VS Code

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
from datetime import datetime
import os


# Create directories for outputs
os.makedirs('data', exist_ok=True)
os.makedirs('visuals', exist_ok=True)

# Set up visualization style
plt.style.use('default')
sns.set_palette("husl")
plt.rcParams['figure.figsize'] = [12, 8]
plt.rcParams['font.size'] = 12

print("🚀 COVID-19 Global Data Tracker - Starting Analysis...")
print("=" * 60)

# -------------------------------------------------------------------
# STEP 1: DATA COLLECTION
# -------------------------------------------------------------------
print("\n1️⃣ DATA COLLECTION")
print("-" * 30)

def download_covid_data():
    """Download and load COVID-19 data"""
    try:
        path = ("url")
        df = pd.read_csv(path)
        
        # Save raw data
        df.to_csv('data/owid-covid-data.csv', index=False)
        print("✅ Data downloaded and saved successfully!")
        print(f"Dataset shape: {df.shape}")
        return df
        
    except Exception as e:
        print(f"❌ Error downloading data: {e}")
        # Load from local if available
        try:
            df = pd.read_csv('data/owid-covid-data.csv')
            print("✅ Loaded data from local file")
            return df
        except:
            print("❌ No local data available. Please check internet connection.")
            return None

# Download or load data
df = download_covid_data()

if df is None:
    exit()

# -------------------------------------------------------------------
# STEP 2: DATA EXPLORATION
# -------------------------------------------------------------------
print("\n2️⃣ DATA EXPLORATION")
print("-" * 30)

def explore_data(df):
    """Explore dataset structure and basic statistics"""
    print(f"Dataset shape: {df.shape}")
    print(f"\nColumns: {df.columns.tolist()}")
    print(f"\nData types:\n{df.dtypes}")
    
    # Check date range
    df['date'] = pd.to_datetime(df['date'])
    print(f"\nDate range: {df['date'].min()} to {df['date'].max()}")
    
    # Check unique locations
    print(f"\nUnique locations: {df['location'].nunique()}")
    print(f"Sample locations: {df['location'].unique()[:10]}")
    
    # Missing values analysis
    print("\nMissing values in key columns:")
    key_columns = ['total_cases', 'new_cases', 'total_deaths', 'new_deaths']
    missing_data = df[key_columns].isnull().mean() * 100
    print(missing_data.round(2))
    
    return df

df = explore_data(df)

# -------------------------------------------------------------------
# STEP 3: DATA CLEANING
# -------------------------------------------------------------------
print("\n3️⃣ DATA CLEANING")
print("-" * 30)

def clean_data(df):
    """Clean and prepare data for analysis"""
    # Select countries of interest
    countries = ['United States', 'India', 'Brazil', 'United Kingdom', 'Germany', 'Malawi', 'Kenya', 'South Africa']
    filtered_df = df[df['location'].isin(countries)].copy()
    
    print(f"Filtered to {len(countries)} countries: {countries}")
    print(f"Filtered dataset shape: {filtered_df.shape}")
    
    additional_metrics = ['reproduction_rate', 'icu_patients', 'hosp_patients', 'tests_per_case', 'stringency_index']
    for col in additional_metrics:
        if col in filtered_df.columns:
            # Fill missing values appropriately
            if col in ['reproduction_rate', 'stringency_index']:
                filtered_df[col] = filtered_df[col].fillna(0)  # Fill with 0 for indices
            else:
                filtered_df[col] = filtered_df[col].fillna(0)  # Fill with 0 for patient counts
    
    # Handle missing values
    numeric_cols = ['total_cases', 'new_cases', 'total_deaths', 'new_deaths']
    for col in numeric_cols:
        # Forward fill for cumulative data, 0 for daily data
        if col.startswith('total'):
            filtered_df[col] = filtered_df.groupby('location')[col].ffill()
        else:
            filtered_df[col] = filtered_df[col].fillna(0)
    
    # Create derived metrics
    filtered_df['death_rate'] = (filtered_df['total_deaths'] / filtered_df['total_cases'] * 100).replace([np.inf, -np.inf], np.nan)
    filtered_df['death_rate'] = filtered_df['death_rate'].fillna(0)
    
    # Calculate per capita metrics if population data available
    if 'population' in filtered_df.columns:
        filtered_df['cases_per_million'] = (filtered_df['total_cases'] / filtered_df['population']) * 1e6
        filtered_df['deaths_per_million'] = (filtered_df['total_deaths'] / filtered_df['population']) * 1e6
    
    # Sort data
    filtered_df = filtered_df.sort_values(['location', 'date'])
    
    # Save cleaned data
    filtered_df.to_csv('data/cleaned_covid_data.csv', index=False)
    print("✅ Data cleaned and saved successfully!")
    
    return filtered_df

cleaned_df = clean_data(df)

# -------------------------------------------------------------------
# STEP 4: EXPLORATORY DATA ANALYSIS (EDA)
# -------------------------------------------------------------------
print("\n4️⃣ EXPLORATORY DATA ANALYSIS")
print("-" * 30)

def perform_eda(df):
    """Perform exploratory data analysis and create visualizations"""
    
    # 4.1 Total Cases Over Time
    plt.figure(figsize=(14, 8))
    for country in df['location'].unique():
        country_data = df[df['location'] == country]
        plt.plot(country_data['date'], country_data['total_cases'], label=country, linewidth=2)
    
    plt.title('Total COVID-19 Cases Over Time', fontsize=16, fontweight='bold')
    plt.xlabel('Date')
    plt.ylabel('Total Cases')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('visuals/total_cases_over_time.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    # 4.2 Total Deaths Over Time
    plt.figure(figsize=(14, 8))
    for country in df['location'].unique():
        country_data = df[df['location'] == country]
        plt.plot(country_data['date'], country_data['total_deaths'], label=country, linewidth=2)
    
    plt.title('Total COVID-19 Deaths Over Time', fontsize=16, fontweight='bold')
    plt.xlabel('Date')
    plt.ylabel('Total Deaths')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('visuals/total_deaths_over_time.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    # 4.3 Daily New Cases Comparison
    fig, axes = plt.subplots(4, 2, figsize=(16, 12))
    axes = axes.flatten()
    
    for i, country in enumerate(df['location'].unique()):
        country_data = df[df['location'] == country]
        axes[i].plot(country_data['date'], country_data['new_cases'], alpha=0.7)
        axes[i].set_title(f'{country} - Daily New Cases')
        axes[i].tick_params(axis='x', rotation=45)
        axes[i].grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.suptitle('Daily New COVID-19 Cases by Country', fontsize=16, fontweight='bold', y=1.02)
    plt.savefig('visuals/daily_new_cases_comparison.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    # 4.4 Death Rate Analysis
    plt.figure(figsize=(14, 8))
    for country in df['location'].unique():
        country_data = df[df['location'] == country]
        # Use rolling average for smoother visualization
        country_data['death_rate_smooth'] = country_data['death_rate'].rolling(window=14).mean()
        plt.plot(country_data['date'], country_data['death_rate_smooth'], label=country, linewidth=2)
    
    plt.title('COVID-19 Death Rate Over Time (14-day moving average)', fontsize=16, fontweight='bold')
    plt.xlabel('Date')
    plt.ylabel('Death Rate (%)')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('visuals/death_rate_over_time.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    # 4.5 Latest Statistics Bar Chart
    latest_date = df['date'].max()
    latest_data = df[df['date'] == latest_date]
    
    plt.figure(figsize=(12, 8))
    bars = plt.bar(latest_data['location'], latest_data['total_cases'], alpha=0.7)
    plt.title(f'Total COVID-19 Cases by Country (as of {latest_date.strftime("%Y-%m-%d")})', 
              fontsize=16, fontweight='bold')
    plt.xlabel('Country')
    plt.ylabel('Total Cases')
    plt.xticks(rotation=45)
    plt.grid(True, alpha=0.3, axis='y')
    
    # 4.6 ADDITIONAL METRICS: Reproduction Rate Over Time
    if 'reproduction_rate' in df.columns:
        plt.figure(figsize=(14, 8))
        for country in df['location'].unique():
            country_data = df[df['location'] == country]
            # Use rolling average for smoother visualization
            country_data['reproduction_smooth'] = country_data['reproduction_rate'].rolling(window=7).mean()
            plt.plot(country_data['date'], country_data['reproduction_smooth'], label=country, linewidth=2)
        
        plt.title('COVID-19 Reproduction Rate Over Time (7-day moving average)', fontsize=16, fontweight='bold')
        plt.xlabel('Date')
        plt.ylabel('Reproduction Rate (R)')
        plt.legend()
        plt.grid(True, alpha=0.3)
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.savefig('visuals/reproduction_rate_over_time.png', dpi=300, bbox_inches='tight')
        plt.show()
    
    # 4.7 ADDITIONAL METRICS: Hospitalization Data
    if 'hosp_patients' in df.columns:
        plt.figure(figsize=(14, 8))
        for country in df['location'].unique():
            country_data = df[df['location'] == country]
            if country_data['hosp_patients'].notnull().any():
                plt.plot(country_data['date'], country_data['hosp_patients'], label=country, linewidth=2)
        
        plt.title('COVID-19 Hospital Patients Over Time', fontsize=16, fontweight='bold')
        plt.xlabel('Date')
        plt.ylabel('Hospital Patients')
        plt.legend()
        plt.grid(True, alpha=0.3)
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.savefig('visuals/hospital_patients_over_time.png', dpi=300, bbox_inches='tight')
        plt.show()
    
    # 4.8 ADDITIONAL METRICS: Stringency Index Comparison
    if 'stringency_index' in df.columns:
        latest_date = df['date'].max()
        latest_data = df[df['date'] == latest_date]
        
        plt.figure(figsize=(12, 8))
        bars = plt.bar(latest_data['location'], latest_data['stringency_index'], alpha=0.7)
        plt.title(f'Stringency Index by Country (as of {latest_date.strftime("%Y-%m-%d")})', 
                 fontsize=16, fontweight='bold')
        plt.xlabel('Country')
        plt.ylabel('Stringency Index (0-100)')
        plt.xticks(rotation=45)
        plt.grid(True, alpha=0.3, axis='y')
        
        # Add value labels on bars
        for bar in bars:
            height = bar.get_height()
            plt.text(bar.get_x() + bar.get_width()/2., height,
                    f'{height:.1f}', ha='center', va='bottom', fontsize=10)
        
        plt.tight_layout()
        plt.savefig('visuals/stringency_index_comparison.png', dpi=300, bbox_inches='tight')
        plt.show()

    # Add value labels on bars
    for bar in bars:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2., height,
                f'{height:,.0f}', ha='center', va='bottom', fontsize=10)
    
    plt.tight_layout()
    plt.savefig('visuals/top_countries_cases.png', dpi=300, bbox_inches='tight')
    plt.show()

perform_eda(cleaned_df)

# -------------------------------------------------------------------
# STEP 5: CHOROPLETH MAP (Optional)
# -------------------------------------------------------------------
print("\n5️⃣ CHOROPLETH MAP VISUALIZATION")
print("-" * 30)

def create_choropleth_map():
    """Create interactive choropleth map"""
    try:
        # Get latest global data
        latest_date = df['date'].max()
        latest_global = df[df['date'] == latest_date].copy()
        
        # Calculate metrics
        latest_global['cases_per_million'] = (latest_global['total_cases'] / latest_global['population']) * 1e6
        latest_global['cases_per_million'] = latest_global['cases_per_million'].fillna(0)
        
        # Create choropleth map
        fig = px.choropleth(latest_global,
                           locations="iso_code",
                           color="cases_per_million",
                           hover_name="location",
                           hover_data={'total_cases': True, 'cases_per_million': True},
                           color_continuous_scale="YlOrRd",
                           title=f"COVID-19 Cases per Million (as of {latest_date.strftime('%Y-%m-%d')})")
        
        fig.write_html("visuals/global_cases_choropleth.html")
        print("✅ Choropleth map saved as HTML file")
        
    except Exception as e:
        print(f"❌ Error creating choropleth map: {e}")

create_choropleth_map()

# -------------------------------------------------------------------
# STEP 6: INSIGHTS AND REPORTING
# -------------------------------------------------------------------
print("\n6️⃣ INSIGHTS AND REPORTING")
print("-" * 30)

def generate_insights(df):
    """Generate key insights and summary report"""
    
    latest_date = df['date'].max()
    latest_data = df[df['date'] == latest_date]
    
    print("📊 KEY INSIGHTS")
    print("=" * 40)
    
    # Insight 1: Total cases comparison
    total_cases = latest_data.set_index('location')['total_cases'].sort_values(ascending=False)
    print(f"\n1. TOTAL CASES LEADERS (as of {latest_date.strftime('%Y-%m-%d')}):")
    for i, (country, cases) in enumerate(total_cases.items(), 1):
        print(f"   {i}. {country}: {cases:,.0f} cases")
    
    # Insight 2: Death rate analysis
    death_rates = latest_data.set_index('location')['death_rate'].sort_values(ascending=False)
    print(f"\n2. DEATH RATE COMPARISON:")
    for i, (country, rate) in enumerate(death_rates.items(), 1):
        print(f"   {i}. {country}: {rate:.2f}%")
    
    # Insight 3: Growth analysis
    print(f"\n3. PEAK ANALYSIS:")
    for country in df['location'].unique():
        country_data = df[df['location'] == country]
        peak_cases = country_data['new_cases'].max()
        peak_date = country_data.loc[country_data['new_cases'].idxmax(), 'date']
        print(f"   {country}: Peak of {peak_cases:,.0f} cases on {peak_date.strftime('%Y-%m-%d')}")
    
    # Insight 4: Latest statistics
    print(f"\n4. LATEST STATISTICS SUMMARY:")
    summary = latest_data[['location', 'total_cases', 'total_deaths', 'death_rate']]
    print(summary.to_string(index=False))

    # Insight 5: ADDITIONAL METRICS - Reproduction Rate
    if 'reproduction_rate' in latest_data.columns:
        repro_rates = latest_data.set_index('location')['reproduction_rate'].sort_values(ascending=False)
        print(f"\n5. CURRENT REPRODUCTION RATES:")
        for i, (country, rate) in enumerate(repro_rates.items(), 1):
            if rate > 0:  # Only show countries with data
                status = "Above 1 (Growing)" if rate > 1 else "Below 1 (Declining)"
                print(f"   {i}. {country}: {rate:.2f} - {status}")
    
    # Insight 6: ADDITIONAL METRICS - Stringency Index
    if 'stringency_index' in latest_data.columns:
        stringency = latest_data.set_index('location')['stringency_index'].sort_values(ascending=False)
        print(f"\n6. CURRENT STRINGENCY MEASURES:")
        for i, (country, index) in enumerate(stringency.items(), 1):
            if index > 0:
                level = "High" if index > 50 else "Medium" if index > 25 else "Low"
                print(f"   {i}. {country}: {index:.1f}/100 - {level} restrictions")
    
    # Save insights to file
    with open('visuals/key_insights.txt', 'w') as f:
        f.write("COVID-19 ANALYSIS KEY INSIGHTS\n")
        f.write("=" * 40 + "\n")
        f.write(f"Report generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        
        f.write("TOTAL CASES LEADERS:\n")
        for i, (country, cases) in enumerate(total_cases.items(), 1):
            f.write(f"{i}. {country}: {cases:,.0f} cases\n")
        
        f.write("\nDEATH RATE COMPARISON:\n")
        for i, (country, rate) in enumerate(death_rates.items(), 1):
            f.write(f"{i}. {country}: {rate:.2f}%\n")
    
    print("✅ Key insights saved to 'visuals/key_insights.txt'")

generate_insights(cleaned_df)

# -------------------------------------------------------------------
# STEP 7: FINAL REPORT GENERATION
# -------------------------------------------------------------------
print("\n7️⃣ FINAL REPORT GENERATION")
print("-" * 30)

def create_final_report(df):
    """Create comprehensive final report"""
    
    # Create summary statistics WITH ADDITIONAL METRICS
    summary_columns = [
        'total_cases', 'total_deaths', 'death_rate', 'new_cases',
        'reproduction_rate', 'stringency_index', 'hosp_patients'
    ]
    
    # Only include columns that exist in the dataframe
    available_columns = [col for col in summary_columns if col in df.columns]
    
    summary_stats = df.groupby('location').agg({
        col: 'max' if col not in ['death_rate', 'reproduction_rate'] else 'mean'
        for col in available_columns
    }).round(2)
    
    # Save final data
    summary_stats.to_csv('data/final_analysis_summary.csv')

    # Create summary statistics
    summary_stats = df.groupby('location').agg({
        'total_cases': 'max',
        'total_deaths': 'max',
        'death_rate': 'mean',
        'new_cases': 'max'
    }).round(2)
    
    # Save final data
    summary_stats.to_csv('data/final_analysis_summary.csv')
    df.to_csv('data/final_cleaned_data.csv', index=False)
    
    print("✅ Final report data saved:")
    print("   - data/final_analysis_summary.csv")
    print("   - data/final_cleaned_data.csv")
    print("   - Multiple visualization files in 'visuals/' folder")
    
    # Print completion message
    print("\n" + "=" * 60)
    print("🎉 COVID-19 ANALYSIS COMPLETED SUCCESSFULLY!")
    print("=" * 60)
    print("\n📁 FILES GENERATED:")
    print("• data/owid-covid-data.csv - Raw dataset")
    print("• data/cleaned_covid_data.csv - Cleaned data")
    print("• data/final_analysis_summary.csv - Summary statistics")
    print("• visuals/*.png - Various analysis charts")
    print("• visuals/key_insights.txt - Key findings")
    print("• visuals/global_cases_choropleth.html - Interactive map")
    
    print(f"\n📊 COUNTERS ANALYZED: {len(df['location'].unique())}")
    print(f"📅 TIME PERIOD: {df['date'].min().strftime('%Y-%m-%d')} to {df['date'].max().strftime('%Y-%m-%d')}")
    print(f"⏰ ANALYSIS COMPLETED: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

create_final_report(cleaned_df)