'''import pymongo
mydb=pymongo.MongoClient("mongodb://localhost:27017/")
mydb=myclient["gamer"]
mydb=mydb["game"]
for x in mycol.find({},{"_id":0,"name":1,"address":1}):
    print(x)'''

import pymongo
myclient=pymongo.mongo.MongoClient("mongodb://localhost:27017/")
mydb=myclient["mydatabase"]
mycol=mydb["customers"]
myquery={"adress":{"$gt":"S"}}
mydoc=mycol.find(myquery)
for x in mydoc:
    print(x)

    
