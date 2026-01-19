from django.contrib.auth import get_user
from django.contrib.auth.decorators import permission_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.core.paginator import Paginator
from django.http import HttpResponseRedirect
from django.shortcuts import render, get_object_or_404, get_list_or_404
from django.urls import reverse_lazy, reverse
from django.views import View
from django.views.decorators.http import require_http_methods
from django.views.generic import DetailView, ListView, FormView, UpdateView, DeleteView, CreateView
from rest_framework.decorators import api_view
from rest_framework.response import Response

from bboard.forms import BbForm, ImgForm
from bboard.models import Bb, Rubric, Img
from bboard.serializers import RubricSerializer


def index(request):
    if request.user.is_authenticated:
        pass

    current_user = get_user(request)
    if current_user.is_authenticated:
        pass

    rubrics = Rubric.objects.all()
    bbs = Bb.objects.all()
    paginator = Paginator(bbs, 2)
    if 'page' in request.GET:
        page_num = request.GET['page']
    else:
        page_num = 1
    page = paginator.get_page(page_num)

    context = {'bbs': page.object_list, 'page': page, 'rubrics': rubrics}

    return render(request, 'index.html', context)


def by_rubric(request, rubric_id):
    bbs = Bb.objects.filter(rubric=rubric_id)
    rubrics = Rubric.objects.all()
    current_rubric = Rubric.objects.get(pk=rubric_id)
    context = {'bbs': bbs, 'rubrics': rubrics, 'current_rubric': current_rubric}
    return render(request, 'by_rubric.html', context)


class BbCreateView(LoginRequiredMixin, CreateView):
    template_name = 'create.html'
    form_class = BbForm
    success_url = reverse_lazy('index')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['rubrics'] = Rubric.objects.all()
        return context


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


# @login_required(login_url='/accounts/login/')
@permission_required('bboard.can_change_bb')
def edit(request, pk):
    bb = Bb.objects.get(pk=pk)
    if request.method == 'POST':
        bbf = BbForm(request.POST, instance=bb)
        if bbf.is_valid():
            if bbf.has_changed():
                bbf.save()
            return reverse('by_rubric',
                           kwargs={'rubric_id': bbf.cleaned_data['rubric'].pk})
        else:
            context = {'form': bbf}
            return render(request, 'bb_form.html', context)
    else:
        bbf = BbForm(instance=bb)
        context = {'form': bbf}
        return render(request, 'bb_form.html', context)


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


def add_img(request):
    if request.method == 'POST':
        form = ImgForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return HttpResponseRedirect(reverse('bboard:index'))
    else:
        form = ImgForm()
    imgs = Img.objects.all()

    context = {'form': form, 'imgs': imgs}
    return render(request, 'add_img.html', context)


@api_view(['GET'])
def api_rubrics(request):
    # if request.method == 'GET':
    rubrics = Rubric.objects.all()
    serializer = RubricSerializer(rubrics, many=True)
    # return JsonResponse(serializer.data, safe=False)
    return Response(serializer.data)


@api_view(['GET'])
def api_rubric_detail(request, pk):
    rubric = Rubric.objects.get(pk=pk)
    serializer = RubricSerializer(rubric)
    return Response(serializer.data)
