from django.shortcuts import render, redirect
from django.http import HttpResponseNotFound
from django.views.decorators.csrf import csrf_exempt
from .models import Task


def get_all_tasks(request):
    tasks = Task.objects.all()
    return render(request, "tasks_list.html", {"tasks": tasks})


def get_task_by_id(request, task_id):
    try:
        task = Task.objects.get(id=task_id)
    except Task.DoesNotExist:
        return HttpResponseNotFound("Задача не найдена")

    return render(request, "task_detail.html", {"task": task})


@csrf_exempt
def create_task(request):
    if request.method == "POST":
        title = request.POST.get("title")
        description = request.POST.get("description", "")
        code = request.POST.get("code", 0)

        if not title:
            return HttpResponseNotFound("Ошибка: требуется title")

        Task.objects.create(
            title=title,
            description=description,
            code=code,
        )
        return redirect("/tasks/")

    return render(request, "task_create.html")


@csrf_exempt
def update_task(request, task_id):
    try:
        task = Task.objects.get(id=task_id)
    except Task.DoesNotExist:
        return HttpResponseNotFound("Задача не найдена")

    if request.method == "POST":
        task.title = request.POST.get("title", task.title)
        task.description = request.POST.get("description", task.description)
        task.code = request.POST.get("code", task.code)
        task.is_done = "is_done" in request.POST
        task.save()

        return redirect(f"/tasks/{task_id}/")

    return render(request, "task_update.html", {"task": task})


@csrf_exempt
def delete_task(request, task_id):
    try:
        task = Task.objects.get(id=task_id)
    except Task.DoesNotExist:
        return HttpResponseNotFound("Задача не найдена")

    if request.method == "POST":
        task.delete()
        return redirect("/tasks/")

    return render(request, "task_delete_confirm.html", {"task": task})
