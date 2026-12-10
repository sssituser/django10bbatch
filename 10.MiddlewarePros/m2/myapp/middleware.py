from django.http import HttpResponse
class AppMaintainenceMiddlware(object):
    def __init__(self,get_response):
        self.get_response = get_response

    def __call__(self,request):
        return HttpResponse("<h1>Currently Applicatoin is Under maintainence..try after two days</h>")

    