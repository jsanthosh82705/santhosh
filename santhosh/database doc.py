import pymongo
myclient=pymongo.MongoClient("mongodb://localhost:27017/")
mydb=myclient["mydata"]
mycol=mydb["what"]
mylist=[{"name":"Anadha","address":"apple2"},
        {"name":"Peratchi","address":"pine vally3"},
        {"name":"sandy","address":"Green grace"},
        {"name":"Ben","address":"Chuck"}]
x=mycol.insert_many(mylist)
