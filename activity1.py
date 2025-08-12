# Activity 1: Class with Attributes, Methods, Constructors, and Inheritance

class Smartphone:
    def __init__(self, brand, model, storage, battery_life):
        self.brand = brand
        self.model = model
        self.storage = storage  # in GB
        self.battery_life = battery_life  # in hours
        self.is_on = False

    def power_on(self):
        if not self.is_on:
            self.is_on = True
            print(f"{self.brand} {self.model} is now ON.")
        else:
            print(f"{self.brand} {self.model} is already ON.")

    def power_off(self):
        if self.is_on:
            self.is_on = False
            print(f"{self.brand} {self.model} is now OFF.")
        else:
            print(f"{self.brand} {self.model} is already OFF.")

    def take_photo(self):
        if self.is_on:
            print(f"{self.brand} {self.model} took a photo! 📸")
        else:
            print("Please turn on the phone to take a photo.")

# Inheritance example
class GamingSmartphone(Smartphone):
    def __init__(self, brand, model, storage, battery_life, cooling_system):
        super().__init__(brand, model, storage, battery_life)
        self.cooling_system = cooling_system

    def play_game(self, game_name):
        if self.is_on:
            print(f"Playing {game_name} with {self.cooling_system} cooling system 🎮")
        else:
            print("Please turn on the phone to play games.")

# Create objects
phone1 = Smartphone("Samsung", "Galaxy S23", 256, 20)
phone2 = GamingSmartphone("Asus", "ROG Phone 7", 512, 18, "Liquid Cooling")

# Test methods
phone1.power_on()
phone1.take_photo()
phone1.power_off()

print("\n--- Gaming Smartphone Actions ---")
phone2.power_on()
phone2.play_game("PUBG Mobile")
