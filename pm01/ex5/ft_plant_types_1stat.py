class Plant:
    def __init__(self, name: str, height: int, ages: int):
        self.name = name.capitalize()
        self.height = height
        self.ages = ages


class Flower(Plant):
    def __init__(self, name: str, height: int, ages: int, color: str):
        super().__init__(name, height, ages)
        self.color = color

    def bloom(self) -> None:
        print(f"{self.name} is blooming beautifully!\n")


class Tree(Plant):
    def __init__(self, name: str, height: int, ages: int, trunk_diameter: int):
        super().__init__(name, height, ages)
        self.trunk_diameter = trunk_diameter

    def produce_shade(self) -> None:
        shade_area = (self.height / 100) * (self.trunk_diameter / 100)
        print(
            f"{self.name} provides {shade_area:.2f} square meters of shade\n"
            )


class Vegetable(Plant):
    def __init__(self, name: str, height: int, ages: int,
                 harvest_season: str, nutritional_value: str):
        super().__init__(name, height, ages)
        self.harvest_season = harvest_season
        self.nutritional_value = nutritional_value

    def nut_value(self) -> None:
        print(f"{self.name} is rich in {self.nutritional_value}\n")


def ft_plant_types() -> None:
    print("=== Garden Plant Types ===")
    flower1 = Flower("Rose", 25, 30, "red")
    flower2 = Flower("sunflower", 80, 45, "yellow")
    tree1 = Tree("Oak", 500, 1825, 50)
    tree2 = Tree("maple", 750, 2000, 75)
    veg1 = Vegetable("tomato", 80, 90, "summer", "vitamin C")
    veg2 = Vegetable("Carrot", 30, 60, "spring", "vitamin A")
    print(
        f"{flower1.name} ({type(flower1).__name__}): {flower1.height}cm, "
        f"{flower1.ages} days, {flower1.color}"
        )
    flower1.bloom()
    print(
        f"{flower2.name} ({type(flower2).__name__}): {flower2.height}cm, "
        f"{flower2.ages} days, {flower2.color}"
        )
    flower2.bloom()
    print(
        f"{tree1.name} ({type(tree1).__name__}): {tree1.height}cm, "
        f"{tree1.ages} days, {tree1.trunk_diameter}cm diameter"
    )
    tree1.produce_shade()
    print(
        f"{tree2.name} ({type(tree2).__name__}): {tree2.height}cm, "
        f"{tree2.ages} days, {tree2.trunk_diameter}cm diameter"
    )
    tree2.produce_shade()
    print(
        f"{veg1.name} ({type(veg1).__name__}): {veg1.height}cm, "
        f"{veg1.ages} days, {veg1.harvest_season} harvest"
    )
    veg1.nut_value()
    print(
        f"{veg2.name} ({type(veg2).__name__}): {veg2.height}cm, "
        f"{veg2.ages} days, {veg2.harvest_season} harvest"
    )
    veg2.nut_value()


if __name__ == "__main__":
    ft_plant_types()
