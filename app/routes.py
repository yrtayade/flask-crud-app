from flask import Blueprint, render_template, request, redirect, url_for, flash
from app import db
from app.models import Student

main = Blueprint('main', __name__)


# READ - List all students
@main.route('/')
def index():
    students = Student.query.order_by(Student.created_at.desc()).all()
    return render_template('index.html', students=students)


# CREATE - Show form & handle submission
@main.route('/create', methods=['GET', 'POST'])
def create():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        course = request.form['course']

        # Check if email already exists
        if Student.query.filter_by(email=email).first():
            flash('Email already registered.', 'error')
            return redirect(url_for('main.create'))

        student = Student(name=name, email=email, course=course)
        db.session.add(student)
        db.session.commit()
        flash('Student added successfully!', 'success')
        return redirect(url_for('main.index'))

    return render_template('create.html')


# UPDATE - Show edit form & handle update
@main.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    student = Student.query.get_or_404(id)

    if request.method == 'POST':
        student.name = request.form['name']
        student.email = request.form['email']
        student.course = request.form['course']
        db.session.commit()
        flash('Student updated successfully!', 'success')
        return redirect(url_for('main.index'))

    return render_template('edit.html', student=student)


# DELETE
@main.route('/delete/<int:id>', methods=['POST'])
def delete(id):
    student = Student.query.get_or_404(id)
    db.session.delete(student)
    db.session.commit()
    flash('Student deleted.', 'success')
    return redirect(url_for('main.index'))