import pandas as pd
import matplotlib.pyplot as plt
data={
    "Name": ["Arun","Arun","Priya","Ravi"],
    "Marks": [85,85,None,78],
    "City": ["chennai","chennai","Chennai","CHENNAI"],
    }
df = pd.DataFrame(data)
df=df.drop_duplicates()
df["City"]=df["City"].str.title()
df["Marks"]=df["Marks"].fillna(df["Marks"].mean())
print(df)
plt.bar(df["Name"], df["Marks"])
plt.xlabel("Student Name")
plt.ylabel("Marks")
plt.title("Student Marks")
plt.show()
