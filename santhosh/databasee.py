import pymongo
myclient=pymongo.MongoClient("mongodb://localhost:27017/")
mydb=myclient["Person1"]
mycol=mydb["customer"]
mylist=[{"name":"santhosh","adress":"Anna nagar"},
        {"name":"Anandha Pandi","adress":"Market"},
        {"name":"Saravana","adress":"KTC Nagar"},
        {"name":"Tharun Raj","adress":"Indra Nagar"},
        {"name":"Selvam","adress":"Krishnampuram"},
        {"name":"Sabeer","adress":"Mellapalayam"},]
x=mycol.insert_many(mylist)

myclient=pymongo.MongoClient("mongodb://localhost:27017/")
mydb=myclient["Person1"]
mycol=mydb["customer"]
x=mycol.find_one()
print(x)


        
myclient=pymongo.MongoClient("mongodb://localhost:27017/")
mydb=myclient["Person1"]
mycol=mydb["customer"]
for x in mycol.find():
    print(x)

import pymongo
myclient=pymongo.MongoClient("mongodb://localhost:27017/")
mydb=myclient["Person"]
mycol=mydb["customers"]
myquery={"address":{"$gt":"S"}}
mydoc=mycol.find(myquery)
for x in mydoc:
    print(x)


