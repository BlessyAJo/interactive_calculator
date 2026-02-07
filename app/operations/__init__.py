
class Operations:

    # add function
    @staticmethod
    def addition(a: float, b: float)-> float:
     return a + b

    # subtract function
    @staticmethod
    def subtraction(a: float, b: float)-> float:
        return a - b
    
    # multiply function
    @staticmethod
    def multiplication(a: float, b: float)-> float:
        return a * b
    
    # divide function
    @staticmethod
    def division(a: float, b: float)-> float:
        if b == 0:
            raise ValueError("Cannot divide by zero.")
        return a / b