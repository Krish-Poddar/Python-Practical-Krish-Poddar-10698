# Name: Krish Poddar | Roll No: RU-25-10698 | Unit: 5 | Question: 5.1
import pandas as pd

data = [
    ["O001","2026-01-01","North","Food","Tea",4,20],
    ["O002","2026-01-02","South","Tech","Mouse",2,500],
    ["O003","2026-01-03","East","Food","Coffee",3,None],
    ["O004","2026-01-04","West","Home","Lamp",1,800],
    ["O005","2026-01-05","North","Tech","Keyboard",2,700],
    ["O006","2026-01-06","South","Food","Rice",5,60],
    ["O007","2026-01-07","East","Home","Chair",1,1500],
    ["O008","2026-01-08","West","Tech","Monitor",1,None],
    ["O009","2026-01-09","North","Food","Milk",6,50],
    ["O010","2026-01-10","South","Home","Fan",1,2200],
    ["O011","2026-01-11","East","Tech","USB",4,300],
    ["O012","2026-01-12","West","Food","Bread",3,40],
    ["O013","2026-01-13","North","Home","Desk",1,4000],
    ["O014","2026-01-14","South","Tech","Cable",5,100],
    ["O015","2026-01-15","East","Food","Juice",2,80],
    ["O005","2026-01-05","North","Tech","Keyboard",2,700],
]
columns = ["Order_ID","Date","Region","Category","Product","Units_Sold","Unit_Price"]
df = pd.DataFrame(data, columns=columns)
df = df.drop_duplicates()
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
units = pd.Series(df["Units_Sold"], index=df.index)
prices = pd.Series(df["Unit_Price"], index=df.index)
df["Total_Sales"] = units * prices

print("--- Cleaned data ---")
print(df.loc[df["Total_Sales"] > 500])
print("\nFirst five rows using iloc:")
print(df.iloc[:5])
print("\nRegion summary:")
print(df.groupby("Region")["Total_Sales"].agg(["sum","mean","count"]))
print("\nCategory summary:")
print(df.groupby("Category")["Total_Sales"].agg(["sum","mean","count"]))
print("\nDescriptive statistics:")
print(df.describe())
df.to_csv("clean_sales.csv", index=False)
