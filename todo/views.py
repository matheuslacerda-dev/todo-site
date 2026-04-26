from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse_lazy
from django.views.generic import (
    CreateView,
    DeleteView,
    DetailView,
    ListView,
    UpdateView,
)

from todo.models import Tag, Task

# Create your views here.


def index(request: HttpRequest) -> HttpResponse:
    return render(request, "index.html")


def toggle_task_status(request: HttpRequest, pk: int) -> HttpResponse:
    task = get_object_or_404(Task, pk=pk)
    task.is_done = not task.is_done
    task.save()
    return redirect("todo:task_list")


class TaskListView(ListView):
    model = Task
    template_name = "task_list.html"
    context_object_name = "tasks"


class TaskDetailView(DetailView):
    model = Task
    template_name = "task_detail.html"
    context_object_name = "task"


class TaskCreateView(CreateView):
    model = Task
    template_name = "task_form.html"
    fields = ["content", "deadline", "is_done", "tags"]
    success_url = reverse_lazy("todo:task_list")


class TaskUpdateView(UpdateView):
    model = Task
    template_name = "task_form.html"
    fields = ["content", "deadline", "is_done", "tags"]
    success_url = reverse_lazy("todo:task_list")


class TaskDeleteView(DeleteView):
    model = Task
    template_name = "task_confirm_delete.html"
    success_url = reverse_lazy("todo:task_list")


class TagListView(ListView):
    model = Tag
    template_name = "tag_list.html"
    context_object_name = "tags"


class TagDetailView(DetailView):
    model = Tag
    template_name = "tag_detail.html"
    context_object_name = "tag"


class TagCreateView(CreateView):
    model = Tag
    template_name = "tag_form.html"
    fields = ["name"]
    success_url = reverse_lazy("todo:tag_list")


class TagUpdateView(UpdateView):
    model = Tag
    template_name = "tag_form.html"
    fields = ["name"]
    success_url = reverse_lazy("todo:tag_list")


class TagDeleteView(DeleteView):
    model = Tag
    template_name = "tag_confirm_delete.html"
    success_url = reverse_lazy("todo:tag_list")
