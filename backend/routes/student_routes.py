from flask import Blueprint, request, jsonify
from ..models import db, Student, Assignment

student_bp = Blueprint('student_bp', __name__)

@student_bp.route('/students', methods=['POST'])
def create_student():
    data = request.json
    print(data)
    student = Student(name=data['name'], email=data['email'], mentor_id=data['mentor_id'])
    db.session.add(student)
    db.session.commit()
    return jsonify({'message': 'Student created successfully'}), 201

@student_bp.route('/students/<int:student_id>/assignments', methods=['POST'])
def submit_assignment(student_id):
    data = request.get_json()

    student = Student.query.get(student_id)
    if not student:
        return jsonify({'error': 'Student not found'}), 404

    mentor_id = data.get('mentor_id')
    if not mentor_id or mentor_id != student.mentor_id:
        print(f'{data}\n{student.mentor_id}')
        return jsonify({'error': 'Student can only submit to their own mentor'}), 403

    assignment = Assignment(
        title=data.get('title'),
        content=data.get('content'),
        student_id=student_id
    )
    db.session.add(assignment)
    db.session.commit()

    return jsonify({'message': 'Assignment submitted successfully'}), 201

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
            'student_id':a.student_id
        } for a in assignments
    ]
    return jsonify({'assignments': assignment_list})