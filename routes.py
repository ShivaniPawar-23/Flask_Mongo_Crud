from flask import request, jsonify
from models import add_student, get_all_students, get_student_by_id, update_student_by_id, delete_student_by_id, update_student_by_id1


def register_routes(app):

  @app.route("/students", methods=["POST"])
  def create_student():

    data = request.get_json()

    add_student(data)

    return jsonify({
        "message": "Student added successfully",
    }), 201




  @app.route("/students", methods=["GET"])
  def get_students():

    students = get_all_students()

    for student in students:
        student["_id"] = str(student["_id"])
        
    return jsonify(students), 200
  



  @app.route("/students/<id>", methods=["GET"])
  def get_student(id):
    student = get_student_by_id(id)

    if student:
        student["_id"] = str(student["_id"])
         
        return jsonify(student)
    
    return jsonify({"message": "Student not found"}), 404



 
  @app.route("/students/<id>", methods=["PUT"])
  def update_student_put(id):

    data = request.get_json()
    result = update_student_by_id(id, data)

    if result.modified_count > 0:
        return jsonify({"message": "Student updated successfully"})
    
    return jsonify({"message": "Student not found or no changes made"}), 404


   
  @app.route("/students/<id>", methods=["PATCH"])
  def update_student_patch(id):
     
     data = request.get_json()
     result = update_student_by_id1(id, data)

     if result.matched_count == 0:
        return jsonify({"message": "Student not found"}), 404
     
     if result.modified_count == 0:
        return jsonify({"message": "No changes made"}), 200
     
     return jsonify({"message": "Student updated successfully!"}), 200
  


  
  @app.route("/students/<id>", methods=["DELETE"])
  def delete_student(id):

    result = delete_student_by_id(id)

    if result.deleted_count > 0:
        return jsonify({"message": "Student deleted successfully"})
    
    return jsonify({"message": "Student not found"}), 404

    


