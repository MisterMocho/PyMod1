class Plant:
    def __init__(self, name: str, height: int, ages: int):
        self.name = name.capitalize()
        self.height = height
        self.ages = ages

    def get_base_info(self) -> str:
        return (f"{self.name} ({type(self).__name__}): "
                f"{self.height}cm, {self.ages} days")


class Flower(Plant):
    def __init__(self, name: str, height: int, ages: int, color: str):
        super().__init__(name, height, ages)
        self.color = color

    def bloom(self) -> None:
        print(f"{self.name} is blooming beautifully!\n")

    def get_info(self) -> None:
        print(f"{self.get_base_info()}, {self.color} color")
        self.bloom()


class Tree(Plant):
    def __init__(self, name: str, height: int, ages: int, trunk_diameter: int):
        super().__init__(name, height, ages)
        self.trunk_diameter = trunk_diameter

    def produce_shade(self) -> None:
        shade_area = (self.height / 100) * (self.trunk_diameter / 100)
        print(
            f"{self.name} provides {shade_area:.2f} square meters of shade\n"
            )

    def get_info(self) -> None:
        print(f"{self.get_base_info()}, {self.trunk_diameter}cm diameter")
        self.produce_shade()


class Vegetable(Plant):
    def __init__(self, name: str, height: int, ages: int,
                 harvest_season: str, nutritional_value: str):
        super().__init__(name, height, ages)
        self.harvest_season = harvest_season
        self.nutritional_value = nutritional_value

    def nut_value(self) -> None:
        print(f"{self.name} is rich in {self.nutritional_value}\n")

    def get_info(self) -> None:
        print(f"{self.get_base_info()}, {self.harvest_season} harvest")
        self.nut_value()


def ft_plant_types() -> None:
    garden = [
        Flower("Rose", 25, 30, "red"),
        Flower("sunflower", 80, 45, "yellow"),
        Tree("Oak", 500, 1825, 50),
        Tree("maple", 750, 2000, 75),
        Vegetable("tomato", 80, 90, "summer", "vitamin C"),
        Vegetable("Carrot", 30, 60, "spring", "vitamin A")
    ]
    print("=== Garden Plant Types ===")
    for plant in garden:
        plant.get_info()


if __name__ == "__main__":
    ft_plant_types()
