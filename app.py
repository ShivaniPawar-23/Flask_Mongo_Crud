from flask import Flask
from routes import register_routes

app = Flask(__name__)

register_routes(app)

if __name__ == "__main__":
   app.run(debug=True)


# @app.route("/students", methods=["POST"])
# def add_student():
#     data = request.get_json()

#     result = students.insert_one(data)

#     return jsonify({
#         "message": "Student added successfully",
#         "id": str(result.inserted_id)
#     }), 201


# @app.route("/students", methods=["GET"])
# def get_students():
    
#     students_list = []

#     for student in students.find():
#         student["_id"] = str(student["_id"])
#         students_list.append(student)

#     return jsonify(students_list), 200



# @app.route("/students/<id>", methods=["GET"])
# def get_student(id):
#     student = students.find_one(
#         {"_id": ObjectId(id)}
#     )

#     if student:
#         student["_id"] = str(student["_id"])
         
#         return jsonify(student)
    
#     return jsonify({"message": "Student not found"}), 404



# @app.route("/students/<id>", methods=["PUT"])
# def update_student(id):
#     data = request.get_json()

#     result = students.update_one(
#         {"_id": ObjectId(id)},
#         {"$set": data}
#     )

#     if result.modified_count > 0:
#         return jsonify({"message": "Student updated successfully"})
    
#     return jsonify({"message": "Student not found or no changes made"}), 404



# @app.route("/students/<id>", methods=["DELETE"])
# def delete_student(id):
#     result = students.delete_one({"_id": ObjectId(id)})

#     if result.deleted_count > 0:
#         return jsonify({"message": "Student deleted successfully"})
    
#     return jsonify({"message": "Student not found"}), 404


# if __name__ == "__main__":
#     app.run(debug=True)
    


