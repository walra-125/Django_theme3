from tables import views
import views
from django.urls import path

from .views import detail, index, TableListView, TableDetailView

app_name = 'tables'

urlpatterns = [
    path('', TableListView.as_view(), name = 'index'),
    path('table/<int:pk>/', TableDetailView.as_view, name = 'table_detail'),
]