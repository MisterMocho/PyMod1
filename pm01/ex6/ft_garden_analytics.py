class Plant:
    def __init__(self, name: str, height: int):
        self.name = name
        self.height = height
        self._initial_height = height

    def grow(self) -> None:
        self.height += 1

    def get_growth(self) -> int:
        return (self.height - self._initial_height)

    def get_info(self) -> str:
        return (f"- {self.name}: {self.height}cm")


class FloweringPlant(Plant):
    def __init__(self, name: str, height: int, color: str):
        super().__init__(name, height)
        self.color = color

    def get_info(self) -> str:
        base = super().get_info()
        return (f"{base}, {self.color} flowers (blooming)")


class PrizeFlower(FloweringPlant):
    def __init__(self, name: str, height: int, color: str,
                 points: int):
        super().__init__(name, height, color)
        self.points = points

    def get_info(self) -> str:
        base = super().get_info()
        return (f"{base}, Prize points: {self.points}")


class GardenManager:
    G_managed = 0

    def __init__(self):
        self.gardens: dict[str, list[Plant]] = {}

    def add_owner(self, owner: str) -> None:
        if owner not in self.gardens:
            self.gardens[owner] = []
            GardenManager.G_managed += 1

    def add_plant(self, owner: str, plant: Plant) -> str:
        if owner in self.gardens:
            self.gardens[owner].append(plant)
            return (f"Added {plant.name} to {owner}'s garden")
        return (f"Error: {owner} had no garden!")

    def grow_garden(self, owner: str) -> None:
        if owner in self.gardens:
            print(f"\n{owner} is helping all plants grow...")
            for plant in self.gardens[owner]:
                plant.grow()
                print(f"{plant.name} grew 1cm")
            print()

    def get_report(self, owner: str) -> None:
        if owner in self.gardens:
            print(f"=== {owner}'s Garden Report ===")
            stats = self.GardenStats()
            stats.analyze_garden(self.gardens[owner])
            print()

    class GardenStats:
        def analyze_garden(self, plants: list[Plant]) -> None:
            regularP = 0
            floweringP = 0
            prizeP = 0
            total_growth = 0

            print("Plants in garden:")
            for p in plants:
                print(f"{p.get_info()}")
                total_growth += p.get_growth()
                if isinstance(p, PrizeFlower):
                    prizeP += 1
                elif isinstance(p, FloweringPlant):
                    floweringP += 1
                else:
                    regularP += 1
            print(
                f"\nPlants added: {len(plants)}, "
                f"Total growth: {total_growth}cm\n"
                f"Plant types: {regularP} regular, "
                f"{floweringP} flowering, {prizeP} prize flowers"
                )

    @staticmethod
    def validate_height(height: int) -> bool:
        return height > 0

    @classmethod
    def create_garden_network(cls, manager_instance: "GardenManager") -> None:
        print("Garden scores - ", end="")
        scores: list[str] = []

        for owner, plants in manager_instance.gardens.items():
            score = sum(plant.height for plant in plants)
            for plant in plants:
                score += 10
                if isinstance(plant, PrizeFlower):
                    score += plant.points
            scores.append(f"{owner}: {score}")
        print(", ".join(scores))
        print(f"Total gardens managed: {cls.G_managed}")


def ft_garden_analytics() -> None:
    man = GardenManager()
    print("=== Garden Management System Demo ===\n")
    man.add_owner("Alice")
    man.add_owner("Bob")
    print(man.add_plant("Alice", Plant("Oak Tree", 100)))
    print(man.add_plant("Alice", FloweringPlant("Rose", 25, "red")))
    print(man.add_plant("Alice", PrizeFlower("Sunflower", 50, "yellow", 10)))
    man.add_plant("Bob", Plant("Cactus Mortus", 82))
    man.grow_garden("Alice")
    man.get_report("Alice")
    is_valid = GardenManager.validate_height(10)
    print(f"Height validation test: {is_valid}")
    GardenManager.create_garden_network(man)


if __name__ == "__main__":
    ft_garden_analytics()
