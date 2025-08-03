# routes.py

from flask import Flask, request, jsonify
from models import db, Student, Assignment

@app.route('/student/<int:student_id>/assignments', methods=['POST'])
def submit_assignment(student_id):
    data = request.get_json()

    student = Student.query.get(student_id)
    if not student:
        return jsonify({'error': 'Student not found'}), 404

    # Check if mentor_id is given and matches the student's mentor
    mentor_id = data.get('mentor_id')
    if not mentor_id or mentor_id != student.mentor_id:
        return jsonify({'error': 'Student can only submit to their own mentor'}), 403

    assignment = Assignment(
        title=data.get('title'),
        content=data.get('content'),
        student_id=student_id
    )
    db.session.add(assignment)
    db.session.commit()

    return jsonify({'message': 'Assignment submitted successfully'}), 201
