from backend import app,db
from backend.config import Config
from backend.routes.student_routes import student_bp
from backend.routes.mentor_routes import mentor_bp

app.config.from_object(Config)

db.init_app(app)

with app.app_context():
    db.create_all()

app.register_blueprint(student_bp)
app.register_blueprint(mentor_bp)

if __name__ == '__main__':
    app.run(host='0.0.0.0',debug=True)
