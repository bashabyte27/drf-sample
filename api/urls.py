from django.urls import path
from . import views
app_name = 'api'

urlpatterns = [
    path('students/', views.studentsview, name='students-view'),
    path('students/<int:pk>',views.student_detail_view,name='student-view'),
    path('Employees/',views.EmployeeView.as_view(),name="Employees-view"),

]
