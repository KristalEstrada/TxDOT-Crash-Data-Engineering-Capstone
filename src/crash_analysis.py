import pandas as pd
from pathlib import Path
# Set Project Folder 
project_folder = Path(__file__).resolve().parent.parent
raw_folder = project_folder / "data_raw"

# --------------------------------------------------
# Basic error handling
# --------------------------------------------------

if not raw_folder.exists():
    raise FileNotFoundError(
        f"Raw data folder not found: {raw_folder}"
    )

# Find raw files 
csv_files = list(raw_folder.glob("*.csv"))

if not csv_files:
    raise FileNotFoundError(
        "No CSV files were found in the data_raw folder."
    )

#Load 2025 files 

print("CSV files found:")
for file in csv_files:
    print(file.name)

crash_files = list(raw_folder.glob("*_crash_*.csv"))

if not crash_files:
    raise FileNotFoundError(
        "No TxDOT crash CSV files were found."
    )

print("\nCrash files found:")
for file in crash_files:
    print(file.name)
crash_dataframes = []

for file in crash_files:
    df = pd.read_csv(file, low_memory=False)
    crash_dataframes.append(df)

# combine 2025 date ranges 

crash_2025 = pd.concat(crash_dataframes, ignore_index=True)

# --------------------------------------------------
# Validate required source columns
# --------------------------------------------------

required_columns = [
    "Crash_ID",
    "Crash_Date",
    "Crash_Time",
    "Cnty_ID",
    "City_ID",
    "Latitude",
    "Longitude",
    "At_Intrsct_Fl"
]

missing_required_columns = [
    column
    for column in required_columns
    if column not in crash_2025.columns
]

if missing_required_columns:
    raise ValueError(
        "Required columns are missing from the crash data: "
        + ", ".join(missing_required_columns)
    )

print("\nCombined crash dataset:")
print("Rows:", len(crash_2025))
print("Columns:", len(crash_2025.columns))

print("\nCounty IDs in dataset:")
print(crash_2025["Cnty_ID"].value_counts().sort_index())

lookup_files = list(raw_folder.glob("*_lookup_*.csv"))

if not lookup_files:
    raise FileNotFoundError(
        "No TxDOT lookup CSV files were found."
    )

lookup_dataframes = []

for file in lookup_files:
    df = pd.read_csv(file, low_memory=False)
    lookup_dataframes.append(df)

lookup_2025 = pd.concat(lookup_dataframes, ignore_index=True)
#explore coulumns 

print("\nUnique lookup column names:")
print(sorted(lookup_2025["ColumnName"].dropna().unique()))

# Explore county distribution 

print("\nCounty lookup:")
print(
    lookup_2025[
        lookup_2025["ColumnName"] == "CNTY_ID"
    ].to_string(index=False)
)
# 254 counties in Texas  (note) filter to Dallas = 57 Ellis = 70 

target_counties = [57, 70]

crash_filtered = crash_2025[
    crash_2025["Cnty_ID"].isin(target_counties)
].copy()

print("\nDallas + Ellis dataset:")
print("Rows:", len(crash_filtered))

print("\nCrashes by county:")
print(crash_filtered["Cnty_ID"].value_counts())

# Select Columns relevant for anylysis 
selected_columns = [

    # Identification and time
    "Crash_ID",
    "Crash_Date",
    "Crash_Time",
    "Day_of_Week",

    # Location
    "Cnty_ID",
    "City_ID",
    "Latitude",
    "Longitude",
    "Street_Name",
    "At_Intrsct_Fl",
    "Rural_Fl",
    "Toll_Road_Fl",
    "Secondary_Crash_Fl",

    # Crash severity and damage
    "Crash_Fatal_Fl",
    "Crash_Sev_ID",
    "Tot_Injry_Cnt",
    "Sus_Serious_Injry_Cnt",
    "Death_Cnt",
    "Thousand_Damage_Fl",

    # Road and traffic conditions
    "Crash_Speed_Limit",
    "Road_Type_ID",
    "Road_Algn_ID",
    "Traffic_Cntl_ID",

    # Environmental conditions
    "Wthr_Cond_ID",
    "Light_Cond_ID",
    "Surf_Cond_ID",

    # Construction-related conditions
    "Road_Constr_Zone_Fl",
    "Road_Constr_Zone_Wrkr_Fl",

    # Collision details
    "FHE_Collsn_ID",
    "Obj_Struck_ID"
]
crash_clean = crash_filtered[selected_columns].copy()

# check reduced data set 
print("\nReduced dataset:")
print("Rows:", len(crash_clean))
print("Columns:", len(crash_clean.columns))

print("\nSelected columns:")
for column in crash_clean.columns:
    print(column)


# Data quality assessment

print("\nDATA QUALITY ASSESSMENT")
print("-" * 50)

# Check data types
print("\nData types:")
print(crash_clean.dtypes)

# Check missing values
print("\nMissing values:")
missing_values = crash_clean.isnull().sum()
missing_percent = (missing_values / len(crash_clean)) * 100

missing_report = pd.DataFrame({
    "Missing_Count": missing_values,
    "Missing_Percent": missing_percent.round(2)
})

print(missing_report)

# Nbr_Of_Lane and Adt_Curnt_Amt were excluded because
# 54.62% of their values were missing. 

# Check duplicate crash IDs
duplicate_crashes = crash_clean["Crash_ID"].duplicated().sum()
print("\nDuplicate Crash IDs:")
print(duplicate_crashes)

# Explore values in categorical fields

print("\nCATEGORICAL VALUE EXPLORATION")
print("-" * 50)

categorical_columns = [
    "Cnty_ID",
    "City_ID",
    "Crash_Sev_ID",
    "Road_Type_ID",
    "Road_Algn_ID",
    "Traffic_Cntl_ID",
    "Wthr_Cond_ID",
    "Light_Cond_ID",
    "Surf_Cond_ID",
    "FHE_Collsn_ID",
    "Obj_Struck_ID",
    "Crash_Fatal_Fl",
    "At_Intrsct_Fl",
    "Rural_Fl",
    "Toll_Road_Fl",
    "Secondary_Crash_Fl",
    "Thousand_Damage_Fl",
    "Road_Constr_Zone_Fl",
    "Road_Constr_Zone_Wrkr_Fl"
]

for column in categorical_columns:
    print(f"\n{column}:")
    print(crash_clean[column].value_counts(dropna=False).sort_index())

# Decode TxDOT lookup values

def get_lookup(column_name):
    lookup = lookup_2025[
        lookup_2025["ColumnName"] == column_name
    ][["ID", "Description"]].drop_duplicates()

    return dict(zip(lookup["ID"], lookup["Description"]))
severity_lookup = get_lookup("CRASH_SEV_ID")

print("\nCrash Severity Lookup:")
print(severity_lookup)

# Create readable crash severity column
crash_clean["Crash_Severity"] = crash_clean["Crash_Sev_ID"].map(
    severity_lookup
)

print("\nCrash Severity:")
print(crash_clean["Crash_Severity"].value_counts(dropna=False))


# Decode categorical ID fields

lookup_mappings = {
    "Cnty_ID": ("CNTY_ID", "County"),
    "City_ID": ("CITY_ID", "City"),
    "Road_Type_ID": ("RPT_ROAD_TYPE_ID", "Road_Type"),
    "Road_Algn_ID": ("ROAD_ALGN_ID", "Road_Alignment"),
    "Traffic_Cntl_ID": ("TRAFFIC_CNTL_ID", "Traffic_Control"),
    "Wthr_Cond_ID": ("WTHR_COND_ID", "Weather_Condition"),
    "Light_Cond_ID": ("LIGHT_COND_ID", "Light_Condition"),
    "Surf_Cond_ID": ("SURF_COND_ID", "Surface_Condition"),
    "FHE_Collsn_ID": ("COLLSN_ID", "Collision_Type"),
    "Obj_Struck_ID": ("OBJ_STRUCK_ID", "Object_Struck")
}

for source_column, (lookup_name, new_column) in lookup_mappings.items():

    lookup_dict = get_lookup(lookup_name)

    crash_clean[new_column] = crash_clean[source_column].map(
        lookup_dict
    )
print("\nDECODED COLUMN CHECK")
print("-" * 50)

decoded_columns = [
    "County",
    "City",
    "Crash_Severity",
    "Road_Type",
    "Road_Alignment",
    "Traffic_Control",
    "Weather_Condition",
    "Light_Condition",
    "Surface_Condition",
    "Collision_Type",
    "Object_Struck"
]

for column in decoded_columns:
    print(f"\n{column}:")
    print(crash_clean[column].value_counts(dropna=False))


# Handle unmapped lookup values

crash_clean["Crash_Severity"] = crash_clean[
    "Crash_Severity"
].fillna("UNMAPPED")

crash_clean["City"] = crash_clean[
    "City"
].fillna("UNMAPPED")


# Date and time transformations


# Convert Crash_Date to a datetime value
crash_clean["Crash_Date"] = pd.to_datetime(
    crash_clean["Crash_Date"],
    errors="coerce"
)

# Create month information
crash_clean["Crash_Month"] = crash_clean["Crash_Date"].dt.month
crash_clean["Month_Name"] = crash_clean["Crash_Date"].dt.month_name()


# Clean crash time before parsing
crash_clean["Crash_Time_Clean"] = (
    crash_clean["Crash_Time"]
    .str.strip()
    .replace("00:00 AM", "12:00 AM")
)

# Convert cleaned crash time to datetime
crash_clean["Crash_Time_Parsed"] = pd.to_datetime(
    crash_clean["Crash_Time_Clean"],
    format="%I:%M %p",
    errors="coerce"
)

# Extract crash hour
crash_clean["Crash_Hour"] = crash_clean[
    "Crash_Time_Parsed"
].dt.hour


# Create weekday/weekend category
crash_clean["Day_Type"] = crash_clean["Day_of_Week"].apply(
    lambda day: "Weekend"
    if day in ["SAT", "SUN"]
    else "Weekday"
)


# Create time-of-day categories
def categorize_time(hour):

    if pd.isna(hour):
        return "Unknown"

    elif 5 <= hour < 12:
        return "Morning"

    elif 12 <= hour < 17:
        return "Afternoon"

    elif 17 <= hour < 21:
        return "Evening"

    else:
        return "Night"


crash_clean["Time_of_Day"] = crash_clean[
    "Crash_Hour"
].apply(categorize_time)


# Date and time transformation check


print("\nDATE AND TIME TRANSFORMATION CHECK")
print("-" * 50)

print("\nCrashes by month:")
print(crash_clean["Month_Name"].value_counts())

print("\nCrashes by day type:")
print(crash_clean["Day_Type"].value_counts())

print("\nCrashes by time of day:")
print(crash_clean["Time_of_Day"].value_counts())

print("\nUnparsed crash dates:")
print(crash_clean["Crash_Date"].isna().sum())

print("\nUnparsed crash times:")
print(crash_clean["Crash_Time_Parsed"].isna().sum())

print("\nUnparsed Crash_Time values:")
print(
    crash_clean.loc[
        crash_clean["Crash_Time_Parsed"].isna(),
        "Crash_Time_Clean"
    ].value_counts(dropna=False)
)


# Convert crash time and extract the hour
crash_clean["Crash_Time_Parsed"] = pd.to_datetime(
    crash_clean["Crash_Time_Clean"],
    format="%I:%M %p",
    errors="coerce"
)

crash_clean["Crash_Hour"] = crash_clean[
    "Crash_Time_Parsed"
].dt.hour
# 65 records contained 00:00 AM.
# Converted them to 12:00 AM so midnight could be parsed correctly.

# --------------------------------------------------
# Final data validation
# --------------------------------------------------

print("\nFINAL DATA VALIDATION")
print("-" * 50)

# Check unmapped crash severity records
print("\nUnmapped Crash Severity IDs:")
print(
    crash_clean.loc[
        crash_clean["Crash_Severity"].isna(),
        "Crash_Sev_ID"
    ].value_counts(dropna=False)
)

# Check unmapped city IDs
print("\nUnmapped City IDs:")
print(
    crash_clean.loc[
        crash_clean["City"].isna(),
        "City_ID"
    ].value_counts(dropna=False)
)

# Check crash speed limit values
print("\nCrash Speed Limit Values:")
print(
    crash_clean["Crash_Speed_Limit"]
    .value_counts()
    .sort_index()
)

# Check injury and death count ranges
print("\nInjury and Death Count Summary:")
print(
    crash_clean[
        [
            "Tot_Injry_Cnt",
            "Sus_Serious_Injry_Cnt",
            "Death_Cnt"
        ]
    ].describe()
)

# Check latitude and longitude ranges
print("\nCoordinate Ranges:")
print(
    crash_clean[
        ["Latitude", "Longitude"]
    ].describe()
)

# Final row and column count
print("\nCurrent Dataset Shape:")
print("Rows:", len(crash_clean))
print("Columns:", len(crash_clean.columns))

# 1,626 records contain a Crash_Speed_Limit value of -1.
# The value was flagged during validation for further review
# because -1 does not represent a valid posted speed limit.
# The original value is retained until its meaning is verified.

# Inspect records with missing coordinates
missing_coords = crash_clean[
    crash_clean["Latitude"].isna() |
    crash_clean["Longitude"].isna()
]

print("\nMISSING COORDINATE RECORDS")
print("-" * 50)

print("Total records:", len(missing_coords))

print("\nSample location information:")
print(
    missing_coords[
        [
            "Crash_ID",
            "County",
            "City",
            "Street_Name",
            "At_Intrsct_Fl"
        ]
    ].head(20).to_string(index=False)
)

print("\nMissing Street Names:")
print(missing_coords["Street_Name"].isna().sum())

print("\nMissing Cities:")
print(missing_coords["City"].isna().sum())


# Investigate missing coordinate records
# using original location fields

# Get Crash_IDs that are missing coordinates
missing_coord_ids = crash_clean.loc[
    crash_clean["Latitude"].isna() |
    crash_clean["Longitude"].isna(),
    "Crash_ID"
]

# Pull those crashes from the original filtered dataset
missing_location_detail = crash_filtered[
    crash_filtered["Crash_ID"].isin(missing_coord_ids)
].copy()

# Location fields available in the original TxDOT data
location_columns = [
    "Crash_ID",
    "Cnty_ID",
    "City_ID",
    "Street_Nbr",
    "Street_Name",
    "Street_Nbr_2",
    "Street_Name_2",
    "Rpt_Block_Num",
    "Rpt_Street_Name",
    "Rpt_Street_Desc",
    "Rpt_Sec_Block_Num",
    "Rpt_Sec_Street_Name",
    "Rpt_Sec_Street_Desc",
    "At_Intrsct_Fl"
]

# Only use columns that actually exist in the dataset
available_location_columns = [
    column for column in location_columns
    if column in missing_location_detail.columns
]

print("\nAVAILABLE LOCATION COLUMNS")
print("-" * 50)

print(available_location_columns)

print("\nSAMPLE MISSING-COORDINATE LOCATION DETAILS")
print("-" * 50)

print(
    missing_location_detail[
        available_location_columns
    ].head(20).to_string(index=False)
)

# 4,171 crash records were missing latitude and longitude values
# (approximately 7.86% of the Dallas and Ellis County dataset).

# Additional TxDOT location fields were reviewed, including block numbers,
# primary street names, secondary street names, and roadway descriptions.

# Although some records contained enough information to estimate a location,
# the available fields did not consistently identify an exact crash point.

# Geocoding was not performed because estimated coordinates could introduce
# inaccurate geographic data. The original missing coordinate values were
# retained, and these records will be excluded only from analyses that
# specifically require latitude and longitude.

# --------------------------------------------------
# Create analysis-ready dataset
# --------------------------------------------------

analysis_columns = [

    # Identification and location
    "Crash_ID",
    "County",
    "City",
    "Latitude",
    "Longitude",
    "Street_Name",

    # Date and time
    "Crash_Date",
    "Day_of_Week",
    "Crash_Month",
    "Month_Name",
    "Crash_Hour",
    "Day_Type",
    "Time_of_Day",

    # Crash severity and outcomes
    "Crash_Severity",
    "Crash_Fatal_Fl",
    "Tot_Injry_Cnt",
    "Sus_Serious_Injry_Cnt",
    "Death_Cnt",
    "Thousand_Damage_Fl",

    # Road characteristics
    "Crash_Speed_Limit",
    "Road_Type",
    "Road_Alignment",
    "Traffic_Control",
    "At_Intrsct_Fl",
    "Rural_Fl",
    "Toll_Road_Fl",

    # Environmental conditions
    "Weather_Condition",
    "Light_Condition",
    "Surface_Condition",

    # Construction conditions
    "Road_Constr_Zone_Fl",
    "Road_Constr_Zone_Wrkr_Fl",

    # Crash characteristics
    "Secondary_Crash_Fl",
    "Collision_Type",
    "Object_Struck"
]

crash_analysis = crash_clean[analysis_columns].copy()


# --------------------------------------------------
# Final analysis dataset check
# --------------------------------------------------

print("\nANALYSIS-READY DATASET")
print("-" * 50)

print("Rows:", len(crash_analysis))
print("Columns:", len(crash_analysis.columns))

print("\nFinal columns:")
for column in crash_analysis.columns:
    print(column)

print("\nFirst 5 records:")
print(crash_analysis.head().to_string(index=False))

# Final analysis-ready dataset contains 53,086 crash records
# and 34 selected/engineered variables for Dallas and Ellis Counties.

# Export analysis-ready dataset


clean_folder = project_folder / "data_clean"

output_file = clean_folder / "tx_crashes_dallas_ellis_2025_clean.csv"

crash_analysis.to_csv(
    output_file,
    index=False
)

print("\nCLEAN DATASET EXPORTED")
print("-" * 50)
print("File:", output_file)
print("Rows:", len(crash_analysis))
print("Columns:", len(crash_analysis.columns))

# --------------------------------------------------
# Exploratory Data Analysis by County
# --------------------------------------------------

print("\nEXPLORATORY DATA ANALYSIS BY COUNTY")
print("-" * 50)

day_order = [
    "MON", "TUE", "WED", "THU",
    "FRI", "SAT", "SUN"
]

time_order = [
    "Morning",
    "Afternoon",
    "Evening",
    "Night"
]


# Analyze each county separately
for county in ["Dallas", "Ellis"]:

    county_data = crash_analysis[
        crash_analysis["County"] == county
    ]

    print(f"\n{'=' * 60}")
    print(f"{county.upper()} COUNTY")
    print(f"{'=' * 60}")

    # Total crashes
    print("\nTotal crashes:")
    print(len(county_data))


    # Crashes by month
    print("\nCrashes by month:")

    monthly_crashes = (
        county_data
        .groupby(["Crash_Month", "Month_Name"])
        .size()
        .reset_index(name="Crash_Count")
        .sort_values("Crash_Month")
    )

    print(monthly_crashes.to_string(index=False))


    # Crashes by day of week
    print("\nCrashes by day of week:")

    day_crashes = (
        county_data["Day_of_Week"]
        .value_counts()
        .reindex(day_order)
    )

    print(day_crashes)


    # Crashes by time of day
    print("\nCrashes by time of day:")

    time_crashes = (
        county_data["Time_of_Day"]
        .value_counts()
        .reindex(time_order)
    )

    print(time_crashes)


    # Crash severity
    print("\nCrashes by severity:")

    print(
        county_data["Crash_Severity"]
        .value_counts()
    )


    # Crash outcomes
    print("\nCrash outcome totals:")

    print(
        "Crashes involving injuries:",
        (county_data["Tot_Injry_Cnt"] > 0).sum()
    )

    print(
        "Crashes involving serious injuries:",
        (county_data["Sus_Serious_Injry_Cnt"] > 0).sum()
    )

    print(
        "Fatal crashes:",
        (county_data["Crash_Fatal_Fl"] == "Y").sum()
    )

    print(
        "Total reported injuries:",
        county_data["Tot_Injry_Cnt"].sum()
    )

    print(
        "Total reported deaths:",
        county_data["Death_Cnt"].sum()
    )

# County-level analysis decision

# Dallas and Ellis County records were originally analyzed together
# as one combined dataset.

# Because Dallas County contains substantially more crash records than
# Ellis County, the exploratory analysis was later separated by county
# to prevent the larger Dallas dataset from dominating the results.

# Raw counts are retained to show actual crash volume, while percentages
# are also calculated within each county to allow meaningful comparison
# of crash patterns despite the difference in dataset size.


# County percentage comparison


print("\nCOUNTY PERCENTAGE COMPARISON")
print("-" * 60)

for county in ["Dallas", "Ellis"]:

    county_data = crash_analysis[
        crash_analysis["County"] == county
    ]

    total = len(county_data)

    print(f"\n{'=' * 60}")
    print(f"{county.upper()} COUNTY - PERCENTAGES")
    print(f"{'=' * 60}")

    # Month percentages
    print("\nCrashes by month (%):")
    month_percent = (
        county_data["Month_Name"]
        .value_counts(normalize=True)
        .mul(100)
        .round(2)
    )

    month_order = [
        "January", "February", "March", "April",
        "May", "June", "July", "August",
        "September", "October", "November", "December"
    ]

    print(month_percent.reindex(month_order))


    # Day percentages
    print("\nCrashes by day of week (%):")

    day_percent = (
        county_data["Day_of_Week"]
        .value_counts(normalize=True)
        .mul(100)
        .round(2)
        .reindex(day_order)
    )

    print(day_percent)


    # Time-of-day percentages
    print("\nCrashes by time of day (%):")

    time_percent = (
        county_data["Time_of_Day"]
        .value_counts(normalize=True)
        .mul(100)
        .round(2)
        .reindex(time_order)
    )

    print(time_percent)


    # Severity percentages
    print("\nCrashes by severity (%):")

    severity_percent = (
        county_data["Crash_Severity"]
        .value_counts(normalize=True)
        .mul(100)
        .round(2)
    )

    print(severity_percent)


    # Outcome percentages
    print("\nCrash outcome rates (%):")

    injury_percent = (
        (county_data["Tot_Injry_Cnt"] > 0).sum()
        / total * 100
    )

    serious_percent = (
        (county_data["Sus_Serious_Injry_Cnt"] > 0).sum()
        / total * 100
    )

    fatal_percent = (
        (county_data["Crash_Fatal_Fl"] == "Y").sum()
        / total * 100
    )

    print(
        "Crashes involving injuries:",
        round(injury_percent, 2), "%"
    )

    print(
        "Crashes involving serious injuries:",
        round(serious_percent, 2), "%"
    )

    print(
        "Fatal crashes:",
        round(fatal_percent, 2), "%"
    )

# Percentages were calculated within each county to normalize for the
# large difference in crash volume between Dallas and Ellis Counties.
# This allows crash patterns to be compared without Dallas County's
# larger number of records dominating the analysis.


# SIDE-BY-SIDE COUNTY COMPARISON

print("\nSIDE-BY-SIDE COUNTY COMPARISON")
print("-" * 60)


def county_percentage_table(column, order=None):
    """
    Creates a percentage comparison between Dallas and Ellis County.
    Percentages are calculated within each county so differences in
    total crash volume do not distort the comparison.
    """

    comparison = pd.crosstab(
        crash_analysis[column],
        crash_analysis["County"],
        normalize="columns"
    ).mul(100).round(2)

    if order is not None:
        comparison = comparison.reindex(order)

    comparison["Difference_Ellis_minus_Dallas"] = (
        comparison["Ellis"] - comparison["Dallas"]
    ).round(2)

    return comparison


# ------------------------------------------------------------
# Month comparison
# ------------------------------------------------------------

month_comparison = county_percentage_table(
    "Month_Name",
    month_order
)

print("\nMONTH COMPARISON (%)")
print(month_comparison)


# ------------------------------------------------------------
# Day-of-week comparison
# ------------------------------------------------------------

day_comparison = county_percentage_table(
    "Day_of_Week",
    day_order
)

print("\nDAY OF WEEK COMPARISON (%)")
print(day_comparison)


# ------------------------------------------------------------
# Time-of-day comparison
# ------------------------------------------------------------

time_comparison = county_percentage_table(
    "Time_of_Day",
    time_order
)

print("\nTIME OF DAY COMPARISON (%)")
print(time_comparison)


# ------------------------------------------------------------
# Crash severity comparison
# ------------------------------------------------------------

severity_order = [
    "NOT INJURED",
    "POSSIBLE INJURY",
    "SUSPECTED MINOR INJURY",
    "SUSPECTED SERIOUS INJURY",
    "FATAL INJURY",
    "UNKNOWN",
    "UNMAPPED"
]

severity_comparison = county_percentage_table(
    "Crash_Severity",
    severity_order
)

print("\nCRASH SEVERITY COMPARISON (%)")
print(severity_comparison)

# NOVEMBER 20, 2025 WEATHER INVESTIGATION


storm_date = pd.Timestamp("2025-11-20")

storm_day = crash_analysis[
    crash_analysis["Crash_Date"] == storm_date
]

print("\n" + "=" * 60)
print("NOVEMBER 20, 2025 CRASH INVESTIGATION")
print("=" * 60)

print("\nTotal crashes:")
print(len(storm_day))

print("\nCrashes by county:")
print(
    storm_day["County"]
    .value_counts()
)

print("\nWeather conditions:")
print(
    storm_day["Weather_Condition"]
    .value_counts()
)

print("\nRoad surface conditions:")
print(
    storm_day["Surface_Condition"]
    .value_counts()
)

print("\nCrashes by hour:")
print(
    storm_day["Crash_Hour"]
    .value_counts()
    .sort_index()
)

print("\nCrash severity:")
print(
    storm_day["Crash_Severity"]
    .value_counts()
)

print("\nCities with the most crashes:")
print(
    storm_day["City"]
    .value_counts()
    .head(10)
)

# ============================================================
# TOP 20 CRASH INTERSECTIONS BY COUNTY
# ============================================================

import os
import re

print("\nTOP CRASH INTERSECTION ANALYSIS")
print("-" * 60)

output_folder = (
    "/Users/kristalestrada/Desktop/"
    "TX_Crash_Project/outputs"
)

os.makedirs(output_folder, exist_ok=True)


# ------------------------------------------------------------
# USE ORIGINAL FILTERED DATA
# ------------------------------------------------------------

# crash_filtered still contains the original TxDOT
# primary and secondary street fields.

intersection_source = crash_filtered.copy()


# Add the decoded County and City names from crash_clean
intersection_source = intersection_source.merge(
    crash_clean[
        [
            "Crash_ID",
            "County",
            "City"
        ]
    ],
    on="Crash_ID",
    how="left",
    validate="one_to_one"
)


# ------------------------------------------------------------
# STREET COLUMNS
# ------------------------------------------------------------

street1_col = "Rpt_Street_Name"
street2_col = "Rpt_Sec_Street_Name"

print("\nUsing street columns:")
print(street1_col)
print(street2_col)


# ------------------------------------------------------------
# CLEAN STREET NAMES
# ------------------------------------------------------------

def clean_street_name(value):

    if pd.isna(value):
        return None

    value = str(value).strip().upper()

    value = re.sub(
        r"\s+",
        " ",
        value
    )

    if value in [
        "",
        "NAN",
        "NONE"
    ]:
        return None

    return value


# ------------------------------------------------------------
# CREATE INTERSECTION NAME
# ------------------------------------------------------------

def build_intersection_name(row):

    street1 = clean_street_name(
        row[street1_col]
    )

    street2 = clean_street_name(
        row[street2_col]
    )

    if street1 is None or street2 is None:
        return None

    # Sort street names so:
    # MAIN & BELT LINE
    # and
    # BELT LINE & MAIN
    # are counted as the same intersection.

    streets = sorted(
        [
            street1,
            street2
        ]
    )

    return (
        streets[0]
        + " & "
        + streets[1]
    )


# ------------------------------------------------------------
# KEEP ONLY INTERSECTION CRASHES
# ------------------------------------------------------------

intersection_data = intersection_source[
    intersection_source["At_Intrsct_Fl"] == "Y"
].copy()


intersection_data["Intersection_Name"] = (
    intersection_data.apply(
        build_intersection_name,
        axis=1
    )
)


# Remove records missing a usable intersection name
intersection_data = intersection_data[
    intersection_data[
        "Intersection_Name"
    ].notna()
].copy()


# Coordinates are required for the maps
intersection_data = intersection_data.dropna(
    subset=[
        "Latitude",
        "Longitude"
    ]
)


print(
    "\nIntersection records available:",
    len(intersection_data)
)


# ------------------------------------------------------------
# COUNT CRASHES AT EACH INTERSECTION
# ------------------------------------------------------------

intersection_summary = (
    intersection_data
    .groupby(
        [
            "County",
            "City",
            "Intersection_Name"
        ],
        as_index=False
    )
    .agg(
        Crash_Count=(
            "Crash_ID",
            "nunique"
        ),

        Latitude=(
            "Latitude",
            "mean"
        ),

        Longitude=(
            "Longitude",
            "mean"
        )
    )
)


# ------------------------------------------------------------
# TOP 20 DALLAS
# ------------------------------------------------------------

top20_dallas = (
    intersection_summary[
        intersection_summary["County"]
        == "Dallas"
    ]
    .sort_values(
        "Crash_Count",
        ascending=False
    )
    .head(20)
    .reset_index(drop=True)
)


top20_dallas["Rank"] = range(
    1,
    len(top20_dallas) + 1
)


top20_dallas = top20_dallas[
    [
        "Rank",
        "County",
        "City",
        "Intersection_Name",
        "Crash_Count",
        "Latitude",
        "Longitude"
    ]
]


# ------------------------------------------------------------
# TOP 20 ELLIS
# ------------------------------------------------------------

top20_ellis = (
    intersection_summary[
        intersection_summary["County"]
        == "Ellis"
    ]
    .sort_values(
        "Crash_Count",
        ascending=False
    )
    .head(20)
    .reset_index(drop=True)
)


top20_ellis["Rank"] = range(
    1,
    len(top20_ellis) + 1
)


top20_ellis = top20_ellis[
    [
        "Rank",
        "County",
        "City",
        "Intersection_Name",
        "Crash_Count",
        "Latitude",
        "Longitude"
    ]
]


# ------------------------------------------------------------
# PRINT RESULTS
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("TOP 20 DALLAS COUNTY INTERSECTIONS")
print("=" * 70)

print(
    top20_dallas[
        [
            "Rank",
            "City",
            "Intersection_Name",
            "Crash_Count"
        ]
    ].to_string(index=False)
)


print("\n" + "=" * 70)
print("TOP 20 ELLIS COUNTY INTERSECTIONS")
print("=" * 70)

print(
    top20_ellis[
        [
            "Rank",
            "City",
            "Intersection_Name",
            "Crash_Count"
        ]
    ].to_string(index=False)
)


# ------------------------------------------------------------
# EXPORT FILES
# ------------------------------------------------------------

dallas_output = os.path.join(
    output_folder,
    "top20_dallas_intersections.csv"
)

ellis_output = os.path.join(
    output_folder,
    "top20_ellis_intersections.csv"
)


top20_dallas.to_csv(
    dallas_output,
    index=False
)

top20_ellis.to_csv(
    ellis_output,
    index=False
)


print("\nTOP INTERSECTION FILES EXPORTED")

print("\nDallas:")
print(dallas_output)

print("\nEllis:")
print(ellis_output)

# ============================================================
# RED OAK HOTSPOT INVESTIGATION
# ============================================================

print("\n" + "=" * 70)
print("RED OAK TOP-INTERSECTION INVESTIGATION")
print("=" * 70)


# Get the intersection names from the Ellis Top 20
# that are located in Red Oak
red_oak_top_names = top20_ellis.loc[
    top20_ellis["City"] == "RED OAK",
    "Intersection_Name"
]


# Find the crash IDs associated with those intersections
red_oak_hotspot_ids = intersection_data.loc[
    (intersection_data["City"] == "RED OAK") &
    (intersection_data["Intersection_Name"].isin(red_oak_top_names)),
    "Crash_ID"
]


# Pull those crashes from the analysis-ready dataset
red_oak_hotspots = crash_analysis[
    crash_analysis["Crash_ID"].isin(red_oak_hotspot_ids)
].copy()


print("\nTotal reported crashes at Red Oak hotspot intersections:")
print(len(red_oak_hotspots))


# ------------------------------------------------------------
# CONSTRUCTION
# ------------------------------------------------------------

print("\nRoad construction zone:")
print(
    red_oak_hotspots["Road_Constr_Zone_Fl"]
    .value_counts(dropna=False)
)


print("\nConstruction worker present:")
print(
    red_oak_hotspots["Road_Constr_Zone_Wrkr_Fl"]
    .value_counts(dropna=False)
)


# ------------------------------------------------------------
# TRAFFIC CONTROL
# ------------------------------------------------------------

print("\nTraffic control:")
print(
    red_oak_hotspots["Traffic_Control"]
    .value_counts(dropna=False)
)


# ------------------------------------------------------------
# COLLISION TYPE
# ------------------------------------------------------------

print("\nMost common collision types:")
print(
    red_oak_hotspots["Collision_Type"]
    .value_counts(dropna=False)
    .head(10)
)


# ------------------------------------------------------------
# TIME
# ------------------------------------------------------------

print("\nCrashes by hour:")
print(
    red_oak_hotspots["Crash_Hour"]
    .value_counts()
    .sort_index()
)


print("\nCrashes by time of day:")
print(
    red_oak_hotspots["Time_of_Day"]
    .value_counts()
)


# ------------------------------------------------------------
# SEVERITY
# ------------------------------------------------------------

print("\nCrash severity:")
print(
    red_oak_hotspots["Crash_Severity"]
    .value_counts()
)

# ============================================================
# RED OAK CONSTRUCTION BASELINE
# ============================================================

red_oak_all = crash_analysis[
    crash_analysis["City"] == "RED OAK"
]

red_oak_intersections = red_oak_all[
    red_oak_all["At_Intrsct_Fl"] == "Y"
]


print("\n" + "=" * 70)
print("RED OAK CONSTRUCTION BASELINE")
print("=" * 70)


print("\nAll reported Red Oak crashes:")
print(len(red_oak_all))

print("\nConstruction zone:")
print(
    red_oak_all["Road_Constr_Zone_Fl"]
    .value_counts()
)

print("\nConstruction zone percentage:")
print(
    (
        red_oak_all["Road_Constr_Zone_Fl"]
        .eq("Y")
        .mean()
        * 100
    ).round(2),
    "%"
)


print("\nAll reported Red Oak intersection crashes:")
print(len(red_oak_intersections))

print("\nIntersection crashes in construction zones:")
print(
    red_oak_intersections["Road_Constr_Zone_Fl"]
    .value_counts()
)

print("\nIntersection construction zone percentage:")
print(
    (
        red_oak_intersections["Road_Constr_Zone_Fl"]
        .eq("Y")
        .mean()
        * 100
    ).round(2),
    "%"
)


print("\nTop-intersection construction zone percentage:")
print(
    (
        red_oak_hotspots["Road_Constr_Zone_Fl"]
        .eq("Y")
        .mean()
        * 100
    ).round(2),
    "%"
)

# ============================================================
# CONDITION RISK SUMMARY
# ============================================================

print("\n" + "=" * 70)
print("CONDITION RISK SUMMARY")
print("=" * 70)


# Categories we want to systematically examine
risk_variables = [
    "Weather_Condition",
    "Surface_Condition",
    "Light_Condition",
    "Road_Type",
    "Traffic_Control",
    "At_Intrsct_Fl",
    "Road_Constr_Zone_Fl",
    "Time_of_Day",
    "Collision_Type"
]


risk_results = []


# ------------------------------------------------------------
# ANALYZE EACH COUNTY SEPARATELY
# ------------------------------------------------------------

for county in ["Dallas", "Ellis"]:

    county_data = crash_analysis[
        crash_analysis["County"] == county
    ].copy()


    for variable in risk_variables:

        categories = county_data[
            variable
        ].dropna().unique()


        for category in categories:

            category_data = county_data[
                county_data[variable] == category
            ]


            crash_count = len(category_data)


            if crash_count == 0:
                continue


            injury_rate = (
                (
                    category_data["Tot_Injry_Cnt"] > 0
                ).mean()
                * 100
            )


            serious_rate = (
                (
                    category_data[
                        "Sus_Serious_Injry_Cnt"
                    ] > 0
                ).mean()
                * 100
            )


            fatal_rate = (
                (
                    category_data[
                        "Crash_Fatal_Fl"
                    ] == "Y"
                ).mean()
                * 100
            )


            risk_results.append({
                "County": county,
                "Variable": variable,
                "Category": category,
                "Crash_Count": crash_count,
                "Injury_Rate": round(
                    injury_rate,
                    2
                ),
                "Serious_Injury_Rate": round(
                    serious_rate,
                    2
                ),
                "Fatal_Rate": round(
                    fatal_rate,
                    2
                )
            })


# ------------------------------------------------------------
# CREATE SUMMARY DATAFRAME
# ------------------------------------------------------------

condition_risk_summary = pd.DataFrame(
    risk_results
)


print(
    "\nTotal condition categories analyzed:",
    len(condition_risk_summary)
)


# ------------------------------------------------------------
# REMOVE VERY SMALL GROUPS FOR RANKING
# ------------------------------------------------------------

# Small groups can have misleadingly high percentages.
# Require at least 50 crashes before treating a category
# as a meaningful pattern.

stable_risk_summary = condition_risk_summary[
    condition_risk_summary["Crash_Count"] >= 50
].copy()


# ------------------------------------------------------------
# HIGHEST INJURY RATES
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("HIGHEST INJURY RATES")
print("Minimum 50 reported crashes")
print("=" * 70)

for county in ["Dallas", "Ellis"]:

    print(f"\n{county.upper()} COUNTY")

    print(
        stable_risk_summary[
            stable_risk_summary["County"] == county
        ]
        .sort_values(
            "Injury_Rate",
            ascending=False
        )
        [
            [
                "Variable",
                "Category",
                "Crash_Count",
                "Injury_Rate"
            ]
        ]
        .head(15)
        .to_string(index=False)
    )


# ------------------------------------------------------------
# HIGHEST SERIOUS-INJURY RATES
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("HIGHEST SERIOUS-INJURY RATES")
print("Minimum 50 reported crashes")
print("=" * 70)

for county in ["Dallas", "Ellis"]:

    print(f"\n{county.upper()} COUNTY")

    print(
        stable_risk_summary[
            stable_risk_summary["County"] == county
        ]
        .sort_values(
            "Serious_Injury_Rate",
            ascending=False
        )
        [
            [
                "Variable",
                "Category",
                "Crash_Count",
                "Serious_Injury_Rate"
            ]
        ]
        .head(15)
        .to_string(index=False)
    )


# ------------------------------------------------------------
# HIGHEST FATAL RATES
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("HIGHEST FATAL-CRASH RATES")
print("Minimum 50 reported crashes")
print("=" * 70)

for county in ["Dallas", "Ellis"]:

    print(f"\n{county.upper()} COUNTY")

    print(
        stable_risk_summary[
            stable_risk_summary["County"] == county
        ]
        .sort_values(
            "Fatal_Rate",
            ascending=False
        )
        [
            [
                "Variable",
                "Category",
                "Crash_Count",
                "Fatal_Rate"
            ]
        ]
        .head(15)
        .to_string(index=False)
    )


# ------------------------------------------------------------
# EXPORT FULL SUMMARY
# ------------------------------------------------------------

risk_output = os.path.join(
    output_folder,
    "condition_risk_summary.csv"
)


condition_risk_summary.to_csv(
    risk_output,
    index=False
)


print("\nCONDITION RISK SUMMARY EXPORTED")
print(risk_output)