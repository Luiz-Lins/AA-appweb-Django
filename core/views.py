from django.http import HttpResponse

def minha_home(request):
    return HttpResponse("<h1>Hello world</h1>")