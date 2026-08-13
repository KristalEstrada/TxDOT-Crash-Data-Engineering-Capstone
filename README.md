# TxDOT Crash Data Engineering Capstone

## Project Overview

This project analyzes 2025 reported traffic crash records from the Texas Department of Transportation (TxDOT) Crash Records Information System (CRIS) for Dallas County and Ellis County, Texas.

The goal of the project is to build an end-to-end data engineering pipeline that acquires, combines, cleans, validates, transforms, analyzes, and visualizes real-world transportation data.

The analysis focuses on identifying temporal patterns, crash severity, weather and roadway conditions, geographic concentrations, high-frequency intersections, and other factors associated with reported crashes.

---

## Project Objectives

The main objectives of this project are to:

- Build a reproducible Python-based data pipeline
- Combine multiple TxDOT CRIS CSV files
- Filter the dataset to Dallas and Ellis Counties
- Clean and validate crash records
- Decode TxDOT categorical lookup values
- Engineer useful analytical features
- Create an analysis-ready dataset
- Identify crash patterns and hotspot locations
- Generate professional visualizations
- Document findings in a Technical Design Report

---

## Data Source

The data was obtained from the Texas Department of Transportation Crash Records Information System (CRIS).

The raw files contain 2025 reported crash records and supporting TxDOT lookup tables.

The pipeline combines the required CSV files and filters the records to:

- Dallas County
- Ellis County

The final analysis-ready dataset contains 53,086 reported crash records.

---

## Technologies Used

- Python
- pandas
- Matplotlib
- GeoPandas
- Contextily
- CSV data files
- Visual Studio Code

---

## Project Structure


TX_Crash_Project/
│
├── data_raw/
│   └── Raw TxDOT CRIS CSV and lookup files
│
├── data_clean/
│   └── tx_crashes_dallas_ellis_2025_clean.csv
│
├── outputs/
│   ├── figures/
│   ├── condition_risk_summary.csv
│   ├── top20_dallas_intersections.csv
│   └── top20_ellis_intersections.csv
│
├── src/
│   ├── crash_analysis.py
│   └── visualizations.py
│
├── README.md
└── requirements.txt


Data Pipeline

The project follows the following pipeline:

Acquire raw TxDOT CRIS crash and lookup files
Load and combine CSV files using Python and pandas
Filter records to Dallas and Ellis Counties
Select relevant analytical fields
Clean and validate the data
Decode TxDOT categorical lookup IDs
Engineer analytical features
Export the final analysis-ready CSV
Perform exploratory and hotspot analysis
Generate charts, maps, and supporting output files
Document findings in the Technical Design Report
Data Cleaning and Transformation

Several data engineering techniques were applied, including:

Filtering records by county
Selecting relevant fields
Checking duplicate Crash IDs
Evaluating missing values
Parsing crash dates and times
Validating coordinate and numeric ranges
Decoding TxDOT lookup IDs into readable categories
Preserving records with missing geographic coordinates when other useful data was available
Creating new analytical features such as:
Crash month
Crash hour
Weekday or weekend
Time of day
Readable crash severity
Weather and surface conditions
Roadway and traffic-control categories
Key Analyses

The project examines several crash patterns, including:

Monthly crash patterns
Day-of-week patterns
Hourly crash patterns
Weather and road surface conditions
Crash severity and injury outcomes
Geographic crash distribution
Intersection versus non-intersection crashes
Top reported crash intersections
Red Oak intersection hotspots
Construction-zone crash patterns
Category-based injury and severity risk
Key Findings

Some notable findings include:

Dallas County contained substantially more reported crashes than Ellis County, requiring normalized percentages for pattern analysis.
Friday had a high share of reported crashes in both counties.
Afternoon periods showed high crash activity.
A major crash spike occurred on November 20, 2025, when many crashes were associated with rain and wet roadway conditions.
Several high-frequency Ellis County intersections were concentrated in Red Oak.
Construction-zone crashes represented a larger share of crashes at the highest-frequency Red Oak intersections than across Red Oak overall.
Certain collision types, including opposite-direction straight-versus-left-turn crashes, showed elevated injury rates.
Data Limitations

The TxDOT CRIS dataset represents reported crashes and may not include crashes that were never reported or entered into the state crash reporting system.

Some records were missing latitude and longitude coordinates. These records were retained for non-spatial analysis rather than assigning estimated coordinates that could introduce inaccurate geographic information.

The analysis identifies associations and patterns within the crash records but does not establish that individual roadway, weather, construction, or traffic conditions caused a crash.

Core Data Engineering Concepts Demonstrated

This project demonstrates several concepts covered in the course:

ETL and data pipeline design
Data cleaning and missing-data handling
Data transformation and feature engineering
Categorical lookup mapping and decoding
Data validation and quality assurance
Data aggregation and normalization
Exploratory data analysis
Reproducible data processing
Running the Project

Run the primary analysis pipeline from the main project folder:

python3 src/crash_analysis.py

Then generate the visualizations:

python3 src/visualizations.py

Generated files are saved in the outputs directory.

Final Deliverables

The final project includes:

Functional Python data pipeline
Analysis-ready cleaned CSV
Supporting analysis CSV files
Charts and geographic visualizations
Pipeline architecture diagram
Technical Design Report in PDF format
Author

Kristal Estrada

Data Analytics and Methods
Data Engineering Capstone
2026