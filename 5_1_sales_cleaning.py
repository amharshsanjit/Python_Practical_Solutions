# Name: YOUR NAME | Roll No: YOUR ROLL NO | Unit 5 | Q5.1
import pandas as pd
data=[
 [1,"2026-01-01","North","Food","Rice",3,50],[2,"2026-01-02","South","Tech","Mouse",2,400],
 [3,"2026-01-03","East","Food","Milk",5,30],[4,"2026-01-04","West","Tech","Keyboard",1,800],
 [5,"2026-01-05","North","Clothes","Shirt",2,500],[6,"2026-01-06","South","Food","Bread",4,40],
 [7,"2026-01-07","East","Tech","Cable",3,100],[8,"2026-01-08","West","Clothes","Jeans",1,900],
 [9,"2026-01-09","North","Food","Oil",2,150],[10,"2026-01-10","South","Tech","USB",None,200],
 [11,"2026-01-11","East","Clothes","Cap",3,None],[12,"2026-01-12","West","Food","Tea",2,120],
 [13,"2026-01-13","North","Tech","Webcam",1,1200],[14,"2026-01-14","South","Clothes","Jacket",2,1500],
 [15,"2026-01-15","East","Food","Sugar",4,45]
]
cols=["Order_ID","Date","Region","Category","Product","Units_Sold","Unit_Price"]
df=pd.DataFrame(data,columns=cols)
df=pd.concat([df,df.iloc[[0,1]]],ignore_index=True).drop_duplicates()
df["Units_Sold"]=df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"]=df["Unit_Price"].fillna(df["Unit_Price"].median())
df["Total_Sales"]=df["Units_Sold"]*df["Unit_Price"]
print("Cleaned data:\\n",df)
print("\\nLOC:\\n",df.loc[df["Total_Sales"]>500])
print("\\nILOC first five:\\n",df.iloc[:5])
print("\\nRegion summary:\\n",df.groupby("Region")["Total_Sales"].agg(["sum","mean","count"]))
print("\\nCategory summary:\\n",df.groupby("Category")["Total_Sales"].agg(["sum","mean","count"]))
print("\\nDescribe:\\n",df.describe(include="all"))
df.to_csv("cleaned_sales.csv",index=False)
