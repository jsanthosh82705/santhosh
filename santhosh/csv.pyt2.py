import csv
with open('ABC.csv','r')as file:
    csv_rows=csv.reader(file)
    for row in csv_rows:
        print(row)

import pandas as pd
csv-pd.read_csv("team.csv",skiprows=1)
df_csv=pd.Dataframe(data=csv)
transposed_csv=df=csv.T
print(trnsposed_csv)
pd.read_csv('ABC.CSV',header=none).T.to_csv('asd.csv',header=False,index=True)
