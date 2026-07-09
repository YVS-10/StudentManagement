from pymongo import MongoClient

MONGO_URI = "mongodb+srv://supreetyellai:Test12345@cluster0.yhlehxz.mongodb.net/"
conn = MongoClient(MONGO_URI)

collection=conn.StudentManager.student