# Creating a test file that checks both functions work.

from analysis_functions import abs_mass_diff
# Importing the abs_mass_diff function from the previously created functions file.

def test_positive_difference(): # Testing abs_mass_diff with positive values.
  assert abs_mass_diff(9000,6000) == 3000

def test_negative_difference(): # Testing abs_mass_diff with negative values.
  assert abs_mass_diff(-9000,-6000) == 3000

def test_zero_difference(): # Testing abs_mass_diff the same value.
  assert abs_mass_diff(9000,9000) == 0

from analysis_functions import std_per_col
# Importing the std_per_col function from the previously created functions file.

def test_zero_std():
  import pandas as pd # Importing pandas inside the test function.
  data = pd.DataFrame(
      {"column 1": [10,10,10]}) # Creating a data frame to test the function.
  assert std_per_col(data,"column 1") == 0 # Testing std_per_col with values with 0 standard deviation.

def test_standard_dev():
  import pandas as pd
  data = pd.DataFrame(
      {"column 1": [3,3.5,4]})
  assert std_per_col(data,"column 1") == 0.5 # Testing std_per_col with different values.

def test_diff_names():
  import pandas as pd
  table = pd.DataFrame(
      {"name": [2,2,4,6,6]})
  assert std_per_col(table,"name") == 2 # Testing std_per_col with different column and table names.
