
class Item:
    def __init__(self, name:str,x:int, y:int, char:str):
        self.name = name
        self.x = x
        self.y = y
        self.char = char

    def use(self, target) -> str:
        pass

class HealthPotion(Item):
    def __init__(self, x:int, y:int, heal_amount: int = 50):
        super().__init__(name="Mikstura Leczenia", x=x, y=y, char="P")
        self.heal_amount = heal_amount

    def use(self, target) -> str:
        target.heal(self.heal_amount)
        return f"Wypito {self.name}! Odzyskano {self.heal_amount} HP."

class Inventory:
    def __init__(self):
        self._items: list[Item] = []

    def add(self, item: Item):
        self._items.append(item)

    def open_inventory(self):
        print("posiadasz:")
        for i in self._items:
            print(f"{i}\n")