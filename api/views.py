# from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
from students.models import Student
from Employees.models import Employee
from rest_framework.decorators import api_view # type: ignore
#ignore
from rest_framework.response import Response # type: ignore
from .serializers import StudentSerializer, EmployeeSerializer
from rest_framework import status # type: ignore
from rest_framework.views import APIView


# Create your views here.


@api_view(['GET','POST'])
def studentsview(request):
    if request.method == 'GET':
        all_students = Student.objects.all()
        serializer = StudentSerializer(all_students, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    elif request.method == 'POST':
        serializer = StudentSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
@api_view(['GET'])
def student_detail_view(request,pk):
    if request.method=='GET':
        try:
            student = Student.objects.get(pk=pk)
        except Student.DoesNotExist:
            return Response(status=status.HTTP_404_NOT_FOUND)
        serializer = StudentSerializer(student)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
class EmployeeView(APIView):
    def get(self,request):
        employees = Employee.objects.all()
        serializer = EmployeeSerializer(employees,many=True)
        return Response(serializer.data,status=status.HTTP_200_OK)
    def post(self,request):
        serializer = EmployeeSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        else:
            return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
        
def put(self,request):
    serializer = EmployeeSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data,status=status.HTTP_200_OK)
def delete(self,request,pk):
    try:
        employee = Employee.objects.get(pk=pk)
    except Employee.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)
    employee.delete()
    serializer = EmployeeSerializer(Employee.objects.all())
    return Response(serializer.data,status=status.HTTP_200_OK)
    






