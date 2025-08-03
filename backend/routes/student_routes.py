from flask import Blueprint, request, jsonify
from ..models import db, Student, Assignment

student_bp = Blueprint('student_bp', __name__)

@student_bp.route('/students', methods=['POST'])
def create_student():
    data = request.json
    print(data)
    student = Student(name=data['name'], email=data['email'])
    db.session.add(student)
    db.session.commit()
    return jsonify({'message': 'Student created successfully'}), 201

@student_bp.route('/students/<int:student_id>/assignments', methods=['POST'])
def submit_assignment(student_id):
    data = request.json
    assignment = Assignment(
        title=data['title'],
        content=data['content'],
        status='submitted',
        student_id=student_id
    )
    db.session.add(assignment)
    db.session.commit()
    return jsonify({'message': 'Assignment submitted'}), 201

@student_bp.route('/students/<int:student_id>/assignments', methods=['GET'])
def get_assignments_for_student(student_id):
    student = Student.query.get(student_id)
    if not student:
        return jsonify({'error': 'Student not found'}), 404

    assignments = Assignment.query.filter_by(student_id=student.id).all()
    assignment_list = [
        {
            'id': a.id,
            'title': a.title,
            'content': a.content,
            'status': a.status
        } for a in assignments
    ]
    return jsonify({'assignments': assignment_list})