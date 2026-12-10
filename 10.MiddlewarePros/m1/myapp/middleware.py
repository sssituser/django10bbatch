class ExecutionFlowMiddlware(object):
    def __init__(self,get_response):
        print("Init Method Execucted")
        self.get_response = get_response

    def __call__(self,request):
        print('preprocessing of the request')
        response = self.get_response(request)
        print('Post Process of the request(response)')
        return response

