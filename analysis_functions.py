# Using %%writefile to create a python file titled "analysis_functions".

def abs_mass_diff(mass1,mass2): # Defining the first function.
  """ Returns the absolute difference between two mass values. """ # Including a docstring stating the function's use.
  return abs(mass1-mass2) # Using abs() to return the absolute value of the result of the subtraction.

def std_per_col(tablename,columnname): # Defining the second function.
  """ Calculates the standard deviation of the selected column from a given table. """
  n = len(tablename) # Using len() to obtain the number of values in the given table.
  total = 0 # Created the variable "total" at 0 so the values can be iteratively added to it.

  for i in range(n): # Starting a loop: for every iteration (i) in a range from 0 to n-1 (the length of the table)...
    total += tablename[columnname].iloc[i] # ... locate the value located in column "columnname" and row number "i" in the table "tablename",
                                           # and add it to the variable "total".
  average = total/n # Divide the total by the number of values, and store the result in a new variable "average".

  total_diff = 0 # Created the variable "total_diff" to store the sum of squared differences of the mean and each value.
  for i in range(n): # Starting a loop: for every iteration (i) in a range from 0 to n-1 (the length of the table)...
    total_diff += (tablename[columnname].iloc[i] - average)**2 # ... locate the value located in column "columnname" and row number "i" in the table "tablename",
                                                               # subtract the average, square the result and store it in "total_diff".
  std = (total_diff/(n-1))**0.5 # Calculates the sample standard deviation.
  return std
