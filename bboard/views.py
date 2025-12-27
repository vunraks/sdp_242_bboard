from django.http import HttpResponseRedirect
from django.shortcuts import get_list_or_404
from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse_lazy, reverse
from django.utils import timezone
from django.views import View
from django.views.decorators.http import require_http_methods
from django.views.generic import DetailView, ListView, FormView, UpdateView, DeleteView

from bboard.forms import BbForm
from bboard.models import Bb, Rubric
from .forms import TaskForm
from .models import Task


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


# class BbCreateView(CreateView):
#     template_name = 'create.html'
#     form_class = BbForm
#     success_url = reverse_lazy('index')
#
#     def get_context_data(self, **kwargs):
#         context = super().get_context_data(**kwargs)
#         context['rubrics'] = Rubric.objects.all()
#         return context


# class BbCreateView(CreateView):
#     template_name = 'create.html'
#     model = Bb
#     form_class = BbForm


class BbCreateView(View):
    def get(self, request, *args, **kwargs):
        form = BbForm()
        context = {'form': form, 'rubrics': Rubric.objects.all()}
        return render(request, 'create.html', context)

    def post(self, request, *args, **kwargs):
        form = BbForm(request.POST)
        if form.is_valid():
            form.save()
            return HttpResponseRedirect(reverse('bboard:index'))
        else:
            context = {'form': form, 'rubrics': Rubric.objects.all()}
            return render(request, 'create.html', context)


class BbRubricBbsView(FormView):
    template_name = 'create.html'
    form_class = BbForm
    initial = {'price': 0.0}

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['rubrics'] = Rubric.objects.all()
        return context

    def form_valid(self, form):
        form.save()
        return super().get_form(form)

    def get_success_url(self):
        return reverse('bboard:index',
                       kwargs={'rubric_id': self.object.cleaned_data['rubric'].pk})

    def get_form(self, form_class=None):
        self.object = super().get_form(form_class)
        return self.object

    def get_success_url(self):
        return reverse('by_rubric', kwargs={'rubric_id': self.object.cleaned_data['rubric'].pk})


class BbEditView(UpdateView):
    template_name = 'bb_form.html'
    model = Bb
    form_class = BbForm
    success_url = reverse_lazy('bboard:index')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['rubrics'] = Rubric.objects.all()
        return context


class BbDeleteView(DeleteView):
    model = Bb
    success_url = '/{rubric_id}'
    template_name = 'bb_confirm_delete.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['rubrics'] = Rubric.objects.all()
        return context


# class BbRubricBbsView(TemplateView):
#     template_name = 'by_rubric.html'
#
#     def get_context_data(self, **kwargs):
#         context = super().get_context_data(**kwargs)
#         context['bbs'] = Bb.objects.filter(rubric=context['rubric_id'])
#         context['rubrics'] = Rubric.objects.all()
#         context['current_rubrics'] = Rubric.objects.get(pk=context['rubric_id'])
#         return context


class BbRubricBbsView(ListView):
    template_name = 'by_rubric.html'
    context_object_name = 'bbs'

    def get_queryset(self):
        return Bb.objects.filter(rubric=self.kwargs['rubric_id'])

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['rubrics'] = Rubric.objects.all()
        context['current_rubrics'] = Rubric.objects.get(pk=self.kwargs['rubric_id'])
        return context


class BbDetailView(DetailView):
    model = Bb
    template_name = 'bb_detail.html'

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


def task_list(request):
    """Список задач с демонстрацией тегов и фильтров"""
    tasks = Task.objects.all().order_by('due_date')

    context = {
        'tasks': tasks,
        'now': timezone.now(),
        'sample_list': ['Первый', 'Второй', 'Третий'],
        'sample_dict': {'ключ1': 'значение1', 'ключ2': 'значение2'},
        'empty_list': [],
        'number': 42,
        'text': 'Пример текста для фильтров',
    }
    return render(request, 'layout/task_list.html', context)


def task_detail(request, pk):
    """Детали задачи с демонстрацией фильтров"""
    task = get_object_or_404(Task, pk=pk)

    # Дополнительные данные для демонстрации
    context = {
        'task': task,
        'now': timezone.now(),
        'html_text': '<b>Жирный текст</b> и <script>alert("опасность")</script>',
    }
    return render(request, 'layout/task_detail.html', context)


def create_task(request):
    """Создание новой задачи"""
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('task_list')
    else:
        form = TaskForm()

    return render(request, 'layout/task_form.html', {'form': form})


def task_demo_tags(request):
    """Страница для демонстрации ВСЕХ тегов и фильтров (ДЗ №22)"""
    tasks = Task.objects.all()[:5]

    # Разные данные для демонстрации
    context = {
        'tasks': tasks,
        'now': timezone.now(),
        'user_name': 'Василий',
        'price': 1234.5678,
        'items': ['Яблоко', 'Банан', 'Апельсин', 'Груша', 'Киви'],
        'dict_data': {'name': 'Иван', 'age': 25, 'city': 'Москва'},
        'empty_var': None,
        'long_text': 'Очень длинный текст, который нужно обрезать для демонстрации фильтров truncate',
        'html_content': '<div style="color: red;">Красный текст</div>',
        'number_list': [1, 2, 3, 4, 5],
        'boolean_var': True,
        'url_name': 'task_list',
    }
    return render(request, 'layout/task_demo_tags.html', context)
