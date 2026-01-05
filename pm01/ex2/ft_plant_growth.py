class Plant:
    def __init__(self, name: str, height: int, ages: int):
        self.name = name
        self.height = height
        self.ages = ages

    def get_info(self):
        return (f"{self.name}: {self.height}cm, {self.ages} days old")

    def grow(self):
        self.height += 1

    def age(self):
        self.ages += 1


def ft_plant_growth() -> None:
    day = 1
    target = 7
    garden = [
        Plant("Rose", 25, 30),
        Plant("Dick", 10, 35)
    ]

    print(f"=== Day {day} ===")
    for plant in garden:
        print(plant.get_info())

    while (day < target):
        for plant in garden:
            plant.grow()
            plant.age()
        day += 1

    print(f"=== Day {day} ===")
    for plant in garden:
        print(plant.get_info())
    print(f"Growth this week: +{day - 1}cm")


if __name__ == "__main__":
    ft_plant_growth()
