class Plant:
    def __init__(self, name: str, height: int, ages: int):
        self.name = name
        self.height = height
        self.ages = ages


def ft_plant_factory() -> None:
    plant_orders = [
        ("Rose", 25, 30),
        ("Oak", 200, 365),
        ("Cactus", 5, 90),
        ("Sunflower", 80, 45),
        ("Fern", 15, 120)
    ]
    inventory: list[Plant] = []
    pCreated = 0

    print("=== Plant Factory Output===")
    for order in plant_orders:
        name, height, age = order
        new_plant = Plant(name, height, age)
        print(
            f"Created: {new_plant.name} "
            f"({new_plant.height}cm, {new_plant.ages} days)"
            )
        inventory.append(new_plant)
        pCreated += 1
    print(f"\nTotal plants created: {pCreated}")


if __name__ == "__main__":
    ft_plant_factory()
