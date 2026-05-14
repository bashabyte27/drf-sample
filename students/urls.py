from django.urls import path, include
from . import views

app_name = 'students'
urlpatterns = [
    path('', views.students_list, name='student-list'),
]