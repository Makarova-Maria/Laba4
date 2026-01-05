# proxy.py
class RealService:
    def operation(self):
        return "Real service operation"

class ServiceProxy:
    def __init__(self):
        self.service = None
    
    def operation(self):
        if not self.service:
            print("Creating real service...")
            self.service = RealService()
        return self.service.operation()

if __name__ == "__main__":
    proxy = ServiceProxy()
    
    print(proxy.operation())
    print(proxy.operation())
    