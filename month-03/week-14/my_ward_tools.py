import warnings
from pathlib import Path

import geopandas as gpd
import numpy as np
import rasterio

from rasterio.mask import mask
from shapely.ops import unary_union


# ==================================================
# 1. LOAD SPATIAL DATA
# ==================================================

def load_layer(path, layer=None, drop_missing_geometry=False):
    """Load and validate a vector dataset.

    When drop_missing_geometry=True, records with missing or
    empty geometries are removed and reported with a warning.
    """

    data = gpd.read_file(path, layer=layer)

    if data.empty:
        raise ValueError(f"No records found in {path}")

    if data.crs is None:
        raise ValueError(f"Dataset has no CRS: {path}")

    invalid_geometry = (
        data.geometry.isna() |
        data.geometry.is_empty
    )

    invalid_count = int(invalid_geometry.sum())

    if invalid_count > 0:

        if not drop_missing_geometry:
            raise ValueError(
                f"{invalid_count} missing or empty geometries "
                f"found in {path}."
            )

        warnings.warn(
            f"{invalid_count} records with missing or empty "
            f"geometries were removed from {Path(path).name}."
        )

        data = data.loc[~invalid_geometry].copy()

    if data.empty:
        raise ValueError(
            f"No valid geometries remain in {path}."
        )

    return data


# ==================================================
# 2. PREPARE SPATIAL DATA
# ==================================================

def prepare(layer, crs="EPSG:32631"):
    """Reproject spatial data and repair invalid geometries."""

    layer = layer.to_crs(crs).copy()

    polygon_types = ["Polygon", "MultiPolygon"]

    for index, geom in layer.geometry.items():

        if geom is None or geom.is_empty:
            continue

        if (
            geom.geom_type in polygon_types
            and not geom.is_valid
        ):
            layer.at[index, "geometry"] = geom.buffer(0)

    if (~layer.geometry.is_valid).any():
        raise ValueError(
            "Some geometries remain invalid."
        )

    return layer


# ==================================================
# 3. STANDARDIZE LGA NAMES
# ==================================================

def clean_lga_name(name):
    """Standardize LGA names for joining datasets."""

    name = str(name).strip().lower()
    name = name.replace("-", " ")
    name = " ".join(name.split())

    corrections = {
        "atigbo": "atisbo"
    }

    return corrections.get(name, name)


# ==================================================
# 4. COUNT HEALTH FACILITIES
# ==================================================

def count_points(polygons, points):
    """Count healthcare facilities inside each LGA."""

    result = polygons.copy()

    if points.empty:
        result["facility_count"] = 0
        return result, 0

    joined = gpd.sjoin(
        points[["geometry"]],
        polygons[["lga_name_clean", "geometry"]],
        how="left",
        predicate="within"
    )

    counts = joined[
        "lga_name_clean"
    ].value_counts()

    result["facility_count"] = (
        result["lga_name_clean"]
        .map(counts)
        .fillna(0)
        .astype(int)
    )

    unassigned = int(
        joined["lga_name_clean"].isna().sum()
    )

    return result, unassigned


# ==================================================
# 5. NEAREST FACILITY DISTANCE
# ==================================================

def nearest_distance_km(polygons, points):
    """Calculate distance from each LGA representative point
    to its nearest healthcare facility.
    """

    result = polygons.copy()

    if points.empty:
        result["nearest_facility_km"] = np.nan
        return result

    facility_union = unary_union(
        points.geometry
    )

    representative_points = (
        result.geometry.representative_point()
    )

    distances = representative_points.apply(
        lambda point: (
            point.distance(facility_union) / 1000
        )
    )

    result["nearest_facility_km"] = (
        distances.round(2)
    )

    return result


# ==================================================
# 6. AREA BEYOND 2 KM OF A FACILITY
# ==================================================

def percent_beyond(
    polygons,
    points,
    distance_m=2000
):
    """Calculate the percentage of each LGA's area outside
    the combined healthcare facility buffers.
    """

    result = polygons.copy()

    if points.empty:
        result["pct_area_beyond_2km"] = 100.0
        return result

    if (result.geometry.area <= 0).any():
        raise ValueError(
            "One or more LGA polygons have zero area."
        )

    facility_buffers = points.geometry.buffer(
        distance_m
    )

    coverage_area = unary_union(
        facility_buffers
    )

    uncovered_area = (
        result.geometry.difference(coverage_area)
    )

    percentages = (
        uncovered_area.area /
        result.geometry.area
    ) * 100

    result["pct_area_beyond_2km"] = (
        percentages.clip(0, 100).round(2)
    )

    return result


# ==================================================
# 7. MEAN ELEVATION FROM DEM
# ==================================================

def zonal_mean(
    polygons,
    raster_path,
    out_col="mean_elevation_m"
):
    """Calculate mean raster elevation within each LGA."""

    result = polygons.copy()
    means = []

    with rasterio.open(raster_path) as src:

        if src.crs is None:
            raise ValueError(
                "DEM has no CRS."
            )

        raster_polygons = result.to_crs(
            src.crs
        )

        for geom in raster_polygons.geometry:

            try:

                values, _ = mask(
                    src,
                    [geom],
                    crop=True,
                    filled=False
                )

                band = values[0]

                valid_values = band.compressed()

                valid_values = valid_values[
                    np.isfinite(valid_values)
                ]

                if len(valid_values) == 0:
                    means.append(np.nan)

                else:
                    means.append(
                        float(valid_values.mean())
                    )

            except ValueError:
                means.append(np.nan)

    result[out_col] = np.round(
        means,
        2
    )

    return result