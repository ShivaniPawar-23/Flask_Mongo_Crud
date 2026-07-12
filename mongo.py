from pymongo import MongoClient

# Connect to MongDB
client = MongoClient("mongodb://localhost:27017/")

# Select database
db = client["college"]

# Select collection
students = db["students"]
