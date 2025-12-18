from gc import get_objects

from django.http import HttpResponseRedirect
from django.shortcuts import render, get_object_or_404, get_list_or_404
from django.urls import reverse_lazy, reverse
from django.views.decorators.http import require_GET, require_http_methods
from django.views.generic import CreateView
from pkg_resources import require

from bboard.forms import BbForm
from bboard.models import Bb, Rubric

from django.shortcuts import render, get_object_or_404, redirect
from .models import Task


def task_list(request):
    tasks = Task.objects.all()
    return render(request, 'tasks/list.html', {'tasks': tasks})


def task_detail(request, id):
    task = get_object_or_404(Task, id=id)
    return render(request, 'tasks/detail.html', {'task': task})


def task_add(request):
    if request.method == 'POST':
        Task.objects.create(
            title=request.POST.get('title'),
            description=request.POST.get('description')
        )
        return redirect('tasks:list')

    return render(request, 'tasks/add.html')


def task_delete(request, id):
    task = get_object_or_404(Task, id=id)
    task.delete()
    return redirect('tasks:list')


def task_edit(request, id):
    task = get_object_or_404(Task, id=id)

    if request.method == 'POST':
        task.title = request.POST.get('title')
        task.description = request.POST.get('description')
        task.save()
        return redirect('tasks:detail', id=id)

    return render(request, 'tasks/edit.html', {'task': task})


def index(request):
    bbs = Bb.objects.all()
    rubrics = Rubric.objects.all()
    context = {'bbs': bbs, 'rubrics': rubrics}

    return render(request, 'index.html', context)


def by_rubric(request, rubric_id):
    bbs = Bb.objects.filter(rubric=rubric_id)
    rubrics = Rubric.objects.all()
    current_rubric = Rubric.objects.get(pk=rubric_id)
    context = {'bbs': bbs, 'rubrics': rubrics, 'current_rubric': current_rubric}
    return render(request, 'by_rubric.html', context)


class BbCreateView(CreateView):
    template_name = 'create.html'
    form_class = BbForm
    success_url = reverse_lazy('index')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['rubrics'] = Rubric.objects.all()
        return context


def add(request):
    bbf = BbForm()
    context = {'form': bbf}
    return render(request, 'add.html', context)


@require_http_methods(['GET', 'POST'])
def add_and_save(request):
    rubrics = get_list_or_404(Rubric)

    if request.method == 'POST':
        bbf = BbForm(request.POST)
        if bbf.is_valid():
            bbf.save()
            return HttpResponseRedirect(
                reverse('bboard:by_rubric', kwargs={'rubric_id': bbf.cleaned_data['rubric'].pk}))
        else:
            context = {'form': bbf, 'rubrics': rubrics}
            return render(request, 'add.html', context)

    else:
        bbf = BbForm()
        context = {'form': bbf, rubrics: rubrics}
        return render(request, 'add.html', context)


def bb_detail(request, bb_id):
    bb = get_object_or_404(Bb, pk=bb_id)
    context = {'bb': bb}
    return render(request, 'bb_detail.html', context)
