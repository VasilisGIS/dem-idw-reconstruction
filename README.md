# DEM Reconstruction Using Local IDW Interpolation

**Author:** Vasilis Hadjiyerou  
**Project Status:** In Progress

## Project Overview

This project explores the reconstruction of missing elevation 
values in Digital Elevation Models (DEMs) using Inverse Distance 
Weighting (IDW) interpolation.

The project builds upon a previous Python implementation of IDW 
developed during my MSc in Applied Geoinformatics at the 
University of Salzburg.

## Objective

The objective is to develop a computationally efficient 
interpolation algorithm capable of reconstructing missing 
raster values using neighbouring elevation values.

## Technologies Used

- Python
- NumPy
- Rasterio
- Matplotlib

## Methodology

### 1. Data Preparation

A 5 m resolution DEM from the Taugl catchment in Salzburg, 
Austria, was imported using Rasterio.

A subset of 500 × 500 pixels was extracted from the original 
DEM, and 10% of its elevation values were randomly removed 
and replaced with NaN values.

### 2. Local IDW Interpolation

The original IDW implementation calculated distances between 
each missing pixel and every known pixel within the grid.

To reduce computational complexity, the new implementation 
restricts the interpolation to a local 5 × 5 neighbourhood 
around each missing pixel.

The algorithm:

- Identifies missing pixels using NumPy.
- Extracts a local neighbourhood around each missing pixel.
- Adjusts neighbourhood boundaries at raster edges.
- Identifies neighbouring pixels with valid elevation values.
- Calculates inverse distance weights using a power of 2.
- Estimates missing elevation values.
- Stores the results in a separate raster array, preserving 
  the original input.

### 3. Computational Improvement

For the selected test dataset, the theoretical number of 
distance calculations was substantially reduced.

| Parameter | Value |
|---|---:|
| Raster resolution | 5 m |
| Raster dimensions | 500 × 500 |
| Total pixels | 250,000 |
| Removed pixels | 25,000 |
| Global IDW calculations | 5,625,000,000 |
| Local IDW calculations | Maximum 600,000 |
| Reduction in calculations | At least 99.989% |

These figures represent theoretical calculation counts 
rather than measured execution-time benchmarks.

## Preliminary Results

The local IDW algorithm successfully reconstructed all 
25,000 randomly removed elevation values in the initial test.

The following figure compares the original DEM, the DEM 
with randomly removed pixels and the reconstructed DEM.

![DEM Reconstruction Comparison](DEM_Comparison.png)

The reconstructed DEM visually resembles the original 
surface. However, further quantitative accuracy assessment 
is required.

## Current Limitations

- The neighbourhood size is currently fixed at 5 × 5 pixels.
- Testing has focused on randomly distributed missing pixels.
- Missing pixels without valid neighbours remain unresolved.
- Quantitative accuracy assessment is not currently included.

## Future Development

- [ ] Quantitative accuracy assessment using MAE and RMSE.
- [ ] Execution-time benchmarking.
- [ ] Configurable neighbourhood size.
- [ ] Testing with different percentages of missing pixels.
- [ ] Reconstruction of larger continuous missing areas.
- [ ] Export of reconstructed rasters as GeoTIFF files.
- [ ] Development of a command-line interface.

## Data Source

The DEM originates from the publicly available 5 m resolution 
Digital Terrain Model provided by Land Salzburg, 
Referat Geodateninfrastruktur.

- Data provider: Land Salzburg
- Dataset: Digitales Geländemodell 5 m (DGM)
- Licence: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
- [Original dataset](https://www.data.gv.at/datasets/d585e816-1a36-4c76-b2dc-6db487d22ca3)

The original dataset was clipped and modified for 
interpolation testing.

## Related Project

[Original Python IDW Implementation](https://github.com/VasilisGIS/IDW-Grid-Interpolation)
