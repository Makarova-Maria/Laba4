# iterator.py
class NumberList:
    def __init__(self, numbers):
        self.numbers = numbers
    
    def __iter__(self):
        return NumberIterator(self.numbers)

class NumberIterator:
    def __init__(self, numbers):
        self.numbers = numbers
        self.index = 0
    
    def __next__(self):
        if self.index < len(self.numbers):
            num = self.numbers[self.index]
            self.index += 1
            return num
        raise StopIteration

if __name__ == "__main__":
    numbers = NumberList([1, 2, 3, 4, 5])
    
    for num in numbers:
        print(f"Number: {num}")
        