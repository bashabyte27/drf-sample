from django.shortcuts import render
from django.http import HttpResponse, JsonResponse

# Create your views here.

def studentview(request):
    all_students = [{
        'id' : 1,
        'name': 'Nasir',
        'age': 25,
        'group' : 'MCA'
    }]
    return JsonResponse(all_students, safe=False)