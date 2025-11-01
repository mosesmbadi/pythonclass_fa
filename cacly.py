# This is a data analysis file
import pandas as pd

# Load your CSV file
df = pd.read_csv('./people-2000000.csv') # Data torage

# Group by Job Title and Sex, then count occurrences
grouped = df.groupby(['Job Title', 'Sex']).size().reset_index(name='count')

# For each Job Title, find the Sex with the highest count
highest_sex_per_job = grouped.loc[grouped.groupby('Job Title')['count'].idxmax()]

# Sort by Job Title (optional)
highest_sex_per_job = highest_sex_per_job.sort_values('Job Title')

print(highest_sex_per_job)

