from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def biriyani(request):
    return HttpResponse('Hydrabadi dum biriyani WOW...')

def tangdiKabab(request):
    return HttpResponse('mouth watering ...')

def icecream(request):
    return HttpResponse('ye swiggy food hai , bhang khaya hai kya')