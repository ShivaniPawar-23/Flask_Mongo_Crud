from mongo import students
from bson import ObjectId

def add_student(data):
    return students.insert_one(data)

def get_all_students():
    return list(students.find())

def get_student_by_id(id):
    
    student = students.find_one({"_id": ObjectId(id)})
    return student

def update_student_by_id(id, data):
    
    breakpoint()
    return students.update_one({"_id": ObjectId(id)}, {"$set": data})

def update_student_by_id1(id, data):
    
    return students.update_one({"_id": ObjectId(id)}, {"$set": data})


def delete_student_by_id(id):
    return students.delete_one({"_id": ObjectId(id)})