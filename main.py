import rasterio
import numpy as np
import math
import idw
import matplotlib.pyplot as plt

with rasterio.open("Data/DGM5M_Clip.tif") as src:
    dem = src.read(1)
    subset = dem[500:1000, 500:1000]
    missing = src.nodata
    subset_copy = subset.copy()
    subset_10 = int(subset_copy.size * 0.10)
    flattened_subset = subset_copy.flatten()
    removed_pixels = np.random.choice(len(flattened_subset),subset_10,False)
    flattened_subset[removed_pixels] = np.nan
    count = np.isnan(flattened_subset).sum()
    normal_subset = flattened_subset.reshape(subset.shape)
    reconstructed = idw.local_idw(normal_subset)

#print("Missing pixels before:", np.isnan(normal_subset).sum())
#print("Missing pixels after:", np.isnan(reconstructed).sum())

vmin = np.min(subset)
vmax = np.max(subset)

fig, axes = plt.subplots(1, 3, figsize=(15, 5))

axes[0].imshow(subset, cmap="terrain", vmin=vmin, vmax=vmax)
axes[0].set_title("Original DEM")

axes[1].imshow(normal_subset, cmap="terrain", vmin=vmin, vmax=vmax)
axes[1].set_title("DEM with 10% Missing Pixels")

axes[2].imshow(reconstructed, cmap="terrain", vmin=vmin, vmax=vmax)
axes[2].set_title("IDW Reconstructed DEM")

plt.tight_layout()
plt.savefig("DEM_Comparison.png", dpi=300)
plt.show()

    

    
                
    


    

    
    