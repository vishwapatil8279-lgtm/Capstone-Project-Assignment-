import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

def load_csv(path):
    try:
        return pd.read_csv(path)
    except FileNotFoundError:
        print("File not found:",path)
        return None

def validate(df,name):
    print(name)
    print(df.head())
    print(df.info())
    print(df.isnull().sum())
    print("Duplicates:",df.duplicated().sum())

with open('Capstone Orders.csv','r') as f:
    print(f.readline())
with open('Capstone Customers.csv','r') as f:
    print(f.readline())

orders=load_csv('Capstone Orders.csv')
customers=load_csv('Capstone Customers.csv')
validate(orders,'Orders')
validate(customers,'Customers')

df=pd.merge(customers,orders,on='CustomerID',how='inner')
df=df.drop_duplicates()
df=df.fillna(0)
df.head()


sales=df['Sales'].to_numpy()
profit=df['Profit'].to_numpy()
print(np.mean(sales),np.std(sales),np.min(sales),np.max(sales))
sales_norm=(sales-sales.min())/(sales.max()-sales.min())
loss=np.where(profit<0)
print(loss)


df['Profit Margin']=df['Profit']/df['Sales']*100
if 'Quantity' in df.columns:
    df['Profit per Unit']=df['Profit']/df['Quantity']
summary=df.groupby('Region').agg({'Sales':['sum','mean'],'Profit':['sum','mean']})
print(summary)
pivot=pd.pivot_table(df,index='Region',columns='Category',values='Sales',aggfunc='sum')
print(pivot)
corr=df.corr(numeric_only=True)
print(corr)

Q1=df['Sales'].quantile(.25)
Q3=df['Sales'].quantile(.75)
IQR=Q3-Q1
outliers=df[(df['Sales']<Q1-1.5*IQR)|(df['Sales']>Q3+1.5*IQR)]
print(outliers)


sns.barplot(data=df,
x="Region",
y="Sales")
plt.title("Sales by Region")
plt.show()

if 'OrderDate' in df.columns:
    df['OrderDate']=pd.to_datetime(df['OrderDate'])
    df.groupby(df['OrderDate'].dt.to_period('M'))['Sales'].sum().plot(figsize=(8,4)); plt.show()
sns.histplot(df['Profit']); plt.show()

sns.scatterplot(data=df,x='Sales',y='Profit'); plt.show()

sns.heatmap(corr,annot=True,cmap='coolwarm'); plt.show()


import pandas as pd

df = pd.read_csv("Capstone Orders.csv")

# Export cleaned data
df.to_excel("Cleaned_Capstone_Data.xlsx", index=False)

print("Excel file exported successfully!")

