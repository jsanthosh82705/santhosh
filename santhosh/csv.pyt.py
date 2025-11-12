import csv
data=["Month","1958","1959","1960"]
x=[
["JAN",340,360,417],
["FEB",318,324,391],
["MAR",362,406,419],
["APR",348,396,461],
["MAY",363,420,472],
["JUN",450,650,750],
["JUL",100,200,300],
["AUG",400,500,600],
["SEP",700,800,900],
["OCT",150,250,350],
["NOV",450,550,650],
["DEC",750,850,950],
]
y="ABC.csv"
with open(y,'w')as work:
    z=csv.writer(work)
    z.writerow(data)
    z.writerows(x)
import csv
with open('ABC.csv','r')as file:
    csv_rows=csv.reader(file)
    for row in csv_rows:
        print(row)

import pandas as pd
csv=pd.read_csv("team.csv",skiprows=1)
df_csv=pd.DataFrame(data=csv)
transposed_csv=df_csv.T
print(trnsposed_csv)
pd.read_csv('ABC.csv',header=None).T.to_csv('asd.csv',header=False,index=True)
