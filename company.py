import pandas as pd
df = pd.read_csv("C:/Users/HP/Downloads/company_growth_factors.csv")

data = df.sort_values(by='Overall_Growth_Score',ascending=False ).head(5)
print("Top five companies are :")
print(data[['company','overall_Growth_Score']])