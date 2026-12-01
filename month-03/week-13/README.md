# Week 13: Batch Processing with Error Handling and Logging

## What this folder contains

This folder contains my Week 13 GeoDev Lab exercises on batch processing, file handling, error handling, logging, and automating geospatial workflows using Python.

The exercises focus on processing multiple geospatial files in a folder, handling errors that may occur during processing, logging processing activities, and generating summary reports.

## Guided exercises

- `paths_demo.py`: Demonstrates working with file paths and folder structures using Python.
- `batch_convert.py`: Explores batch conversion of geospatial files and processing multiple datasets programmatically.

## Guided exercise outputs

- `batch_summary.csv`: Summary of the guided batch processing results.
- `batch_run.log`: Log file containing the processing activities, errors, and execution details from the guided exercise.

## Independent challenge

### `my_batch.py`

My independent challenge focuses on batch reprojecting geospatial layers from one Coordinate Reference System (CRS) to another.

The script processes geospatial files contained in an input folder, reprojects them to the appropriate UTM coordinate reference system, and saves the converted datasets as GeoPackages in an output folder.

The script was designed to:

- Process multiple geospatial files in a folder.
- Reproject spatial layers to the selected UTM coordinate reference system.
- Save converted datasets as GeoPackages.
- Skip existing output files unless `OVERWRITE = True`.
- Handle processing errors using `try` and `except`.
- Log processing activities, successes, skips, and errors.
- Generate a summary CSV report of the batch processing results.

## Independent challenge outputs

- `my_batch.py`: Python script for batch reprojecting geospatial layers.
- `reprojection_summary.csv`: Summary of the reprojected files, processing status, and results.
- `reprojection.log`: Log file containing the processing activities, successes, skips, and errors from the reprojection workflow.
- Reprojected GeoPackages: Converted spatial datasets saved in the output folder.

## How to run it

From the repository root, run:

```bash
uv run month-03/week-13/my_batch.py
```

The script processes the files in the configured input folder and saves the converted GeoPackages, summary CSV, and log file in the designated output locations.

## What I found

This week focused on automating geospatial data processing using Python. I explored how to work with file paths, process multiple datasets in a folder, and structure scripts for batch operations.

For my independent challenge, I worked on batch reprojecting geospatial layers from their original coordinate reference systems to a suitable UTM coordinate reference system. Instead of manually reprojecting each layer individually, I used Python to automate the process of reading, reprojecting, and saving multiple datasets.

I also explored how error handling and logging can make geospatial processing scripts more reliable by recording processing activities, identifying failed files, and providing a summary of the results.

## What went wrong and how I fixed it

Batch processing multiple geospatial datasets can introduce errors due to missing files, unsupported file formats, invalid geometries, missing CRS information, or issues during reprojection.

To make the script more reliable, I implemented error handling using `try` and `except` blocks so that an error with one file would not stop the processing of other files.

I also used logging to record the processing status of individual files and generated a summary CSV to review the results of the batch operation.

## Methodological limitation

The accuracy of the reprojection depends on the original CRS information being correctly defined and on the selection of an appropriate target CRS for the datasets.

Datasets without valid CRS information may require manual investigation before they can be accurately reprojected. Reprojection also changes the coordinate representation of spatial features but does not improve the positional accuracy of the original data.

## What I learned

- How to work with file paths and folders using Python.
- How to automate processing of multiple geospatial datasets.
- How to reproject spatial layers from one CRS to another.
- How to save reprojected datasets as GeoPackages.
- How to use `try` and `except` for error handling.
- How to log processing activities and errors.
- How to skip existing outputs and control overwriting.
- How to generate summary CSV reports.
- How to structure scripts for repeatable geospatial workflows.
- The importance of error handling and logging in geospatial automation.