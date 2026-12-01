
"""
BATCH REPROJECTION OF GIS VECTOR LAYERS

Description:
This script reads GIS vector files from the processed folder,
reprojects each layer into a selected UTM coordinate reference
system, and saves the results as GeoPackage files.

How to run:
1. Place your GIS files in the processed folder.
2. Set the correct TARGET_CRS below.
3. Install GeoPandas if it is not already installed.
4. Run this script using Python.

Author: Abdulsamad Olasunkanmi
"""

# ============================================================
# SETTINGS
# ============================================================

import os
import logging
import csv
from glob import glob
from pathlib import Path

import geopandas as gpd
from pyproj import CRS

INPUT_FOLDER = Path(
    r"C:\Users\USER\Documents\geodev-lab-project\data\processed"
)

OUTPUT_FOLDER = INPUT_FOLDER / "reprojected"

# CHANGE THIS TO THE CORRECT UTM EPSG CODE FOR YOUR STUDY AREA
TARGET_CRS = "EPSG:32631"

OVERWRITE = False

WEEK_FOLDER = Path(__file__).resolve().parent

SUMMARY_CSV = WEEK_FOLDER / "reprojection_summary.csv"

LOG_FILE = WEEK_FOLDER / "reprojection.log"

SUPPORTED_EXTENSIONS = (".shp", ".gpkg", ".geojson", ".json")


# ============================================================
# FUNCTION 1: REPROJECT ONE GIS LAYER
# ============================================================

def reproject_layer(input_file, target_crs):
    """
    Read one GIS file, reproject it and save it as a GeoPackage.
    """

    input_file = Path(input_file)

    # Read the input GIS layer
    layer = gpd.read_file(input_file)

    # Check whether the input layer has a CRS
    if layer.crs is None:
        raise ValueError(
            f"The input file has no CRS: {input_file.name}"
        )

    # Reproject the layer
    reprojected_layer = layer.to_crs(target_crs)

    # Create output filename
    output_file = OUTPUT_FOLDER / (
        input_file.stem + ".gpkg"
    )

    # Save the reprojected layer
    reprojected_layer.to_file(
        output_file,
        driver="GPKG",
        layer=input_file.stem
    )

    return output_file


# ============================================================
# FUNCTION 2: SAVE SUMMARY CSV
# ============================================================

def save_summary(results):
    """
    Save processing results into a CSV summary file.
    """

    with open(
        SUMMARY_CSV,
        "w",
        newline="",
        encoding="utf-8"
    ) as csvfile:

        fieldnames = [
            "input_file",
            "output_file",
            "status",
            "message"
        ]

        writer = csv.DictWriter(
            csvfile,
            fieldnames=fieldnames
        )

        writer.writeheader()

        writer.writerows(results)


# ============================================================
# MAIN PROCESSING FUNCTION
# ============================================================

def main():

    # Set up logging
    logging.basicConfig(
        filename=LOG_FILE,
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        force=True
    )

    logging.info("Starting batch reprojection.")

    # Check input folder
    if not INPUT_FOLDER.is_dir():
        raise FileNotFoundError(
            f"Input folder does not exist: {INPUT_FOLDER}"
        )

    # Check target CRS
    if TARGET_CRS == "REPLACE_WITH_UTM_EPSG":
        raise ValueError(
            "Please enter the correct UTM EPSG code in TARGET_CRS."
        )

    target_crs = CRS.from_user_input(TARGET_CRS)

    # Create output folder
    OUTPUT_FOLDER.mkdir(
        parents=True,
        exist_ok=True
    )

    # Store processing results
    results = []

    # Find and sort files in the input folder
    input_files = sorted(glob(str(INPUT_FOLDER / "*")))

    # Filter supported GIS files
    input_files = [
        file for file in input_files
        if Path(file).suffix.lower() in SUPPORTED_EXTENSIONS
    ]

    if not input_files:
        raise FileNotFoundError(
            "No supported GIS files were found in the input folder."
        )

    # Loop through every GIS file
    for input_file in input_files:

        input_path = Path(input_file)

        output_file = OUTPUT_FOLDER / (
            input_path.stem + ".gpkg"
        )

        try:

            # Skip existing outputs unless OVERWRITE is True
            if output_file.exists() and not OVERWRITE:

                logging.info(
                    f"Skipped existing output: {output_file.name}"
                )

                results.append({
                    "input_file": input_path.name,
                    "output_file": output_file.name,
                    "status": "SKIPPED",
                    "message": "Output already exists"
                })

                continue

            # Reproject the GIS layer
            saved_file = reproject_layer(
                input_path,
                target_crs
            )

            logging.info(
                f"Successfully reprojected: {input_path.name}"
            )

            results.append({
                "input_file": input_path.name,
                "output_file": saved_file.name,
                "status": "SUCCESS",
                "message": "Reprojection completed"
            })

        except Exception as error:

            # Record errors and continue with the next file
            logging.error(
                f"Error processing {input_path.name}: {error}"
            )

            results.append({
                "input_file": input_path.name,
                "output_file": output_file.name,
                "status": "FAILED",
                "message": str(error)
            })

            continue

    # Save summary CSV
    save_summary(results)

    logging.info("Batch reprojection completed.")

    print("\nBATCH REPROJECTION COMPLETED")
    print("--------------------------------")
    print(f"Total files: {len(input_files)}")
    print(f"Successful: {sum(r['status'] == 'SUCCESS' for r in results)}")
    print(f"Skipped: {sum(r['status'] == 'SKIPPED' for r in results)}")
    print(f"Failed: {sum(r['status'] == 'FAILED' for r in results)}")
    print(f"Output folder: {OUTPUT_FOLDER}")
    print(f"Summary CSV: {SUMMARY_CSV}")
    print(f"Log file: {LOG_FILE}")


# ============================================================
# RUN THE SCRIPT
# ============================================================

if __name__ == "__main__":
    main()