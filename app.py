from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://postgres:2724@localhost/task_manager'

db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), unique=True)
    password = db.Column(db.String(100))
class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100))
    description = db.Column(db.String(200))
    status = db.Column(db.String(20))

@app.route('/')
def home():
    return "Home Page"

@app.route('/register', methods=['GET', 'POST'])
def register():

    if request.method == 'POST':

        username = request.form['username']
        password = request.form['password']

        new_user = User(username=username, password=password)

        db.session.add(new_user)
        db.session.commit()

        return "User Registered Successfully"

    return render_template('register.html')
@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':

        username = request.form['username']
        password = request.form['password']

        user = User.query.filter_by(username=username, password=password).first()

        if user:
            return "Login Successful"

        else:
            return "Invalid Username or Password"

    return render_template('login.html')
@app.route('/add_task', methods=['GET', 'POST'])
def add_task():

    if request.method == 'POST':

        title = request.form['title']
        description = request.form['description']
        status = request.form['status']

        new_task = Task(
            title=title,
            description=description,
            status=status
        )

        db.session.add(new_task)
        db.session.commit()

        return "Task Added Successfully"

    return render_template('add_task.html')
@app.route('/view_tasks')
def view_tasks():

    tasks = Task.query.all()

    return render_template('view_tasks.html', tasks=tasks)
@app.route('/delete_task/<int:id>')
def delete_task(id):

    task = Task.query.get(id)

    db.session.delete(task)
    db.session.commit()

    return redirect('/view_tasks')
@app.route('/dashboard')
def dashboard():

    total_tasks = Task.query.count()

    completed_tasks = Task.query.filter_by(status='Completed').count()

    pending_tasks = Task.query.filter_by(status='Pending').count()

    if total_tasks > 0:
        completion_percentage = (completed_tasks / total_tasks) * 100
    else:
        completion_percentage = 0

    return render_template(
        'dashboard.html',
        total_tasks=total_tasks,
        completed_tasks=completed_tasks,
        pending_tasks=pending_tasks,
        completion_percentage=round(completion_percentage, 2)
    )
if __name__ == '__main__':

    with app.app_context():
        db.create_all()

    app.run(debug=True)