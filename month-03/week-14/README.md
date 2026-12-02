
# Week 14: Healthcare Accessibility Analysis Pipeline

## 1. Project Overview

This folder contains my Week 14 Python pipeline project for analysing healthcare accessibility across the 33 Local Government Areas (LGAs) in Oyo State, Nigeria.

The project combines GeoPandas, Rasterio, NumPy and other Python tools to automate the processing and analysis of health facility locations, administrative boundaries, population data and elevation data.

The objective is to develop a reusable and automated geospatial workflow that calculates healthcare accessibility indicators and identifies areas with limited spatial coverage.

## 2. Project Structure and Pipeline Files

The pipeline consists of two main Python scripts:

| File | Description |
|---|---|
| `my_pipeline.py` | Main pipeline script. Automates data discovery, loading, preparation, analysis, validation and export of healthcare accessibility results. |
| `my_ward_tools.py` | Contains reusable functions for loading and validating spatial datasets, reprojecting layers, standardising LGA names, counting facilities, calculating nearest distances, analysing coverage gaps and extracting mean elevation from raster data. |

## 3. Input Datasets

The pipeline uses the following datasets:

| Dataset | Description | Format |
|---|---|---|
| `Oyo_LGA_Boundaries.gpkg` | Oyo State LGA boundaries. | GeoPackage |
| `Oyo_State_Shp.gpkg` | Oyo State administrative boundary. | GeoPackage |
| `GRID3_NGA_health_facility_v3_0.gpkg` | GRID3 Nigeria health facility locations. | GeoPackage |
| `lga_pop_total_scaled.csv` | LGA-level population estimates. | CSV |
| `oyo_dem.tif` | Digital Elevation Model covering Oyo State. | GeoTIFF |

These datasets provide the administrative, healthcare, demographic and elevation information required for the analysis.

## 4. Analysis Indicators

The pipeline calculates six indicators for each of the 33 LGAs.

1. **Facility Count:** Number of mapped healthcare facilities within each LGA.

2. **Population:** Estimated population of each LGA.

3. **People per Facility:** Population divided by the number of healthcare facilities.

4. **Nearest Facility Distance:** Distance from each LGA representative point to its nearest healthcare facility, measured in kilometres.

5. **Percentage of Area Beyond 2 km:** Percentage of each LGA's land area outside the combined 2 km healthcare facility buffers.

6. **Mean Elevation:** Average elevation within each LGA, extracted from the Digital Elevation Model (DEM).

## 5. Pipeline Workflow

The pipeline is organised into five main stages.

### Stage 1: Loading Data

- Automatically locates the raw data directory.
- Loads the required vector, tabular and raster datasets.
- Reads administrative boundaries, health facility locations, population estimates and elevation data.

### Stage 2: Preparing Data

- Checks the input datasets.
- Removes records with missing or empty health facility geometries.
- Standardises LGA names.
- Filters the data to Oyo State.
- Reprojects the spatial layers to EPSG:32631.

### Stage 3: Analysing Data

- Calculates health facility counts for each LGA.
- Calculates population-based indicators.
- Determines nearest healthcare facility distances.
- Calculates 2 km healthcare coverage gaps.
- Extracts mean elevation from the DEM.

### Stage 4: Checking Results

- Performs validation checks on the processed data.
- Checks the calculated indicators for potential issues.
- Identifies possible data inconsistencies.

### Stage 5: Exporting Results

- Exports the final spatial analysis layer.
- Exports the calculated indicator table.
- Generates a healthcare facility distribution chart.

## 6. Project Outputs

The pipeline generates the following outputs in the `outputs` folder:

| Output File | Description | Format |
|---|---|---|
| `oyo_healthcare_accessibility.gpkg` | Contains LGA boundaries and calculated healthcare accessibility indicators. | GeoPackage |
| `lga_accessibility_indicators.csv` | Contains the calculated indicators for each LGA. | CSV |
| `healthcare_facility_count.png` | Chart showing the distribution of healthcare facilities across the LGAs. | PNG |

These outputs can be used for further spatial analysis, data visualisation and reporting.

## 7. How to Run the Pipeline

From the repository root directory, execute the following command:

```bash
uv run month-03/week-14/my_pipeline.py
```

The script automatically searches for the directory containing the required input datasets.

The five input files must be available together in the same raw data directory.

After successful execution, the generated results will be saved in the `outputs` folder.

## 8. What I Found

I developed a reusable Python pipeline to automate healthcare accessibility analysis in Oyo State.

The workflow brings together administrative boundaries, healthcare facility locations, population estimates and elevation data. It calculates six indicators for each of the 33 LGAs, providing a structured way to examine the distribution of healthcare facilities and identify areas with limited spatial coverage.

The pipeline also produces reusable spatial and tabular outputs, making the results easier to inspect, visualise and use in further analysis.

## 9. Challenges Encountered and Solutions

### 9.1 Input Data Directory Location

**Problem:** The actual raw data directory was different from the expected folder path, causing issues when locating the input datasets.

**Solution:** Improved the pipeline by implementing an automatic directory discovery function that searches for the required input files.

### 9.2 Missing Geometries

**Problem:** Some records in the health facility dataset contained missing or empty geometries.

**Solution:** Updated the data-loading function to identify and remove records with missing or empty geometries while issuing a warning.

### 9.3 Inconsistent LGA Names

**Problem:** LGA names differed in formatting and spelling across the boundary, population and health facility datasets, making it difficult to match records correctly.

**Solution:** Implemented a name-standardisation function to clean and harmonise LGA names across datasets.

## 10. Methodological Limitations

The analysis has some methodological limitations that should be considered when interpreting the results.

- The analysis uses straight-line distances rather than actual road-network travel distances.
- It assumes that mapped healthcare facilities are available and does not account for facility capacity, staffing, service quality or operational status.
- The nearest facility distance is measured from an LGA representative point, not from the location of every resident.
- The 2 km buffer analysis measures the percentage of land area outside facility coverage zones. It is not a population-based accessibility measure.
- The 2 km threshold is an analytical assumption rather than a universal healthcare accessibility standard.
- Mean elevation provides terrain context but does not directly measure healthcare accessibility.

### Relationship with the Original Project Question

The original project question focuses on identifying communities located more than 5 km from the nearest health facility.

However, the current Week 14 pipeline uses a 2 km buffer for its area-based coverage-gap indicator.

Further analysis would be required to align this indicator with the original 5 km research question.

## 11. Key Lessons and Skills Acquired

Through this project, I developed practical experience in:

- Organising geospatial projects into reusable Python modules.
- Building multi-stage Python pipelines.
- Automatically locating and loading input datasets.
- Validating spatial data and handling missing geometries.
- Standardising administrative names across different datasets.
- Using GeoPandas for spatial joins, distance calculations and buffer analysis.
- Using Rasterio to extract elevation statistics from raster data.
- Combining vector, raster and tabular datasets in one workflow.
- Performing quality checks on calculated indicators.
- Exporting spatial analysis results into GeoPackage, CSV and PNG formats.
- Building a repeatable, one-command geospatial analysis workflow.

## 12. Conclusion

Week 14 provided practical experience in developing an automated geospatial data processing and analysis pipeline using Python.

By integrating GeoPandas, Rasterio, NumPy and other geospatial tools, I was able to create a reusable workflow for analysing healthcare accessibility across the 33 LGAs of Oyo State.

This project strengthened my understanding of geospatial automation, spatial data validation, raster analysis, data integration and reproducible workflows.

The pipeline also provides a foundation for further improvements, including road-network-based accessibility analysis and more detailed population-level coverage assessments.
