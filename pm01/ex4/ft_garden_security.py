class SecurePlant:
    """A plant that protects itself with encapsulation"""
    def __init__(self, name: str) -> None:
        self.name = name
        self.__height = 0
        self.__age = 0
        print(f"Plant created: {self.name}")

    def get_height(self) -> int:
        """Returns plant height"""
        return (self.__height)

    def get_age(self) -> int:
        """Returns plant age"""
        return (self.__age)

    def set_height(self, height: int) -> None:
        """Sets plant height safely"""
        if (height < 0):
            print(
                "\nInvalid operation attempted: "
                f"height {height}cm [REJECTED]\n"
                "Security: Negative height rejected\n"
                )
        else:
            self.__height = height
            print(f"Height updated: {self.__height}cm [OK]")

    def set_age(self, age: int) -> None:
        """Sets plant age safely"""
        if (age < 0):
            print(
                f"\nInvalid operation attempted: age {age} days [REJECTED]\n"
                "Security: Negative age rejected\n"
            )
        else:
            self.__age = age
            print(f"Age updated: {self.__age} days [OK]")


def ft_garden_security() -> None:
    print("=== Garden Security System ===")
    plant = SecurePlant("Rose")
    plant.set_height(25)
    plant.set_age(30)
    plant.set_height(-5)
    print(
        f"Current plant: {plant.name}"
        f"({plant.get_height()}cm, {plant.get_age()} days)"
        )


if __name__ == "__main__":
    ft_garden_security()
