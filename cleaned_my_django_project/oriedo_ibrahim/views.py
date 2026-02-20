from django.http import HttpResponse

def home(request):
    return HttpResponse("Hello Oriedo Ibrahim! Django is working.")
