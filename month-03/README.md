# Month 3: Geospatial Python and Automation

## The Question

Which communities in Oyo State are located more than 5 km from the nearest health facility, and how can Python and geospatial automation help analyse healthcare accessibility?

## What the Pipeline Does

This month builds on the GIS and Python skills developed in the previous months. It applies GeoPandas, coordinate reference systems, raster analysis, batch processing and Python automation to geospatial data.

The Week 14 pipeline processes healthcare facilities, LGA boundaries, population data and elevation data for Oyo State. It follows five main stages:

1. **Loading data:** Locates and loads the required spatial datasets, population CSV and DEM.
2. **Preparing data:** Checks the datasets, handles missing facility geometries, standardises LGA names and reprojects the spatial layers to a suitable projected CRS.
3. **Analysing data:** Calculates facility counts, population, people per facility, distance to the nearest facility, percentage of LGA area beyond a 2 km facility buffer and mean elevation.
4. **Checking results:** Validates the processed data and checks the resulting indicators for potential issues.
5. **Exporting results:** Saves the analysis outputs as a GeoPackage, CSV file and PNG chart.

## How to Run It

1. Clone the repository and run `uv sync` to install the project environment.
2. Place the required input datasets in the appropriate raw data folder.
3. From the repository root, run:

   ```bash
   uv run month-03/week-14/my_pipeline.py
   ```

4. The generated outputs will be saved in the `outputs/` directory.

## Inputs

| File | Source / Description |
|---|---|
| `Oyo_LGA_Boundaries.gpkg` | Oyo State LGA boundary dataset |
| `Oyo_State_Shp.gpkg` | Oyo State administrative boundary |
| `GRID3_NGA_health_facility_v3_0.gpkg` | GRID3 Nigeria health facility locations |
| `lga_pop_total_scaled.csv` | LGA-level population estimates |
| `oyo_dem.tif` | Digital Elevation Model covering Oyo State |

## Outputs

| File | What it holds |
|---|---|
| `oyo_healthcare_accessibility.gpkg` | LGA boundaries and calculated healthcare accessibility indicators |
| `lga_accessibility_indicators.csv` | Tabular summary of the indicators for each LGA |
| `healthcare_facility_count.png` | Chart comparing the number of health facilities across LGAs |

## Findings

1. The analysis produces facility counts and population estimates for the 33 LGAs in Oyo State.
2. It calculates the number of people per health facility and the distance from each LGA representative point to its nearest facility.
3. It estimates the percentage of each LGA's land area beyond a 2 km buffer around the available health facilities.
4. It also calculates mean elevation for each LGA, providing additional terrain context for interpreting the spatial results.

## Limitations

These indicators provide an overview of healthcare facility distribution, but they do not measure actual travel time or the full experience of accessing healthcare.

- Straight-line distance does not account for road networks, transport availability or travel conditions.
- The distance from an LGA representative point to a facility does not represent the distance travelled by every resident.
- The 2 km buffer is an analytical assumption and should not be interpreted as a universal healthcare accessibility standard.
- The percentage of area beyond the buffer is area-based, not population-based. It does not show how many people live in underserved locations.
- Facility counts do not measure service capacity, staffing, equipment or quality of healthcare.
- Elevation provides terrain context but does not directly measure accessibility.
- The analysis depends on the completeness and positional accuracy of the input datasets.

**Note:** The original project question uses a 5 km distance threshold, while the Week 14 pipeline currently calculates coverage gaps using a 2 km buffer. These are different analytical measures and should be reconciled before using the pipeline to answer the original 5 km research question.

## Weekly Work

- [Week 10](week-10/) — GeoPandas: Loading, checking, joining and mapping ward and health facility layers.
- [Week 11](week-11/) — CRS and Spatial Operations: Reprojection, area calculation, spatial counting, coverage-gap analysis and geometry validation.
- [Week 12](week-12/) — Rasters: Calculating and summarising Band 4 and Band 5.
- [Week 13](week-13/) — Batch Processing: Organising and processing geospatial data through repeatable operations.
- [Week 14](week-14/) — Pipeline: Developing an automated healthcare accessibility analysis workflow for Oyo State.