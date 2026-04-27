from flask import Flask, request, redirect, url_for, render_template_string

app = Flask(__name__)

tasks = []

HTML = '''
<!DOCTYPE html>
<html>
<head>
    <title>Task Manager</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    <style>
        body {
            background: linear-gradient(to right, #1f4037, #99f2c8);
        }
        .card {
            border-radius: 15px;
        }
        .done {
            text-decoration: line-through;
            color: gray;
        }
    </style>
</head>
<body>

<div class="container mt-5">
    <div class="card shadow-lg p-4">
        <h2 class="text-center mb-4">📌 Task Manager</h2>

        <form method="POST" action="/add" class="input-group mb-3">
            <input type="text" name="task" class="form-control" placeholder="Enter a new task..." required>
            <button class="btn btn-success">Add</button>
        </form>

        <div class="list-group">
            {% for task in tasks %}
            <div class="list-group-item d-flex justify-content-between align-items-center">
                
                <div>
                    {% if task.done %}
                        <span class="done">{{task.text}}</span>
                        <span class="badge bg-success ms-2">Done</span>
                    {% else %}
                        <span>{{task.text}}</span>
                        <span class="badge bg-warning text-dark ms-2">Pending</span>
                    {% endif %}
                </div>

                <div>
                    <a href="/toggle/{{loop.index0}}" class="btn btn-sm btn-outline-primary">✔</a>
                    <a href="/edit/{{loop.index0}}" class="btn btn-sm btn-outline-secondary">Edit</a>
                    <a href="/delete/{{loop.index0}}" class="btn btn-sm btn-outline-danger">Delete</a>
                </div>

            </div>
            {% endfor %}
        </div>

    </div>
</div>

</body>
</html>
'''

@app.route('/')
def home():
    return render_template_string(HTML, tasks=tasks)

@app.route('/add', methods=['POST'])
def add():
    task_text = request.form['task']
    tasks.append({"text": task_text, "done": False})
    return redirect(url_for('home'))

@app.route('/delete/<int:index>')
def delete(index):
    tasks.pop(index)
    return redirect(url_for('home'))

@app.route('/toggle/<int:index>')
def toggle(index):
    tasks[index]['done'] = not tasks[index]['done']
    return redirect(url_for('home'))

@app.route('/edit/<int:index>', methods=['GET', 'POST'])
def edit(index):
    if request.method == 'POST':
        tasks[index]['text'] = request.form['task']
        return redirect(url_for('home'))

    return f'''
    <div style="padding:20px;">
        <h3>Edit Task</h3>
        <form method="POST">
            <input type="text" name="task" value="{tasks[index]['text']}" required>
            <button type="submit">Save</button>
        </form>
    </div>
    '''

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)