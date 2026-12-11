# Automated GeoAI Terrain & Heritage Vulnerability Analysis: Colosseum & Palatine Hill (Rome, Italy)

## Overview
An automated geospatial Python pipeline built to analyze the topographic elevation, slope gradients, and structural vulnerability zones of the **Colosseum, Palatine Hill, and Roman Forum** in Rome, Italy, using **ESA Copernicus 30m Digital Elevation Model (DEM)** data.

This project bridges **Artificial Intelligence / Computational Modeling** with **Digital Archaeology**, demonstrating how programmatic raster processing can assess flood/water-pooling risks and slope erosion across monumental heritage sites without invasive fieldwork.

## Technical Pipeline (`analyze_colosseum.py`)
1. **Windowed Raster Ingestion (`rasterio`):** Extracted the exact archaeological bounding box (`12.4820° E` to `12.5000° E`, `41.8840° N` to `41.8960° N`) from the raw Copernicus 30m GeoTIFF tile (`N41_E012`).
2. **Gradient & Slope Modeling (`numpy`):** Computed horizontal and vertical elevation gradients (`np.gradient`) at 30m spatial resolution to derive terrain slope angles in degrees.
3. **Automated Heritage Risk Classification:**
   - **Basin Runoff / Water Stagnation Risk (`Elevation < 25m`):** Identifies low-lying valley floors vulnerable to surface water accumulation (highlighting the Colosseum basin, historically the drained lake of Nero's *Domus Aurea*).
   - **Steep Slope / Erosion Vulnerability (`Slope > 8°`):** Flags high-gradient hill slopes prone to soil runoff and structural stress (highlighting the Palatine Hill escarpments).
4. **Scientific Visualization (`matplotlib`):** Generated a 3-panel high-resolution (300 DPI) diagnostic figure mapping Elevation, Slope Gradient, and Classified Vulnerability Zones.

## Tech Stack
- **Language:** Python 3
- **Geospatial & Scientific Libraries:** `rasterio`, `numpy`, `matplotlib`
- **Dataset:** ESA Copernicus 30m Digital Surface Model (`Copernicus_DSM_COG_10_N41_00_E012_00_DEM`)
