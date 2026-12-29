class MobilePhone:
    """Track a phone and its battery level from 0 to 100 percent."""

    def __init__(self, brand, model, battery):
        self._validate_percentage(battery)
        self.__brand = brand
        self.__model = model
        self.__battery = battery

    def get_brand(self):
        return self.__brand

    def get_model(self):
        return self.__model

    def get_battery(self):
        return self.__battery

    @staticmethod
    def _validate_percentage(amount):
        if isinstance(amount, bool) or not isinstance(amount, (int, float)):
            raise TypeError("Battery percentage must be an integer or a float.")
        if not 0 <= amount <= 100:
            raise ValueError("Battery percentage must be between 0 and 100.")

    def charge(self, amount):
        """Add charge or raise an error if it would go over 100%."""
        self._validate_percentage(amount)
        if self.__battery + amount > 100:
            raise ValueError("Battery cannot charge beyond 100%.")
        self.__battery += amount

    def use_battery(self, amount):
        """Use charge only if the battery has enough left."""
        self._validate_percentage(amount)
        if amount > self.__battery:
            raise ValueError("There is not enough battery charge.")
        self.__battery -= amount

    def __str__(self):
        return (
            f"Brand: {self.__brand}\n"
            f"Model: {self.__model}\n"
            f"Battery: {self.__battery}%"
        )


if __name__ == "__main__":
    phone = MobilePhone("Samsung", "Galaxy S24", 80)
    print(phone)

    phone.charge(10)
    print("\nCharging: 10%")
    print(f"New Battery: {phone.get_battery()}%")

    phone.use_battery(20)
    print(f"Battery after use: {phone.get_battery()}%")
