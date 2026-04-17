from django.shortcuts import render

# Create your views here.
from django.http import JsonResponse

def home(request):
    return JsonResponse({
        "message": "Django Python 3.14 deployed on EC2 🚀"
    })
