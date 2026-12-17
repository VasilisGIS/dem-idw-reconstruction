
def idw(grid):
    known_values = []
    unknown_values = []
    new_grid = []

    # this if statement checks if the grid is empty and returns the function if it is
    if len (grid) == 0:
        return "Your Grid is Empty"

    # saved a variable with the length of the first row of a grid to test
    # if the number of values in each row match
    expected_length = len(grid[0])
    
    # i used enumerate to get the index of each row
    # r in this case would correspond to the y-axis
    for r, row in enumerate(grid):

        # tests if the number of values on each row are not equal and returns the function
        #  with a message if they are not equal
        if len(row) != expected_length:
            return "Your Grid has unequal row lengths"

        # as the assignment explicitly asks for a new grid without
        # modyfying the existing grid i created a copy of the grid to modify
        new_grid.append(row.copy())

        # i used a nested for loop to get each value from each row
        # i used enumerate to get the index of each value relative to the row
        # in this case v corresponds to the x-axis
        for v, value in enumerate(row):

            #assignment explicitly mentions that the values can only be float or None
            # this if statement checks if any value within the grid is something else and
            # returns an error
            if value is not None and type(value) is not float:
                return "Your Grid needs to be a list with float and None values"

            # checks if the values are not None and appends them to the known values list 
            # together with their (r,v) - (y,x) values
            if value is not None:
                known_values.append((r,v,value))
            
            #if the values are none it only appends their (r,v) - (y,x)
            # no need for value because it will always be None
            else:
                unknown_values.append((r,v))

    # checks if the user gives a grid with no known values and returns the function with a message           
    if len (known_values) == 0:
        return "Your Grid doesnt have any Known Values"

    # this for loop itterates through the relative grid location of each of the unknown values
    for unknown in unknown_values:
        total_weight = 0
        weighted_known_total = 0
        
        #nested for loop to itterate through the known values in this way
        # i can test each unknown value to all values
        for known in known_values:

            # Calculate the squared differences between the cell coordinates(euclidean distance)
            y_value = ((known[0] - unknown[0])**2)
            x_value = ((known[1] - unknown[1])**2)

            # Calculate the inverse distance weight using a power of 2 as asked by the exercise
            # values already squared from the euclidean distance
            weight = 1/(x_value + y_value)

            # Add up the weights of the known cells based on their distance
            total_weight += weight

            #multiply the weight of the known cells by their value
            weighted_known_total += weight * known[2]

        # Divide the sum of weighted values by the sum of weights
        # to calculate the interpolated value  
        idw = weighted_known_total/total_weight

        # Replace the missing value in the new grid
        new_grid[unknown[0]][unknown[1]] = idw
    return new_grid
           

#print(idw([[1.0, None, 3.0],[None, None, 2.0],[4.0, 5.0, None]]))
#print(idw([[None, None], [None, None]])) 
#print(idw([[4.3,"Dog"]]))
#print(idw([]))
#print(idw([[None, 3.0],[None, None, 2.0],[4.0, 5.0, None]]))

import numpy as np
grid = np.array([
    [100, 102, 104, 106, 108, 110, 112],
    [102, 104, 106, 108, 110, 112, 114],
    [104, 106, 108, 110, 112, 114, 116],
    [106, 108, 110, np.nan, 114, 116, 118],
    [108, 110, 112, 114, 116, 118, 120],
    [110, np.nan, 114, 116, 118, 120, 122],
    [112, 114, 116, 118, 120, 122, 124]
])

def local_idw(grid):
    rows, cols = np.where(np.isnan(grid))
    for r, c in zip(rows, cols):
        print(r, c)
local_idw(grid)



