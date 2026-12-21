# CPU Instruction Cycle Simulation

class CPU:
    def fetch(self, instruction):
        print("1. FETCH: Collecting instruction")
        return instruction

    def decode(self, instruction):
        print("2. DECODE: Understanding instruction")
        return instruction.split()

    def execute(self, instruction):
        operation, a, b = instruction

        a = int(a)
        b = int(b)

        print("3. EXECUTE: Performing operation")

        if operation == "ADD":
            result = a + b
        elif operation == "SUB":
            result = a - b
        elif operation == "MUL":
            result = a * b
        else:
            print("Invalid instruction")
            return

        print("Final Result:", result)


# Create CPU
cpu = CPU()

print("===== CPU EXECUTION CYCLE =====")

instruction = "ADD 10 20"

fetched = cpu.fetch(instruction)
decoded = cpu.decode(fetched)
cpu.execute(decoded)