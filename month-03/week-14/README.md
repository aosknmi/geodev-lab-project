Week 14: Healthcare Accessibility Analysis Pipeline

What this folder contains

This folder contains my Week 14 Python pipeline project for analysing healthcare accessibility across the 33 Local Government Areas (LGAs) in Oyo State, Nigeria.

The project combines GeoPandas, Rasterio, NumPy and other Python tools to automate the processing and analysis of health facility locations, administrative boundaries, population data and elevation data.

Pipeline files

my_pipeline.py: The main pipeline script. It automates data discovery, loading, preparation, analysis, validation and export of the healthcare accessibility results.

my_ward_tools.py: Contains reusable functions for loading and validating spatial datasets, reprojecting layers, standardising LGA names, counting facilities, calculating nearest distances, analysing coverage gaps and extracting mean elevation from raster data.

Input datasets

The pipeline uses the following datasets:

- "Oyo_LGA_Boundaries.gpkg": Oyo State LGA boundaries.
- "Oyo_State_Shp.gpkg": Oyo State administrative boundary.
- "GRID3_NGA_health_facility_v3_0.gpkg": GRID3 Nigeria health facility locations.
- "lga_pop_total_scaled.csv": LGA-level population estimates.
- "oyo_dem.tif": Digital Elevation Model covering Oyo State.

Analysis indicators

The pipeline calculates six indicators for each LGA:

1. Facility count: Number of mapped healthcare facilities within each LGA.
2. Population: Estimated population of each LGA.
3. People per facility: Population divided by the number of healthcare facilities.
4. Nearest facility distance: Distance from each LGA representative point to its nearest healthcare facility, measured in kilometres.
5. Percentage of area beyond 2 km: Percentage of each LGA's land area outside the combined 2 km healthcare facility buffers.
6. Mean elevation: Average elevation within each LGA, extracted from the DEM.

Pipeline workflow

The pipeline is organised into five main stages:

Stage 1: Loading Data

Automatically locates the raw data directory and loads the required vector, tabular and raster datasets.

Stage 2: Preparing Data

Checks the input datasets, removes records with missing or empty facility geometries, standardises LGA names, filters the data to Oyo State and reprojects the spatial layers to EPSG:32631.

Stage 3: Analysing Data

Calculates facility counts, population-based indicators, nearest facility distances, 2 km coverage gaps and mean elevation.

Stage 4: Checking Results

Performs validation checks on the processed data and calculated indicators to identify potential issues.

Stage 5: Exporting Results

Exports the final spatial layer, indicator table and facility count chart.

Outputs

The pipeline generates the following outputs in the "outputs" folder:

- "oyo_healthcare_accessibility.gpkg": GeoPackage containing the LGA boundaries and calculated accessibility indicators.
- "lga_accessibility_indicators.csv": CSV table containing the calculated indicators for each LGA.
- "healthcare_facility_count.png": Chart showing the distribution of healthcare facilities across the LGAs.

How to run it

From the repository root, run the pipeline using:

uv run month-03/week-14/my_pipeline.py

The script automatically searches for the directory containing the required input datasets. The five input files must be available together in the same raw data directory.

After successful execution, the generated results will be saved in the "outputs" folder.

What I found

I developed a reusable Python pipeline to automate healthcare accessibility analysis in Oyo State.

The workflow brings together administrative boundaries, healthcare facility locations, population estimates and elevation data. It calculates six indicators for each of the 33 LGAs, providing a structured way to examine the distribution of healthcare facilities and identify areas with limited spatial coverage.

The pipeline also produces reusable spatial and tabular outputs, making the results easier to inspect, visualise and use in further analysis.

What went wrong and how I fixed it

One challenge was locating the input datasets because the actual raw data directory was different from the expected folder path. I improved the pipeline by adding an automatic directory discovery function that searches for the required input files.

Another issue occurred when importing NumPy because a project file named "inspect.py" conflicted with Python's built-in "inspect" module. I resolved this by renaming the file to "data_inspection.py".

I also encountered missing geometries in the health facility dataset. I updated the data-loading function to identify and remove records with missing or empty geometries while issuing a warning.

LGA names also needed standardisation to ensure that the boundary, population and facility datasets could be matched correctly. I implemented a name-cleaning function to handle differences in formatting and spelling.

Methodological limitations

The analysis uses straight-line distances rather than actual road-network travel distances. It also assumes that mapped healthcare facilities are available and does not account for facility capacity, staffing, service quality or operational status.

The nearest facility distance is measured from an LGA representative point, not from the location of every resident.

The 2 km buffer analysis measures the percentage of land area outside facility coverage zones. It is not a population-based accessibility measure, and the 2 km threshold is an analytical assumption rather than a universal healthcare accessibility standard.

Mean elevation provides terrain context but does not directly measure healthcare accessibility.

Note: The original project question focuses on communities located more than 5 km from the nearest health facility. The current Week 14 pipeline uses a 2 km buffer for its area-based coverage-gap indicator. Further analysis would be required to align this indicator with the original 5 km research question.

What I learned

- How to organise a geospatial project into reusable Python modules.
- How to build a multi-stage Python pipeline.
- How to automatically locate and load input datasets.
- How to validate spatial data and handle missing geometries.
- How to standardise administrative names across different datasets.
- How to use GeoPandas for spatial joins, distance calculations and buffer analysis.
- How to use Rasterio to extract elevation statistics from raster data.
- How to combine vector, raster and tabular datasets in one workflow.
- How to perform quality checks on calculated indicators.
- How to export spatial analysis results into GeoPackage, CSV and PNG formats.
- How to build a repeatable, one-command geospatial analysis workflow.
