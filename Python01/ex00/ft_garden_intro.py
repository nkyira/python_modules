class Plant:
    def __init__(self, plant_type: str, height: int, age: int):
        self.plant_type = plant_type
        self.height = height
        self.age = age

    def print_plant_info(self) -> None:
        print(f"Plant: {self.plant_type}")
        print(f"Height: {self.height}cm")
        print(f"Age: {self.age} days")


if __name__ == "__main__":
    plant = Plant("Sunflower", 35, 27)
    print("=== Welcome to My Garden ===")
    plant.print_plant_info()
    print("\n=== End of Program ===")
