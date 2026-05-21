from flask import Blueprint, render_template

task_bp = Blueprint('tasks', __name__,template_folder='templates')

task_db = [
    {'id': 1, 'title': 'Купить хлеб', 'description': 'успеть до закрытыя'},
    {'id': 2, 'title': 'Заменить масло', 'description': 'Заехать в СТО'},
    {'id': 3, 'title': 'Выполнить ДЗ', 'description': 'До след. урока'},
    {'id': 4, 'title': 'Реализовать CRUD', 'description': 'Дедлайн до завтра'},



]


@task_bp.route('/all_tasks')
def get_all_tasks():
    return render_template('tasks.html', task_db=task_db)

@task_bp.route('/task/<int:id>')
def detail_tastk(id):
    task_one = []
    for task in task_db:
        if task.get('id')==id:
            task_one.append(task)
    return render_template('detail.html',task_one=task_one)