import rasterio
import numpy as np
import math
import idw

with rasterio.open("Data/DGM5M_Clip.tif") as src:
    print(src.crs)
    print(src.width)
    print(src.height)
    print(src.indexes)
    print(src.dtypes)
    print(src.res)
    print(src.bounds)
    print(src.count)
    print(src.nodata)
    dem = src.read(1)
    print(dem)
    print(type(dem))
    print(dem.shape)
    print(dem[0][0])
    subset = dem[500:550,500:550]
    print(subset.shape)
    print(np.max(subset))
    print(np.min(subset))
    print(np.mean(subset))
   
    print(type(src))
    print(type(subset))
    missing = src.nodata
    print(np.sum(subset == missing))
    print(np.sum(np.isnan(subset)))
    print(np.sum(subset == np.max(subset)))
    subset_copy = subset.copy()
    print(subset_copy.size)
    subset_10 = int(subset_copy.size * 0.10)
    print(subset_10)
    flattened_subset = subset_copy.flatten()
    removed_pixels = np.random.choice(len(flattened_subset),subset_10,False)
    flattened_subset[removed_pixels] = np.nan
    print(flattened_subset)
    count = np.isnan(flattened_subset).sum()
    print(count)
    normal_subset = flattened_subset.reshape(subset.shape)
    print(subset.size == normal_subset.size)
    print(np.isnan(subset).sum())
    normal_subset = normal_subset.tolist()
    print(type(normal_subset[1][0]))
    for index,row in enumerate(normal_subset):
        for dex, k in enumerate(row):
            if math.isnan(k):
                normal_subset[index][dex] = None
            
    print(normal_subset)
    print(dem.shape)
    print(np.sum(np.isnan(subset)))

    

    
                
    


    

    
    