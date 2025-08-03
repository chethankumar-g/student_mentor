from flask import Blueprint, jsonify, request
from ..models import db, Mentor, StudentAssignmentMap, Student, Assignment

mentor_bp = Blueprint('mentor_bp', __name__)

@mentor_bp.route('/mentors', methods=['POST'])
def create_student():
    data = request.json
    print(data)
    mentor = Mentor(name=data['name'], email=data['email'])
    db.session.add(mentor)
    db.session.commit()
    return jsonify({'message': 'Mentor created successfully'}), 201

@mentor_bp.route('/mentors/<int:mentor_id>/assignments', methods=['GET'])
def get_assignments_for_mentor(mentor_id):
    mappings = StudentAssignmentMap.query.filter_by(mentor_id=mentor_id).all()
    assignments = []
    for map in mappings:
        student = Student.query.get(map.student_id)
        for a in student.assignments:
            assignments.append({
                'student_name': student.name,
                'title': a.title,
                'content': a.content,
                'status': a.status
            })
    return jsonify({'assignments': assignments})

@mentor_bp.route('/mentors/<int:mentor_id>/students', methods=['GET'])
def get_students_for_mentor(mentor_id):
    mentor = Mentor.query.get(mentor_id)
    if not mentor:
        return jsonify({'error': 'Mentor not found'}), 404
    students = Student.query.all()
    student_list = [
        {
            'id': s.id,
            'name': s.name,
            'email': s.email
        }
        for s in students
    ]
    return jsonify({'students': student_list})