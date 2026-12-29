class Device:
    def __init__(self, brand, price):
        self.brand = brand
        self.price = price

    def device_info(self):
        print(f"Brand: {self.brand}")
        print(f"Price: {self.price}")


class Computer(Device):
    def __init__(self, brand, price, processor, ram):
        super().__init__(brand, price)
        self.processor = processor
        self.ram = ram

    def device_info(self):
        super().device_info()
        print(f"Processor: {self.processor}")
        print(f"RAM: {self.ram} GB")


class Laptop(Computer):
    def __init__(self, brand, price, processor, ram, battery, weight):
        super().__init__(brand, price, processor, ram)
        self.battery = battery
        self.weight = weight

    def device_info(self):
        super().device_info()
        print(f"Battery: {self.battery} Hours")
        print(f"Weight: {self.weight} KG")


if __name__ == "__main__":
    laptop = Laptop("Dell", 1200, "Intel Core i7", 16, 8, 2)
    laptop.device_info()
