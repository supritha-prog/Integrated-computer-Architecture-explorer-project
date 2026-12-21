class Registers:
    def __init__(self):
        self.registers = {
            "R1": 0,
            "R2": 0,
            "R3": 0,
            "ACC": 0
        }

    def write(self, name, value):
        if name in self.registers:
            self.registers[name] = value

    def read(self, name):
        return self.registers.get(name, "Register not found")

    def display(self):
        print("CPU REGISTER STATUS")
        for name, value in self.registers.items():
            print(name, "=", value)