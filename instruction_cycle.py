class InstructionCycle:

    def __init__(self):
        self.instruction = ""
        self.result = None

    def fetch(self, instruction):
        self.instruction = instruction
        print("1. FETCH: Instruction received")

    def decode(self):
        print("2. DECODE: Understanding instruction")
        return self.instruction.split()

    def execute(self, parts):
        print("3. EXECUTE: Performing operation")

        operation = parts[0]
        a = float(parts[1])
        b = float(parts[2])

        if operation == "ADD":
            self.result = a + b
        elif operation == "SUBTRACT":
            self.result = a - b
        elif operation == "MULTIPLY":
            self.result = a * b
        elif operation == "DIVIDE":
            if b == 0:
                self.result = "Cannot divide by zero"
            else:
                self.result = a / b

        print("4. RESULT:", self.result)
        return self.result

    def run(self, instruction):
        self.fetch(instruction)
        parts = self.decode()
        return self.execute(parts)


if __name__ == "__main__":
    cpu = InstructionCycle()
    cpu.run("ADD 20 10")