from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from .form import TodoForm
from .models import Todo

def homepage(request):
    return render(request, "todo/index.html", {})


def task_creation(request):
    form = TodoForm()
    if request.method == "POST":
        form = TodoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect(task_creation)
        else:
            return HttpResponse("Invalid Todo Data")
        
    return render(request, "todo/taskCreation.html", {'form': form})






def todoList(request):
    todos = Todo.objects.all()

    if request.method == "POST":

        # DELETE ACTION
        if 'delete' in request.POST:
            todo_id = request.POST.get('delete')

            todo = Todo.objects.filter(id=todo_id).first()
            if todo:
                todo.delete()
            return redirect('todoList')

        # EDIT ACTION
        elif 'edit' in request.POST:
            todo_id = request.POST.get('edit')
            return redirect(edit_todo, todo_id = todo_id)

    return render(request, 'todo/todoList.html', {'todos': todos})


def edit_todo(request, todo_id):
    todo = get_object_or_404(Todo, id=todo_id)
    if request.method == "POST":
        form = TodoForm(request.POST, instance=todo)
        if form.is_valid():
            form.save()
            return redirect('todoList')
    else:
        form = TodoForm(instance=todo)

    return render(request, 'todo/edit_todo.html', {'form': form})

