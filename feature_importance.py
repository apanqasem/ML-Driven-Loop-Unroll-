import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.feature_selection import mutual_info_regression
import json
import matplotlib
matplotlib.use('Agg')


# Load the dataset
df = pd.read_csv('merged.csv')

# Replace NaN values with 0
df.fillna(0, inplace=True)

# Separate the features and target variable
X = df.drop(['filename', 'execution_time'], axis=1)
y = df['execution_time']

# Compute the correlation matrix
corr = X.corr()

# Plot the correlation matrix heatmap and save as an image file
sns.heatmap(corr, annot=True, cmap='coolwarm')
plt.title('Correlation Matrix Heatmap')
plt.savefig('corr_heatmap.png')
plt.show()

# Select the features with highest absolute correlation values
corr_threshold = 0.5
corr_features = corr[(corr.abs() > corr_threshold) & (
    corr != 1)].dropna(how='all', axis=1).columns.tolist()

# Compute the mutual information between features and target variable
mi = mutual_info_regression(X, y)

# Plot the mutual information bar chart and save as an image file
mi_df = pd.DataFrame({'Feature': X.columns.tolist(), 'MI': mi})
mi_df.sort_values(by='MI', ascending=False, inplace=True)
plt.bar(x=mi_df['Feature'], height=mi_df['MI'])
plt.xticks(rotation=90)
plt.title('Mutual Information Bar Chart')
plt.savefig('mi_bar_chart.png')
plt.show()

# Select the features with highest mutual information values
mi_threshold = 0.1
mi_features = mi_df[mi_df['MI'] > mi_threshold]['Feature'].tolist()

# Select the final set of features
selected_features = list(set(corr_features + mi_features))

# Print the selected features and save as a text file
print('Selected Features:', selected_features)

# Compute adjacent scores
sorted_mi_df = mi_df.sort_values(by='MI', ascending=False)
adjacent_scores = []
for i in range(1, sorted_mi_df.shape[0]):
    curr_feature = sorted_mi_df.iloc[i]['Feature']
    curr_score = sorted_mi_df.iloc[i]['MI']
    prev_score = sorted_mi_df.iloc[i-1]['MI']
    adjacent_scores.append(
        {'feature': curr_feature, 'score': curr_score, 'adjacent_score': prev_score})

# Save adjacent scores and selected features as a sorted JSON file
result = {'adjacent_scores': adjacent_scores,
          'selected_features': selected_features}
with open('result.json', 'w') as f:
    json.dump(result, f, sort_keys=True, indent=4)
