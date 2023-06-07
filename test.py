import pandas as pd
import numpy as np
from scipy.stats import ttest_ind
from sklearn.model_selection import train_test_split

# Load the dataset
df = pd.read_csv('merged.csv')

# Replace NaN values with 0
df.fillna(0, inplace=True)

# Separate the features and target variable
X = df.drop(['filename', 'execution_time'], axis=1)
y = df['execution_time']

# Split the data into two random groups
group1_data, group2_data = train_test_split(y, test_size=0.5)

# Perform T-test
t_statistic, p_value = ttest_ind(group1_data, group2_data)

# Print the results
print(f"t_statistic = {t_statistic} && p_value = {p_value}")
if p_value < 0.05:
    print(f'The difference in mean execution time between the two groups is not statistically significant (p-value: {p_value}).')
else:
    print(f'The difference in mean execution time between the two groups is statistically significant (p-value: {p_value}).')

