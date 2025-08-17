from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render
from django.http import HttpResponse
from django.views.generic import DetailView, ListView

from tables.models import Table

def index(request):
    template_name = 'index.html'
    context = {'tables': Table.objects.all()}
    return render(request, template_name, context)

def tables(request):
    return HttpResponse("<h1>Рабочие места</h1>")

def employees(request):
    return HttpResponse("<h1>Сотрудники</h1>")

def detail(request, pk):
    template_name = 'table_detail.html'
    context = {'Table': Table.objects.get (pk=pk)}
    return render(request, template_name, context)

class TableDetailView(DetailView):
    model = Table

class TableListView(LoginRequiredMixin, ListView):
    model = Table