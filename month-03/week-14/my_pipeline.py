from pathlib import Path
import os
import warnings

import geopandas as gpd
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from my_ward_tools import (
    load_layer,
    prepare,
    clean_lga_name,
    count_points,
    nearest_distance_km,
    percent_beyond,
    zonal_mean,
)


# ==================================================
# 1. PROJECT CONFIGURATION
# ==================================================

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "outputs"

OUTPUT_DIR.mkdir(
    parents=True,
    exist_ok=True
)

REQUIRED_INPUT_NAMES = [
    "Oyo_LGA_Boundaries.gpkg",
    "Oyo_State_Shp.gpkg",
    "GRID3_NGA_health_facility_v3_0.gpkg",
    "lga_pop_total_scaled.csv",
    "oyo_dem.tif",
]


def find_raw_directory():
    """Find the directory containing all required datasets."""

    search_roots = [
        BASE_DIR,
        *BASE_DIR.parents
    ]

    excluded_folders = {
        ".venv",
        "venv",
        ".git",
        "__pycache__",
        "node_modules",
        ".pytest_cache",
        ".mypy_cache"
    }

    for search_root in search_roots:

        # Check likely locations first.
        likely_locations = [
            search_root / "data" / "raw",
            search_root / "raw",
            search_root
        ]

        for folder in likely_locations:

            if folder.is_dir() and all(
                (folder / name).is_file()
                for name in REQUIRED_INPUT_NAMES
            ):
                return folder

        # Search subdirectories.
        for current_folder, subfolders, filenames in os.walk(
            search_root
        ):

            subfolders[:] = [
                folder for folder in subfolders
                if folder not in excluded_folders
            ]

            if all(
                name in filenames
                for name in REQUIRED_INPUT_NAMES
            ):
                return Path(current_folder)

    raise FileNotFoundError(
        "Could not find a folder containing all five "
        "required input datasets."
    )


RAW_DIR = find_raw_directory()

BOUNDARY_FILE = (
    RAW_DIR / "Oyo_LGA_Boundaries.gpkg"
)

STATE_FILE = (
    RAW_DIR / "Oyo_State_Shp.gpkg"
)

FACILITIES_FILE = (
    RAW_DIR / "GRID3_NGA_health_facility_v3_0.gpkg"
)

POPULATION_FILE = (
    RAW_DIR / "lga_pop_total_scaled.csv"
)

DEM_FILE = (
    RAW_DIR / "oyo_dem.tif"
)

WORKING_CRS = "EPSG:32631"

REACH_DISTANCE_M = 2000

print("SCRIPT LOCATION:", Path(__file__).resolve())
print("DATA DIRECTORY FOUND:", RAW_DIR.resolve())
print("OUTPUT DIRECTORY:", OUTPUT_DIR.resolve())


# ==================================================
# 2. LOAD DATA
# ==================================================

def load_data():
    """Load all project datasets."""

    print("\nSTAGE 1: LOADING DATA")

    required_files = [
        BOUNDARY_FILE,
        STATE_FILE,
        FACILITIES_FILE,
        POPULATION_FILE,
        DEM_FILE
    ]

    missing_files = [
        path for path in required_files
        if not path.is_file()
    ]

    if missing_files:

        for path in missing_files:
            print("MISSING:", path)

        raise FileNotFoundError(
            "One or more required input files are missing."
        )

    print("All five required input files were found.")

    # Load LGA polygons.
    lga = load_layer(
        BOUNDARY_FILE
    )

    # Load Oyo State boundary.
    state = load_layer(
        STATE_FILE
    )

    # Load facilities and remove records with missing geometries.
    facilities = load_layer(
        FACILITIES_FILE,
        drop_missing_geometry=True
    )

    # Load population table.
    population = pd.read_csv(
        POPULATION_FILE
    )

    print("\nDATASET SUMMARY")

    print("LGA polygons:", len(lga))
    print("State boundary features:", len(state))
    print("Valid facility records:", len(facilities))
    print("Population records:", len(population))

    return lga, state, facilities, population


# ==================================================
# 3. PREPARE DATA
# ==================================================

def prepare_data(
    lga,
    state,
    facilities,
    population
):
    """Filter, reproject and join input datasets."""

    print("\nSTAGE 2: PREPARING DATA")

    # Check required columns before filtering.
    required_lga = {
        "adm2_name"
    }

    required_population = {
        "lganame",
        "statename",
        "population"
    }

    required_facilities = {
        "state_standard",
        "lga_standard"
    }

    if not required_lga.issubset(lga.columns):
        raise ValueError(
            "Required LGA boundary columns are missing."
        )

    if not required_population.issubset(population.columns):
        raise ValueError(
            "Required population columns are missing."
        )

    if not required_facilities.issubset(facilities.columns):
        raise ValueError(
            "Required health facility columns are missing."
        )

    # ------------------------------------------------
    # Filter population to Oyo State.
    # ------------------------------------------------

    population["statename"] = (
        population["statename"]
        .fillna("")
        .astype(str)
        .str.strip()
    )

    population = population[
        population["statename"].str.upper() == "OYO"
    ].copy()

    # ------------------------------------------------
    # Filter healthcare facilities to Oyo State.
    # ------------------------------------------------

    facilities["state_standard"] = (
        facilities["state_standard"]
        .fillna("")
        .astype(str)
        .str.strip()
    )

    facilities = facilities[
        facilities["state_standard"].str.upper() == "OYO"
    ].copy()

    if facilities.empty:
        raise ValueError(
            "No healthcare facilities were found for Oyo State."
        )

    # ------------------------------------------------
    # Check missing LGA names.
    # ------------------------------------------------

    if lga["adm2_name"].isna().any():
        raise ValueError(
            "Some boundary LGA names are missing."
        )

    if population["lganame"].isna().any():
        raise ValueError(
            "Some population LGA names are missing."
        )

    if facilities["lga_standard"].isna().any():
        warnings.warn(
            "Some facility records have missing LGA names."
        )

    # ------------------------------------------------
    # Reproject spatial datasets.
    # ------------------------------------------------

    lga = prepare(
        lga,
        WORKING_CRS
    )

    facilities = prepare(
        facilities,
        WORKING_CRS
    )

    # ------------------------------------------------
    # Standardize LGA names.
    # ------------------------------------------------

    lga["lga_name_clean"] = (
        lga["adm2_name"].apply(clean_lga_name)
    )

    population["lga_name_clean"] = (
        population["lganame"].apply(clean_lga_name)
    )

    facilities["lga_name_clean"] = (
        facilities["lga_standard"]
        .fillna("")
        .apply(clean_lga_name)
    )

    # ------------------------------------------------
    # Check duplicate LGA names.
    # ------------------------------------------------

    if lga["lga_name_clean"].duplicated().any():
        raise ValueError(
            "Duplicate LGA names in boundary dataset."
        )

    if population["lga_name_clean"].duplicated().any():
        raise ValueError(
            "Duplicate LGA names in population data."
        )

    # ------------------------------------------------
    # Validate population values.
    # ------------------------------------------------

    population["population"] = pd.to_numeric(
        population["population"],
        errors="coerce"
    )

    if population["population"].isna().any():
        raise ValueError(
            "Population contains missing or non-numeric values."
        )

    if (population["population"] < 0).any():
        raise ValueError(
            "Population contains negative values."
        )

    # ------------------------------------------------
    # Check LGA name matching.
    # ------------------------------------------------

    boundary_names = set(
        lga["lga_name_clean"]
    )

    population_names = set(
        population["lga_name_clean"]
    )

    if boundary_names != population_names:

        missing_population = (
            boundary_names - population_names
        )

        extra_population = (
            population_names - boundary_names
        )

        raise ValueError(
            "Boundary and population LGA names do not match.\n"
            f"Missing population LGAs: {missing_population}\n"
            f"Extra population LGAs: {extra_population}"
        )

    # ------------------------------------------------
    # Join population to LGA polygons.
    # ------------------------------------------------

    population_table = population[
        ["lga_name_clean", "population"]
    ]

    lga = lga.merge(
        population_table,
        on="lga_name_clean",
        how="left",
        validate="one_to_one"
    )

    # ------------------------------------------------
    # Calculate LGA area.
    # ------------------------------------------------

    lga["area_km2"] = (
        lga.geometry.area / 1_000_000
    ).round(2)

    # ------------------------------------------------
    # Check facility LGA names.
    # ------------------------------------------------

    facility_names = set(
        facilities.loc[
            facilities["lga_name_clean"] != "",
            "lga_name_clean"
        ]
    )

    unknown_facility_lgas = (
        facility_names - boundary_names
    )

    if unknown_facility_lgas:
        warnings.warn(
            "Facility dataset contains unexpected LGA names: "
            f"{sorted(unknown_facility_lgas)}"
        )

    print("\nPREPARATION SUMMARY")

    print("Oyo facilities:", len(facilities))
    print("Oyo population records:", len(population))
    print("Prepared LGA polygons:", len(lga))

    return lga, facilities


# ==================================================
# 4. ANALYSE DATA
# ==================================================

def analyse_data(lga, facilities):
    """Calculate healthcare accessibility indicators."""

    print("\nSTAGE 3: ANALYSING DATA")

    # Indicator 1: Facility count per LGA.
    lga, unassigned = count_points(
        lga,
        facilities
    )

    print(
        "Facilities not assigned to an LGA:",
        unassigned
    )

    # Indicator 2: Population.
    # Already joined to the LGA polygons.

    # Indicator 3: People per healthcare facility.
    lga["people_per_facility"] = np.where(
        lga["facility_count"] > 0,
        lga["population"] / lga["facility_count"],
        np.nan
    )

    lga["people_per_facility"] = (
        lga["people_per_facility"].round(2)
    )

    # Indicator 4: Nearest facility distance.
    lga = nearest_distance_km(
        lga,
        facilities
    )

    # Indicator 5: Percentage of land beyond 2 km.
    lga = percent_beyond(
        lga,
        facilities,
        REACH_DISTANCE_M
    )

    # Indicator 6: Mean elevation.
    lga = zonal_mean(
        lga,
        DEM_FILE,
        out_col="mean_elevation_m"
    )

    print("All six indicators calculated.")

    return lga, unassigned


# ==================================================
# 5. QUALITY CHECKS
# ==================================================

def check_results(lga, unassigned):
    """Check analysis results and issue warnings."""

    print("\nSTAGE 4: QUALITY CHECKS")

    # Check 1: Expected number of LGAs.
    if len(lga) != 33:

        warnings.warn(
            f"Expected 33 LGAs, but found {len(lga)}."
        )

    else:
        print(
            "PASS: All 33 LGA polygons are present."
        )

    # Check 2: Missing population values.
    missing_population = (
        lga["population"].isna().sum()
    )

    if missing_population > 0:

        warnings.warn(
            f"{missing_population} LGAs have missing population."
        )

    else:
        print(
            "PASS: Population available for all LGAs."
        )

    # Check 3: Facility assignment.
    if unassigned > 0:

        warnings.warn(
            f"{unassigned} facilities were not assigned "
            "to any LGA."
        )

    else:
        print(
            "PASS: All facilities assigned to an LGA."
        )

    # Check 4: Zero facility counts.
    zero_facilities = (
        lga["facility_count"] == 0
    ).sum()

    if zero_facilities > 0:

        warnings.warn(
            f"{zero_facilities} LGAs have zero mapped facilities."
        )

    else:
        print(
            "PASS: Every LGA has at least one mapped facility."
        )

    # Check 5: Coverage percentages.
    invalid_coverage = (
        (lga["pct_area_beyond_2km"] < 0) |
        (lga["pct_area_beyond_2km"] > 100)
    ).sum()

    if invalid_coverage > 0:

        warnings.warn(
            "Coverage percentages outside the 0–100 range."
        )

    else:
        print(
            "PASS: Coverage percentages are within 0–100."
        )

    # Check 6: Missing elevation values.
    missing_elevation = (
        lga["mean_elevation_m"].isna().sum()
    )

    if missing_elevation > 0:

        warnings.warn(
            f"{missing_elevation} LGAs have missing DEM values."
        )

    else:
        print(
            "PASS: Mean elevation calculated for all LGAs."
        )

    # Check 7: Invalid or empty geometries.
    invalid_geometry = (
        (~lga.geometry.is_valid) |
        (lga.geometry.is_empty) |
        (lga.geometry.isna())
    ).sum()

    if invalid_geometry > 0:

        warnings.warn(
            f"{invalid_geometry} invalid or empty LGA geometries."
        )

    else:
        print(
            "PASS: All LGA geometries are valid."
        )

    print("\nQUALITY CHECKS COMPLETED.")


# ==================================================
# 6. EXPORT RESULTS
# ==================================================

def export_results(lga):
    """Export GeoPackage, CSV and PNG map."""

    print("\nSTAGE 5: EXPORTING RESULTS")

    # ------------------------------------------------
    # Export GeoPackage.
    # ------------------------------------------------

    gpkg_path = (
        OUTPUT_DIR / "oyo_healthcare_accessibility.gpkg"
    )

    lga.to_file(
        gpkg_path,
        layer="lga_accessibility",
        driver="GPKG",
        index=False
    )

    # ------------------------------------------------
    # Export CSV.
    # ------------------------------------------------

    csv_path = (
        OUTPUT_DIR / "lga_accessibility_indicators.csv"
    )

    lga.drop(
        columns="geometry"
    ).to_csv(
        csv_path,
        index=False
    )

    # ------------------------------------------------
    # Create facility count map.
    # ------------------------------------------------

    fig, ax = plt.subplots(
        figsize=(11, 9)
    )

    lga.plot(
        column="facility_count",
        cmap="YlOrRd",
        linewidth=0.5,
        edgecolor="black",
        legend=True,
        ax=ax,
        legend_kwds={
            "label": "Number of healthcare facilities",
            "shrink": 0.7
        }
    )

    ax.set_title(
        "Distribution of Healthcare Facilities "
        "Across Oyo State LGAs",
        fontsize=14,
        pad=15
    )

    ax.set_axis_off()

    plt.tight_layout()

    map_path = (
        OUTPUT_DIR / "healthcare_facility_count.png"
    )

    plt.savefig(
        map_path,
        dpi=300,
        bbox_inches="tight"
    )

    plt.close(fig)

    print("\nEXPORTED FILES")

    print("GeoPackage:", gpkg_path)
    print("CSV:", csv_path)
    print("PNG map:", map_path)


# ==================================================
# 7. MAIN PIPELINE
# ==================================================

def main():

    print("=" * 55)
    print("HEALTHCARE ACCESSIBILITY ANALYSIS")
    print("OYO STATE, NIGERIA")
    print("=" * 55)

    # Stage 1: Load datasets.
    lga, state, facilities, population = load_data()

    # Stage 2: Prepare datasets.
    lga, facilities = prepare_data(
        lga,
        state,
        facilities,
        population
    )

    # Stage 3: Calculate indicators.
    lga, unassigned = analyse_data(
        lga,
        facilities
    )

    # Stage 4: Run quality checks.
    check_results(
        lga,
        unassigned
    )

    # Stage 5: Export results.
    export_results(lga)

    print("\nPIPELINE COMPLETED SUCCESSFULLY.")


if __name__ == "__main__":
    main()