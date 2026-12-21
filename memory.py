class RAM:
    def __init__(self):
        self.data = {}

    def store(self, address, value):
        self.data[address] = value
        print("Data stored in RAM")

    def read(self, address):
        return self.data.get(address, "Address not found")


class Cache:
    def __init__(self):
        self.data = {}

    def store(self, address, value):
        self.data[address] = value

    def read(self, address):
        if address in self.data:
            print("Cache Hit")
            return self.data[address]

        print("Cache Miss")
        return None