# chain.py
class Worker:
    def __init__(self, name):
        self.name = name
        self.next = None
    
    def set_next(self, worker):
        self.next = worker
    
    def work(self, task):
        if task == self.name.lower():
            return f"{self.name} is doing {task}"
        elif self.next:
            return self.next.work(task)
        return "Nobody can do this task"

class Designer(Worker):
    pass

class Developer(Worker):
    pass

class Tester(Worker):
    pass

if __name__ == "__main__":
    designer = Designer("Designer")
    developer = Developer("Developer")
    tester = Tester("Tester")
    
    designer.set_next(developer)
    developer.set_next(tester)
    
    print(designer.work("design"))
    print(designer.work("develop"))
    print(designer.work("test"))
    print(designer.work("manage"))
    