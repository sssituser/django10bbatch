from django.http import HttpResponse

class AppMaintainenceMiddleware(object):
    def __init__(self,get_response):
        self.get_response = get_response

    def __call__(self,request):
        return HttpResponse("<h2>Currently application is undermaitainence...Try after two days.</h2>")

class ErrorMessageMiddleware(object):
    def __init__(self,get_response):
        self.get_response = get_response

    def __call__(self,request):
        reponse=self.get_response(request)
        return reponse
    def process_exception(self,request,excepton):
        return HttpResponse('<h2>Currently we are facing some technical issues....plz try after some time')
