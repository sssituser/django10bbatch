from django.http import HttpResponse
class ErrorMessageMiddleware(object):
    def __init__(self,get_response):
        self.get_response = get_response

    def __call__(self,request):
        response = self.get_response(request)
        return response

    def process_exception(self,request,exception):
        return HttpResponse('<h2 style="text-align:center;color:red">Currently we are facing Technical Issue Try after some time....</h2>')