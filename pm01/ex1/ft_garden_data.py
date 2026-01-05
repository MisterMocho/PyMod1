class Plant:
    def __init__(self, name: str, height: int, ages: int):
        self.name = name
        self.height = height
        self.ages = ages


def ft_garden_data() -> None:
    plant1 = Plant("Rose", 25, 30)
    plant2 = Plant("Sunflower", 80, 45)
    plant3 = Plant("Cactus", 15, 120)
    print(
        "=== Garden Plant Registry ===\n"
        f"{plant1.name}: {plant1.height}cm, {plant1.ages} days old\n"
        f"{plant2.name}: {plant2.height}cm, {plant2.ages} days old\n"
        f"{plant3.name}: {plant3.height}cm, {plant3.ages} days old"
    )


if __name__ == "__main__":
    ft_garden_data()
