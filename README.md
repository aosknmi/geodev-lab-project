# My GeoDev Lab Africa Project

**Project Question:**
Which communities in Oyo State are located more than 5 km from the nearest health facility?

**Participant:** Abdulsamad Olasunkanmi
**Pod:** Pod 2
**Programme:** GeoDev Lab Africa, Cohort One

Currently working on this project as part of **GeoDev Lab Africa, Cohort One**.

See **`project-brief.md`** for the full project brief.

## Month 1: GIS Foundations and Data Ecosystem

### Weekly Progress

- **Week 1 — Project Introduction and Scope:** [Project Brief](./project-brief.md)
- **Week 2 — Data Acquisition and Preparation:** [Data Notes](./data-notes.md)
- **Week 3 — Prepared Data and Quality Checks:** [Data Quality Notes](./data-notes.md)
- **Week 4 — Spatial Analysis and Findings:** [Month 1 Summary](./month-1-summary.md) | [5 km Buffer Map](./5km-buffer-oyo-state.png)

### Month 1 Deliverables

- [Project Brief](./project-brief.md)
- [Data Preparation and Quality Notes](./data-notes.md)
- [Month 1 Summary and Findings](./month-1-summary.md)
- [5 km Health Facility Buffer Map](./5km-buffer-oyo-state.png)

Month 1 focused on building foundational GIS knowledge, understanding geospatial data and its sources, preparing datasets for analysis, and applying basic spatial analysis techniques. Key areas covered included **coordinate reference systems, data quality, data preparation, spatial operations, and geospatial data management**.

See **`month-1-summary.md`** for more details.

## Month 2: Development Environment and Early Python

- Week 5: Downloaded and set up Python, configured VS Code and the terminal, and wrote and ran hello.py.
- Week 6: install uv, verify the installation using uv --version, and install the pandas library using uv in the Windows PowerShell terminal.
- Week 7: analyse.py reads wards.csv, converts each area and classifies each ward.
- Week 8: inspect_data.py summarises latitude and longitude in my Oyo State health facilities data.
- Week 9: Refactored the inspection program into small functions, calculated count, smallest and largest values, handled empty data, and summarised real columns from Month 1 data.

- ### Month 2 Reflection — Development Environment and Early Python

Month 2 focused on building my Python programming foundation and applying it to data analysis. In Week 5, I installed Python, configured VS Code and the terminal, and wrote and executed my first `hello.py` program. In Week 6, I installed `uv`, verified the installation, and installed the `pandas` library.

In Week 7, I developed `analyse.py` to read `wards.csv`, convert each ward's area, and classify the wards. In Week 8, I worked on inspecting my data by calculating the count, smallest and largest values. In Week 9, I refactored the inspection program into smaller functions, learned to return values, handled empty datasets, and summarised real columns from my Month 1 data.

These activities improved my understanding of Python, CSV data processing, functions, and code organisation. I learned the importance of writing reusable code, handling edge cases, and separating calculations from printing results.

Overall, Month 2 helped me move from setting up my programming environment to building practical data analysis scripts. I look forward to strengthening my Python and pandas skills and applying them to more advanced geospatial analysis and automation.

## Month 3: Geospatial Python and Automation

- Week 10: GeoPandas. Loaded, checked, joined, and mapped my wards and health facilities layer in code.
- Week 11: CRS and Spatial Operations. Reprojected Oyo State and health facilities datasets, calculated area, performed spatial counting, analysed coverage gaps, and validated geometries using GeoPandas.
- Week 12: Rasters. Computed Band 4 and Band 5 using the teaching bands and summarised it.
- Week 13: Batch processing. my_batch.py processes vector files from the data/processed folder, reprojects each layer into EPSG:32631, and saves the results as GeoPackage files, and logs each run.
- Week 14: Pipeline. One-command build for healthcare accessibility analysis in Oyo State

- ### Month 3 Reflection — Geospatial Python and Automation

Month 3 focused on applying Python to geospatial data processing and analysis. In Week 10, I worked with GeoPandas to load, check, join and map my ward and health facility datasets. In Week 11, I learned about Coordinate Reference Systems (CRS) and spatial operations, including reprojecting datasets, calculating areas, performing spatial counting, analysing coverage gaps and validating geometries.

In Week 12, I worked with raster data by computing and summarising Band 4 and Band 5. In Week 13, I developed `my_batch.py` to process multiple vector files from the `data/processed` folder, reproject them to EPSG:32631, save the results as GeoPackage files and log each processing run. In Week 14, I developed a healthcare accessibility analysis pipeline for Oyo State. The pipeline brings together LGA boundaries, health facility locations, population data and elevation data to calculate indicators such as facility counts, people per facility, nearest facility distance, area beyond a 2 km facility buffer and mean elevation.

These activities improved my understanding of geospatial data processing, spatial analysis, raster operations and automation using Python. I learned the importance of using an appropriate CRS for distance and area calculations, checking data quality, handling missing geometries and organising code into reusable functions. I also gained a better understanding of how separate geospatial processing tasks can be combined into a repeatable workflow.

Overall, Month 3 helped me move from writing basic Python data analysis scripts to developing more structured geospatial analysis and automation workflows. I look forward to improving my spatial analysis skills, exploring more advanced accessibility methods and developing more reliable tools for solving real-world geospatial problems.