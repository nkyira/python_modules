class Plant:
    def __init__(self, plant_type: str, height: int, age: int):
        self.plant_type = plant_type
        self.height = height
        self.age = age

    def show(self) -> None:
        print(f"{self.plant_type}: {self.height}cm, {self.age} days old")


if __name__ == "__main__":
    plant1 = Plant("Sunflower", 35, 27)
    plant2 = Plant("Tomato", 79, 47)
    plant3 = Plant("Tulipe", 20, 10)
    print("=== Garden Plant Registry ===")
    plant1.show()
    plant2.show()
    plant3.show()
