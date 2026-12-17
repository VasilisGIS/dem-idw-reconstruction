
import numpy as np

def local_idw(grid):
    new_grid = grid.copy()
    rows, cols = np.where(np.isnan(grid))
    for r, c in zip(rows, cols):
        start_row = max(0,r-2)
        end_row = min(grid.shape[0],r + 3)
        start_col = max (0, c-2)
        end_col = min(grid.shape[1],c + 3)
        zone = grid[start_row:end_row,start_col:end_col]
        known_rows, known_cols = np.where(~np.isnan(zone))
        local_r = r - start_row
        local_c = c - start_col
        weight_total = 0
        weighted_known_total = 0
        for kr, kc in zip(known_rows,known_cols):
            y_value = (kr - local_r)**2
            x_value = (kc - local_c)**2
            weight = 1/(x_value + y_value)
            weight_total += weight
            weighted_known_total += weight * zone[kr,kc]
        if weight_total > 0:
            new_grid[r,c] = weighted_known_total / weight_total
            
    return new_grid
#print(local_idw(grid))



