class SystemBus:
    def __init__(self):
        self.data = None

    def send(self, value):
        self.data = value
        print("System Bus: Data sent =", value)

    def receive(self):
        print("System Bus: Data received =", self.data)
        return self.data

    def clear(self):
        self.data = None
        print("System Bus: Cleared")