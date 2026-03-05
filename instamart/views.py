from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def maggie(request):
    return HttpResponse('Ohh No PG food Only Maggie')

def icecream(request):
    return HttpResponse('aamrash of amul icecream')
