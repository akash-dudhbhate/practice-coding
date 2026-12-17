class APIRouter:
    def __init__(self):
        self.routes =[]

    def get(self,path):
        def decorator(func):
            self.route.append('GET',path,func)
            return func
        return decorator

    def post(self,path):
        def decorator(func):
            self.routes.append("POST",path,func)
            return func
        return decorator

    def put(self,path):
        def decorator(func):
            self.routes.append("PUT",path,func)
            return func
        return decorator

    def delete(self,path):
        def decorator(func):
            self.routes.append("DELETE",path,func)
            return func
        return decorator
        