class ALU:
    def calculate(self, operation, a, b):
        if operation == "ADD":
            return a + b
        elif operation == "SUBTRACT":
            return a - b
        elif operation == "MULTIPLY":
            return a * b
        elif operation == "DIVIDE":
            if b == 0:
                return "Cannot divide by zero"
            return a / b
        else:
            return "Invalid operation"


class CPU:
    def __init__(self):
        self.alu = ALU()
        self.status = "Ready"

    def execute(self, operation, a, b):
        self.status = "Processing"
        result = self.alu.calculate(operation, a, b)
        self.status = "Completed"
        return result