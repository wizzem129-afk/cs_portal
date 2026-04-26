from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy
import os

app = Flask(__name__)
# This sets up a simple database just for your courses
basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'portal.db')
db = SQLAlchemy(app)

# We only need ONE model now: Courses
class Course(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    youtube_id = db.Column(db.String(100))

@app.route('/')
def dashboard():
    return render_template('index.html')

@app.route('/courses')
def courses_page():
    # This pulls your YouTube videos from the database
    all_courses = Course.query.all()
    return render_template('courses.html', courses=all_courses)

@app.route('/quizzes')
def quizzes_page():
    return render_template('quizzes.html')

# THIS IS THE NEW PART: Simple and no crashes!
@app.route('/toolbox')
def toolbox_page():
    return render_template('toolbox.html')

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        # This adds your first YouTube course automatically
        if not Course.query.first():
            db.session.add(Course(name="Python Beginner", youtube_id="kqtD5dpn9C8"))
            db.session.commit()
    app.run(debug=True)