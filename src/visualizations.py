import pandas as pd
import matplotlib.pyplot as plt
import os


# LOAD ANALYSIS-READY DATA

file_path = (
    "/Users/kristalestrada/Desktop/"
    "TX_Crash_Project/data_clean/"
    "tx_crashes_dallas_ellis_2025_clean.csv"
)

crash_analysis = pd.read_csv(file_path)

print("Clean dataset loaded successfully.")
print("Rows:", len(crash_analysis))
print("Columns:", len(crash_analysis.columns))



# FIGURE OUTPUT FOLDER

figures_folder = (
    "/Users/kristalestrada/Desktop/"
    "TX_Crash_Project/outputs/figures"
)

os.makedirs(figures_folder, exist_ok=True)


# FIGURE 1: TOTAL CRASHES BY COUNTY

county_totals = (
    crash_analysis["County"]
    .value_counts()
    .reindex(["Dallas", "Ellis"])
)

plt.figure(figsize=(8, 5))

bars = plt.bar(
    county_totals.index,
    county_totals.values
)

plt.title("Total Reported Crashes by County, 2025")
plt.xlabel("County")
plt.ylabel("Number of Crashes")

# Add totals above the bars
for bar in bars:
    height = bar.get_height()

    plt.text(
        bar.get_x() + bar.get_width() / 2,
        height,
        f"{int(height):,}",
        ha="center",
        va="bottom"
    )

plt.tight_layout()

# Save chart
chart_path = os.path.join(
    figures_folder,
    "01_total_crashes_by_county.png"
)

plt.savefig(
    chart_path,
    dpi=300,
    bbox_inches="tight"
)

print("\nChart saved:")
print(chart_path)

plt.show()

# FIGURE  TOP CITIES IN DALLAS COUNTY


dallas_cities = (
    crash_analysis[
        crash_analysis["County"] == "Dallas"
    ]["City"]
    .value_counts()
    .head(10)
    .sort_values()
)

plt.figure(figsize=(9, 6))

bars = plt.barh(
    dallas_cities.index,
    dallas_cities.values
)

plt.title(
    "Cities With the Most Reported Crashes in Dallas County, 2025"
)

plt.xlabel("Number of Crashes")
plt.ylabel("City")

for bar in bars:
    width = bar.get_width()

    plt.text(
        width,
        bar.get_y() + bar.get_height() / 2,
        f" {int(width):,}",
        va="center"
    )

plt.tight_layout()

chart_path = os.path.join(
    figures_folder,
    "02a_top_cities_dallas_county.png"
)

plt.savefig(
    chart_path,
    dpi=300,
    bbox_inches="tight"
)

print("\nChart saved:")
print(chart_path)

plt.show()

#  TOP CITIES IN ELLIS COUNTY

ellis_cities = (
    crash_analysis[
        crash_analysis["County"] == "Ellis"
    ]["City"]
    .value_counts()
    .head(10)
    .sort_values()
)

plt.figure(figsize=(9, 6))

bars = plt.barh(
    ellis_cities.index,
    ellis_cities.values
)

plt.title(
    "Cities With the Most Reported Crashes in Ellis County, 2025"
)

plt.xlabel("Number of Crashes")
plt.ylabel("City")

for bar in bars:
    width = bar.get_width()

    plt.text(
        width,
        bar.get_y() + bar.get_height() / 2,
        f" {int(width):,}",
        va="center"
    )

plt.tight_layout()

chart_path = os.path.join(
    figures_folder,
    "02b_top_cities_ellis_county.png"
)

plt.savefig(
    chart_path,
    dpi=300,
    bbox_inches="tight"
)

print("\nChart saved:")
print(chart_path)

plt.show()

# FIGURE  MONTHLY CRASH PATTERNS BY COUNTY


month_order = [
    "January", "February", "March", "April",
    "May", "June", "July", "August",
    "September", "October", "November", "December"
]

monthly_percent = (
    pd.crosstab(
        crash_analysis["Month_Name"],
        crash_analysis["County"],
        normalize="columns"
    )
    .mul(100)
    .reindex(month_order)
)

plt.figure(figsize=(10, 6))

plt.plot(
    month_order,
    monthly_percent["Dallas"],
    marker="o",
    label="Dallas"
)

plt.plot(
    month_order,
    monthly_percent["Ellis"],
    marker="o",
    label="Ellis"
)

plt.title(
    "Monthly Distribution of Reported Crashes by County, 2025"
)

plt.xlabel("Month")
plt.ylabel("Percent of County Crashes")

plt.xticks(rotation=45)

plt.legend()

plt.tight_layout()

chart_path = os.path.join(
    figures_folder,
    "03_monthly_crash_patterns.png"
)

plt.savefig(
    chart_path,
    dpi=300,
    bbox_inches="tight"
)

print("\nChart saved:")
print(chart_path)

plt.show()

#  DAY-OF-WEEK CRASH PATTERNS BY COUNTY


day_order = ["MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN"]

day_percent = (
    pd.crosstab(
        crash_analysis["Day_of_Week"],
        crash_analysis["County"],
        normalize="columns"
    )
    .mul(100)
    .reindex(day_order)
)

plt.figure(figsize=(9, 6))

x = range(len(day_order))
bar_width = 0.35

plt.bar(
    [i - bar_width / 2 for i in x],
    day_percent["Dallas"],
    width=bar_width,
    label="Dallas"
)

plt.bar(
    [i + bar_width / 2 for i in x],
    day_percent["Ellis"],
    width=bar_width,
    label="Ellis"
)

plt.title(
    "Day-of-Week Distribution of Reported Crashes by County, 2025"
)

plt.xlabel("Day of Week")
plt.ylabel("Percent of County Crashes")

plt.xticks(
    x,
    day_order
)

plt.legend()

plt.tight_layout()

chart_path = os.path.join(
    figures_folder,
    "04_day_of_week_crash_patterns.png"
)

plt.savefig(
    chart_path,
    dpi=300,
    bbox_inches="tight"
)

print("\nChart saved:")
print(chart_path)

plt.show()


#  TIME-OF-DAY CRASH PATTERNS BY COUNTY


time_order = ["Morning", "Afternoon", "Evening", "Night"]

time_percent = (
    pd.crosstab(
        crash_analysis["Time_of_Day"],
        crash_analysis["County"],
        normalize="columns"
    )
    .mul(100)
    .reindex(time_order)
)

plt.figure(figsize=(9, 6))

x = range(len(time_order))
bar_width = 0.35

plt.bar(
    [i - bar_width / 2 for i in x],
    time_percent["Dallas"],
    width=bar_width,
    label="Dallas"
)

plt.bar(
    [i + bar_width / 2 for i in x],
    time_percent["Ellis"],
    width=bar_width,
    label="Ellis"
)

plt.title(
    "Time-of-Day Distribution of Reported Crashes by County, 2025"
)

plt.xlabel("Time of Day")
plt.ylabel("Percent of County Crashes")

plt.xticks(
    x,
    time_order
)

plt.legend()

plt.tight_layout()

chart_path = os.path.join(
    figures_folder,
    "05_time_of_day_crash_patterns.png"
)

plt.savefig(
    chart_path,
    dpi=300,
    bbox_inches="tight"
)

print("\nChart saved:")
print(chart_path)

plt.show()


#  HOURLY CRASH PATTERNS BY COUNTY


hour_order = list(range(24))

hourly_percent = (
    pd.crosstab(
        crash_analysis["Crash_Hour"],
        crash_analysis["County"],
        normalize="columns"
    )
    .mul(100)
    .reindex(hour_order)
)

plt.figure(figsize=(11, 6))

plt.plot(
    hour_order,
    hourly_percent["Dallas"],
    marker="o",
    label="Dallas"
)

plt.plot(
    hour_order,
    hourly_percent["Ellis"],
    marker="o",
    label="Ellis"
)

plt.title(
    "Hourly Distribution of Reported Crashes by County, 2025"
)

plt.xlabel("Hour of Day")
plt.ylabel("Percent of County Crashes")

plt.xticks(hour_order)

plt.legend()

plt.tight_layout()

chart_path = os.path.join(
    figures_folder,
    "05_hourly_crash_patterns.png"
)

plt.savefig(
    chart_path,
    dpi=300,
    bbox_inches="tight"
)

print("\nChart saved:")
print(chart_path)

plt.show()


# FIGURE 6: DAILY CRASH PATTERNS ACROSS 2025


# Make sure Crash_Date is stored as a real date
crash_analysis["Crash_Date"] = pd.to_datetime(
    crash_analysis["Crash_Date"]
)

daily_counts = (
    crash_analysis
    .groupby(["Crash_Date", "County"])
    .size()
    .unstack(fill_value=0)
)

plt.figure(figsize=(13, 6))

plt.plot(
    daily_counts.index,
    daily_counts["Dallas"],
    label="Dallas"
)

plt.plot(
    daily_counts.index,
    daily_counts["Ellis"],
    label="Ellis"
)

plt.title(
    "Daily Reported Crashes Throughout 2025"
)

plt.xlabel("Date")
plt.ylabel("Number of Crashes")

plt.legend()

plt.tight_layout()

chart_path = os.path.join(
    figures_folder,
    "06_daily_crashes_2025.png"
)

plt.savefig(
    chart_path,
    dpi=300,
    bbox_inches="tight"
)

print("\nChart saved:")
print(chart_path)

plt.show()

# FIGURE 6A: DAILY CRASHES - DALLAS COUNTY


crash_analysis["Crash_Date"] = pd.to_datetime(
    crash_analysis["Crash_Date"]
)

dallas_daily = (
    crash_analysis[
        crash_analysis["County"] == "Dallas"
    ]
    .groupby("Crash_Date")
    .size()
)

# Highest crash day
dallas_peak_date = dallas_daily.idxmax()
dallas_peak_count = dallas_daily.max()

print("\nDALLAS HIGHEST CRASH DAY")
print("Date:", dallas_peak_date.strftime("%B %d, %Y"))
print("Crashes:", dallas_peak_count)

print("\nDallas Top 10 Crash Days:")
print(
    dallas_daily
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(13, 6))

plt.plot(
    dallas_daily.index,
    dallas_daily.values
)

plt.scatter(
    dallas_peak_date,
    dallas_peak_count,
    s=80,
    zorder=5
)

plt.annotate(
    f"{dallas_peak_date.strftime('%b %d')}\n{dallas_peak_count} crashes",
    xy=(dallas_peak_date, dallas_peak_count),
    xytext=(15, 15),
    textcoords="offset points",
    arrowprops=dict(arrowstyle="->")
)

plt.title(
    "Daily Reported Crashes in Dallas County, 2025"
)

plt.xlabel("Date")
plt.ylabel("Number of Crashes")

plt.tight_layout()

chart_path = os.path.join(
    figures_folder,
    "06a_daily_crashes_dallas.png"
)

plt.savefig(
    chart_path,
    dpi=300,
    bbox_inches="tight"
)

print("\nChart saved:")
print(chart_path)

plt.show()

# FIGURE 6B: DAILY CRASHES - ELLIS COUNTY


ellis_daily = (
    crash_analysis[
        crash_analysis["County"] == "Ellis"
    ]
    .groupby("Crash_Date")
    .size()
)

# Highest crash day
ellis_peak_date = ellis_daily.idxmax()
ellis_peak_count = ellis_daily.max()

print("\nELLIS HIGHEST CRASH DAY")
print("Date:", ellis_peak_date.strftime("%B %d, %Y"))
print("Crashes:", ellis_peak_count)

print("\nEllis Top 10 Crash Days:")
print(
    ellis_daily
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(13, 6))

plt.plot(
    ellis_daily.index,
    ellis_daily.values
)

plt.scatter(
    ellis_peak_date,
    ellis_peak_count,
    s=80,
    zorder=5
)

plt.annotate(
    f"{ellis_peak_date.strftime('%b %d')}\n{ellis_peak_count} crashes",
    xy=(ellis_peak_date, ellis_peak_count),
    xytext=(15, 15),
    textcoords="offset points",
    arrowprops=dict(arrowstyle="->")
)

plt.title(
    "Daily Reported Crashes in Ellis County, 2025"
)

plt.xlabel("Date")
plt.ylabel("Number of Crashes")

plt.tight_layout()

chart_path = os.path.join(
    figures_folder,
    "06b_daily_crashes_ellis.png"
)

plt.savefig(
    chart_path,
    dpi=300,
    bbox_inches="tight"
)

print("\nChart saved:")
print(chart_path)

plt.show()


# WEATHER CONDITIONS BY COUNTY


weather_percent = pd.crosstab(
    crash_analysis["Weather_Condition"],
    crash_analysis["County"],
    normalize="columns"
).mul(100)

# Sort by the overall most common weather conditions
weather_order = (
    crash_analysis["Weather_Condition"]
    .value_counts()
    .index
)

weather_percent = weather_percent.reindex(weather_order)

plt.figure(figsize=(10, 7))

x = range(len(weather_percent))
bar_width = 0.35

plt.bar(
    [i - bar_width / 2 for i in x],
    weather_percent["Dallas"],
    width=bar_width,
    label="Dallas"
)

plt.bar(
    [i + bar_width / 2 for i in x],
    weather_percent["Ellis"],
    width=bar_width,
    label="Ellis"
)

plt.title(
    "Weather Conditions During Reported Crashes by County, 2025"
)

plt.xlabel("Weather Condition")
plt.ylabel("Percent of County Crashes")

plt.xticks(
    x,
    weather_percent.index,
    rotation=45,
    ha="right"
)

plt.legend()

plt.tight_layout()

chart_path = os.path.join(
    figures_folder,
    "07_weather_conditions.png"
)

plt.savefig(
    chart_path,
    dpi=300,
    bbox_inches="tight"
)

print("\nChart saved:")
print(chart_path)

plt.show()

# FIGURE 8: GEOGRAPHIC DISTRIBUTION OF CRASHES


location_data = crash_analysis.dropna(
    subset=["Latitude", "Longitude"]
)

print("\nLOCATION DATA")
print("Crashes with coordinates:", len(location_data))


plt.figure(figsize=(10, 8))


# Dallas County
dallas_locations = location_data[
    location_data["County"] == "Dallas"
]

plt.scatter(
    dallas_locations["Longitude"],
    dallas_locations["Latitude"],
    s=5,
    alpha=0.25,
    label="Dallas"
)


# Ellis County
ellis_locations = location_data[
    location_data["County"] == "Ellis"
]

plt.scatter(
    ellis_locations["Longitude"],
    ellis_locations["Latitude"],
    s=8,
    alpha=0.40,
    label="Ellis"
)


plt.title(
    "Geographic Distribution of Reported Crashes, 2025"
)

plt.xlabel("Longitude")
plt.ylabel("Latitude")

plt.legend()

plt.tight_layout()


chart_path = os.path.join(
    figures_folder,
    "08_geographic_crash_distribution.png"
)

plt.savefig(
    chart_path,
    dpi=300,
    bbox_inches="tight"
)

print("\nChart saved:")
print(chart_path)

plt.show()


# FIGURE 8A: DALLAS COUNTY CRASH DENSITY


dallas_locations = (
    crash_analysis[
        crash_analysis["County"] == "Dallas"
    ]
    .dropna(subset=["Latitude", "Longitude"])
)

plt.figure(figsize=(10, 8))

density = plt.hexbin(
    dallas_locations["Longitude"],
    dallas_locations["Latitude"],
    gridsize=60,
    mincnt=1,
    bins="log"
)

plt.colorbar(
    density,
    label="Crash Density"
)

plt.title(
    "Geographic Density of Reported Crashes in Dallas County, 2025"
)

plt.xlabel("Longitude")
plt.ylabel("Latitude")

plt.tight_layout()

chart_path = os.path.join(
    figures_folder,
    "08a_dallas_crash_density.png"
)

plt.savefig(
    chart_path,
    dpi=300,
    bbox_inches="tight"
)

print("\nChart saved:")
print(chart_path)

plt.show()


# FIGURE 8B: ELLIS COUNTY CRASH DENSITY


ellis_locations = (
    crash_analysis[
        crash_analysis["County"] == "Ellis"
    ]
    .dropna(subset=["Latitude", "Longitude"])
)

plt.figure(figsize=(10, 8))

density = plt.hexbin(
    ellis_locations["Longitude"],
    ellis_locations["Latitude"],
    gridsize=45,
    mincnt=1,
    bins="log"
)

plt.colorbar(
    density,
    label="Crash Density"
)

plt.title(
    "Geographic Density of Reported Crashes in Ellis County, 2025"
)

plt.xlabel("Longitude")
plt.ylabel("Latitude")

plt.tight_layout()

chart_path = os.path.join(
    figures_folder,
    "08b_ellis_crash_density.png"
)

plt.savefig(
    chart_path,
    dpi=300,
    bbox_inches="tight"
)

print("\nChart saved:")
print(chart_path)

plt.show()


#STREET MAP + CRASH DENSITY OVERLAY


import geopandas as gpd
import contextily as ctx



# PREPARE LOCATION DATA


location_data = crash_analysis.dropna(
    subset=["Latitude", "Longitude"]
).copy()


# Convert crash coordinates into geographic points
gdf = gpd.GeoDataFrame(
    location_data,
    geometry=gpd.points_from_xy(
        location_data["Longitude"],
        location_data["Latitude"]
    ),
    crs="EPSG:4326"
)


# Convert coordinates to Web Mercator
# This is the coordinate system used by web basemaps
gdf = gdf.to_crs(epsg=3857)


# DALLAS COUNTY STREET MAP


dallas_gdf = gdf[
    gdf["County"] == "Dallas"
]


fig, ax = plt.subplots(
    figsize=(11, 9)
)


# Crash density layer
dallas_heatmap = ax.hexbin(
    dallas_gdf.geometry.x,
    dallas_gdf.geometry.y,
    gridsize=50,
    mincnt=2,
    bins="log",
    alpha=0.35,
    zorder=2
)

# Add real street/highway basemap underneath
ctx.add_basemap(
    ax,
    source=ctx.providers.Esri.WorldStreetMap,
    zoom=10,
    zorder=1
)


# Density legend
plt.colorbar(
    dallas_heatmap,
    ax=ax,
    label="Crash Density"
)


ax.set_title(
    "Dallas County Crash Density Over Street Map, 2025"
)

ax.set_axis_off()


plt.tight_layout()


chart_path = os.path.join(
    figures_folder,
    "08c_dallas_street_heatmap.png"
)


plt.savefig(
    chart_path,
    dpi=300,
    bbox_inches="tight"
)


print("\nChart saved:")
print(chart_path)


plt.show()


# ELLIS COUNTY STREET MAP


ellis_gdf = gdf[
    gdf["County"] == "Ellis"
]


fig, ax = plt.subplots(
    figsize=(11, 9)
)


# Crash density layer
ellis_heatmap = ax.hexbin(
    ellis_gdf.geometry.x,
    ellis_gdf.geometry.y,
    gridsize=40,
    mincnt=2,
    bins="log",
    alpha=0.35,
    zorder=2
)

# Add real street/highway basemap underneath
ctx.add_basemap(
    ax,
    source=ctx.providers.Esri.WorldStreetMap,
    zoom=10,
    zorder=1
)


# Density legend
plt.colorbar(
    ellis_heatmap,
    ax=ax,
    label="Crash Density"
)


ax.set_title(
    "Ellis County Crash Density Over Street Map, 2025"
)

ax.set_axis_off()


plt.tight_layout()


chart_path = os.path.join(
    figures_folder,
    "08d_ellis_street_heatmap.png"
)


plt.savefig(
    chart_path,
    dpi=300,
    bbox_inches="tight"
)


print("\nChart saved:")
print(chart_path)


plt.show()

# ============================================================
# FIGURE 9: INTERSECTION CRASH PATTERNS BY COUNTY
# ============================================================

intersection_percent = (
    pd.crosstab(
        crash_analysis["At_Intrsct_Fl"],
        crash_analysis["County"],
        normalize="columns"
    )
    .mul(100)
    .reindex(["Y", "N"])
)

intersection_percent.index = [
    "At Intersection",
    "Not at Intersection"
]

plt.figure(figsize=(9, 6))

x = range(len(intersection_percent))
bar_width = 0.35

plt.bar(
    [i - bar_width / 2 for i in x],
    intersection_percent["Dallas"],
    width=bar_width,
    label="Dallas"
)

plt.bar(
    [i + bar_width / 2 for i in x],
    intersection_percent["Ellis"],
    width=bar_width,
    label="Ellis"
)

plt.title(
    "Intersection Location of Reported Crashes by County, 2025"
)

plt.xlabel("Crash Location")
plt.ylabel("Percent of County Crashes")

plt.xticks(
    x,
    intersection_percent.index
)

plt.legend()

plt.tight_layout()

chart_path = os.path.join(
    figures_folder,
    "09_intersection_crash_patterns.png"
)

plt.savefig(
    chart_path,
    dpi=300,
    bbox_inches="tight"
)

print("\nINTERSECTION CRASH PERCENTAGES")
print(intersection_percent.round(2))

print("\nChart saved:")
print(chart_path)

plt.show()

# ============================================================
# FIGURE 10A: DALLAS INTERSECTION CRASH MAP
# ============================================================

import geopandas as gpd
import contextily as ctx

intersection_data = crash_analysis[
    (crash_analysis["At_Intrsct_Fl"] == "Y") &
    (crash_analysis["Latitude"].notna()) &
    (crash_analysis["Longitude"].notna())
].copy()

intersection_gdf = gpd.GeoDataFrame(
    intersection_data,
    geometry=gpd.points_from_xy(
        intersection_data["Longitude"],
        intersection_data["Latitude"]
    ),
    crs="EPSG:4326"
).to_crs(epsg=3857)


# Dallas only
dallas_intersections = intersection_gdf[
    intersection_gdf["County"] == "Dallas"
]

fig, ax = plt.subplots(figsize=(11, 9))

dallas_intersections.plot(
    ax=ax,
    markersize=5,
    alpha=0.35,
    color="red"
)

ctx.add_basemap(
    ax,
    source=ctx.providers.Esri.WorldStreetMap,
    zoom=10
)

ax.set_title(
    "Dallas County Intersection Crash Locations, 2025"
)

ax.set_axis_off()

plt.tight_layout()

chart_path = os.path.join(
    figures_folder,
    "10a_dallas_intersection_crash_map.png"
)

plt.savefig(
    chart_path,
    dpi=300,
    bbox_inches="tight"
)

print("\nChart saved:")
print(chart_path)

plt.show()

# ============================================================
# FIGURE 10B: ELLIS INTERSECTION CRASH MAP
# ============================================================

ellis_intersections = intersection_gdf[
    intersection_gdf["County"] == "Ellis"
]

fig, ax = plt.subplots(figsize=(11, 9))

ellis_intersections.plot(
    ax=ax,
    markersize=10,
    alpha=0.45,
    color="red"
)

ctx.add_basemap(
    ax,
    source=ctx.providers.Esri.WorldStreetMap,
    zoom=10
)

ax.set_title(
    "Ellis County Intersection Crash Locations, 2025"
)

ax.set_axis_off()

plt.tight_layout()

chart_path = os.path.join(
    figures_folder,
    "10b_ellis_intersection_crash_map.png"
)

plt.savefig(
    chart_path,
    dpi=300,
    bbox_inches="tight"
)

print("\nChart saved:")
print(chart_path)

plt.show()

# ============================================================
# FIGURE 10A / 10B: TOP 20 INTERSECTIONS MAPS
# ============================================================

import pandas as pd
import geopandas as gpd
import contextily as ctx
import matplotlib.pyplot as plt
import os


# ------------------------------------------------------------
# LOAD TOP-20 INTERSECTION FILES
# ------------------------------------------------------------

output_folder = (
    "/Users/kristalestrada/Desktop/"
    "TX_Crash_Project/outputs"
)

figures_folder = (
    "/Users/kristalestrada/Desktop/"
    "TX_Crash_Project/outputs/figures"
)

os.makedirs(figures_folder, exist_ok=True)

top20_dallas = pd.read_csv(
    os.path.join(output_folder, "top20_dallas_intersections.csv")
)

top20_ellis = pd.read_csv(
    os.path.join(output_folder, "top20_ellis_intersections.csv")
)


# ------------------------------------------------------------
# FUNCTION TO MAP TOP INTERSECTIONS
# ------------------------------------------------------------

def plot_top_intersections_map(top_df, county_name, file_name, zoom_level):
    gdf = gpd.GeoDataFrame(
        top_df,
        geometry=gpd.points_from_xy(
            top_df["Longitude"],
            top_df["Latitude"]
        ),
        crs="EPSG:4326"
    ).to_crs(epsg=3857)

    fig, ax = plt.subplots(figsize=(11, 9))

    scatter = ax.scatter(
        gdf.geometry.x,
        gdf.geometry.y,
        s=gdf["Crash_Count"] * 15,
        c=gdf["Crash_Count"],
        alpha=0.85,
        zorder=2
    )

    ctx.add_basemap(
        ax,
        source=ctx.providers.Esri.WorldStreetMap,
        zoom=zoom_level,
        zorder=1
    )

    plt.colorbar(
        scatter,
        ax=ax,
        label="Crash Count"
    )

    # Put RANK number on each point
    for _, row in gdf.iterrows():
        ax.text(
            row.geometry.x,
            row.geometry.y,
            str(int(row["Rank"])),
            ha="center",
            va="center",
            fontsize=8,
            bbox=dict(
                boxstyle="circle,pad=0.25",
                fc="white",
                ec="black",
                alpha=0.9
            ),
            zorder=3
        )

    ax.set_title(
        f"Top 20 Crash Intersections in {county_name} County, 2025"
    )

    ax.set_axis_off()

    plt.tight_layout()

    chart_path = os.path.join(
        figures_folder,
        file_name
    )

    plt.savefig(
        chart_path,
        dpi=300,
        bbox_inches="tight"
    )

    print("\nChart saved:")
    print(chart_path)

    plt.show()


# ------------------------------------------------------------
# DALLAS MAP
# ------------------------------------------------------------

plot_top_intersections_map(
    top20_dallas,
    "Dallas",
    "10a_top20_dallas_intersections_map.png",
    zoom_level=10
)


# ------------------------------------------------------------
# ELLIS MAP
# ------------------------------------------------------------

plot_top_intersections_map(
    top20_ellis,
    "Ellis",
    "10b_top20_ellis_intersections_map.png",
    zoom_level=10
)

# ============================================================
# FIGURE 11: RED OAK INTERSECTION HOTSPOT ZOOM
# ============================================================

# All Red Oak crashes that occurred at intersections
red_oak_crashes = crash_analysis[
    (crash_analysis["City"] == "RED OAK") &
    (crash_analysis["At_Intrsct_Fl"] == "Y") &
    (crash_analysis["Latitude"].notna()) &
    (crash_analysis["Longitude"].notna())
].copy()


# Convert all Red Oak intersection crashes to GeoDataFrame
red_oak_gdf = gpd.GeoDataFrame(
    red_oak_crashes,
    geometry=gpd.points_from_xy(
        red_oak_crashes["Longitude"],
        red_oak_crashes["Latitude"]
    ),
    crs="EPSG:4326"
).to_crs(epsg=3857)


# Pull only Red Oak intersections from the Ellis Top-20 table
red_oak_top = top20_ellis[
    top20_ellis["City"] == "RED OAK"
].copy()


red_oak_top_gdf = gpd.GeoDataFrame(
    red_oak_top,
    geometry=gpd.points_from_xy(
        red_oak_top["Longitude"],
        red_oak_top["Latitude"]
    ),
    crs="EPSG:4326"
).to_crs(epsg=3857)


# ------------------------------------------------------------
# CREATE MAP
# ------------------------------------------------------------

fig, ax = plt.subplots(
    figsize=(11, 9)
)


# All intersection crashes in Red Oak
red_oak_gdf.plot(
    ax=ax,
    markersize=12,
    alpha=0.20,
    color="gray",
    zorder=2
)


# Highlight top intersections
scatter = ax.scatter(
    red_oak_top_gdf.geometry.x,
    red_oak_top_gdf.geometry.y,
    s=red_oak_top_gdf["Crash_Count"] * 25,
    c=red_oak_top_gdf["Crash_Count"],
    alpha=0.85,
    edgecolors="black",
    zorder=3
)


# Add crash count directly on each hotspot
for _, row in red_oak_top_gdf.iterrows():

    ax.text(
        row.geometry.x,
        row.geometry.y,
        str(int(row["Crash_Count"])),
        ha="center",
        va="center",
        fontsize=9,
        fontweight="bold",
        bbox=dict(
            boxstyle="circle,pad=0.25",
            fc="white",
            ec="black",
            alpha=0.9
        ),
        zorder=4
    )


# ------------------------------------------------------------
# ZOOM TO RED OAK
# ------------------------------------------------------------

xmin, ymin, xmax, ymax = red_oak_gdf.total_bounds

x_margin = (xmax - xmin) * 0.10
y_margin = (ymax - ymin) * 0.10

ax.set_xlim(
    xmin - x_margin,
    xmax + x_margin
)

ax.set_ylim(
    ymin - y_margin,
    ymax + y_margin
)


# Add street map underneath
ctx.add_basemap(
    ax,
    source=ctx.providers.Esri.WorldStreetMap,
    zoom=13,
    zorder=1
)


plt.colorbar(
    scatter,
    ax=ax,
    label="Crashes at Intersection"
)


ax.set_title(
    "Red Oak Intersection Crash Hotspots, 2025"
)

ax.set_axis_off()

plt.tight_layout()


chart_path = os.path.join(
    figures_folder,
    "11_red_oak_intersection_hotspots.png"
)


plt.savefig(
    chart_path,
    dpi=300,
    bbox_inches="tight"
)


print("\nRED OAK TOP INTERSECTIONS")

print(
    red_oak_top[
        [
            "Rank",
            "Intersection_Name",
            "Crash_Count"
        ]
    ].to_string(index=False)
)


print("\nChart saved:")
print(chart_path)

plt.show()

# ============================================================
# FIGURE 12: RED OAK CONSTRUCTION ZONE CONCENTRATION
# ============================================================

categories = [
    "All Red Oak\nReported Crashes",
    "All Red Oak\nIntersection Crashes",
    "Top Red Oak\nHotspot Intersections"
]

construction_percentages = [
    41.16,
    50.00,
    60.98
]


fig, ax = plt.subplots(
    figsize=(9, 6)
)


bars = ax.bar(
    categories,
    construction_percentages
)


# Add percentage labels
for bar, value in zip(
    bars,
    construction_percentages
):
    ax.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + 1,
        f"{value:.2f}%",
        ha="center",
        fontsize=11
    )


ax.set_title(
    "Construction-Zone Share of Reported Crashes in Red Oak, 2025"
)

ax.set_ylabel(
    "Percent of Reported Crashes"
)

ax.set_ylim(
    0,
    70
)

plt.tight_layout()


chart_path = os.path.join(
    figures_folder,
    "12_red_oak_construction_concentration.png"
)


plt.savefig(
    chart_path,
    dpi=300,
    bbox_inches="tight"
)


print("\nChart saved:")
print(chart_path)

plt.show()

# ============================================================
# FIGURE 13: REPORTED CRASH OUTCOME RATES BY COUNTY
# ============================================================

outcome_data = []

for county in ["Dallas", "Ellis"]:

    county_data = crash_analysis[
        crash_analysis["County"] == county
    ]

    total_crashes = len(county_data)

    injury_rate = (
        (county_data["Tot_Injry_Cnt"] > 0).sum()
        / total_crashes
        * 100
    )

    serious_rate = (
        (county_data["Sus_Serious_Injry_Cnt"] > 0).sum()
        / total_crashes
        * 100
    )

    fatal_rate = (
        (county_data["Crash_Fatal_Fl"] == "Y").sum()
        / total_crashes
        * 100
    )

    outcome_data.append({
        "County": county,
        "Any Injury": injury_rate,
        "Serious Injury": serious_rate,
        "Fatal": fatal_rate
    })


outcome_df = pd.DataFrame(outcome_data)

print("\nREPORTED CRASH OUTCOME RATES")
print(outcome_df.round(2))


# ------------------------------------------------------------
# CREATE CHART
# ------------------------------------------------------------

categories = [
    "Any Injury",
    "Serious Injury",
    "Fatal"
]

x = range(len(categories))

bar_width = 0.35


fig, ax = plt.subplots(
    figsize=(9, 6)
)


dallas_bars = ax.bar(
    [i - bar_width / 2 for i in x],
    outcome_df.loc[
        outcome_df["County"] == "Dallas",
        categories
    ].values[0],
    width=bar_width,
    label="Dallas"
)


ellis_bars = ax.bar(
    [i + bar_width / 2 for i in x],
    outcome_df.loc[
        outcome_df["County"] == "Ellis",
        categories
    ].values[0],
    width=bar_width,
    label="Ellis"
)


# Add percentage labels
ax.bar_label(
    dallas_bars,
    fmt="%.2f%%",
    padding=3
)

ax.bar_label(
    ellis_bars,
    fmt="%.2f%%",
    padding=3
)


ax.set_title(
    "Reported Crash Injury and Fatality Rates by County, 2025"
)

ax.set_ylabel(
    "Percent of Reported Crashes"
)

ax.set_xticks(
    list(x)
)

ax.set_xticklabels(
    categories
)

ax.legend()

ax.set_ylim(
    0,
    38
)


plt.tight_layout()


chart_path = os.path.join(
    figures_folder,
    "13_reported_crash_outcome_rates.png"
)


plt.savefig(
    chart_path,
    dpi=300,
    bbox_inches="tight"
)


print("\nChart saved:")
print(chart_path)

plt.show()