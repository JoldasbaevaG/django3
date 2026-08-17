from django.http import HttpResponse

def d(request):
    return HttpResponse('first')

def j(request):
    return HttpResponse('two')

def a(request):
    return HttpResponse('three')

def n(request):
    return HttpResponse('four')


def g(request):
    return HttpResponse('five')
