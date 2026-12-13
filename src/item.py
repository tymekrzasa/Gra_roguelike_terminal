class Item:
    def __init__(self, name:str,x:int, y:int, char:str):
        self.name = name
        self.x = x
        self.y = y
        self.char = char

    def use(self, target) -> str:
        pass

class HealthPotion(Item):
    def __init__(self, x:int, y:int, heal_amount: int = 10):
        super().__init__(name="Mikstura Leczenia", x=x, y=y, char="p")
        self.heal_amount = heal_amount

    def use(self, target) -> str:
        target.heal(self.heal_amount)
        return f"Wypito {self.name}! Odzyskano {self.heal_amount} HP."

def Sword(Item):
    def __init__(self, x:int, y:int, attack_bonus = "10"):
        super().__init__(name="Miecz", x=x, y=y, char="s")
        self.attack_bonus = attack_bonus

    def use(self, target) -> str:
        
        return f"Założono {self.name}!"

class Inventory:
    def __init__(self, capacity: int = 5):
        self.capacity = capacity
        self._items: list[Item] = []

    def add(self, item: Item):
        if len(self._items) <= self.capacity:
            self._items.append(item)
    
    def open_inventory(self):
        print("Ekwipunek")
        if not self._items:
            print("Plecak jest pusty.")
            return
        print("posiadasz: ")
        for idx, item in enumerate(self._items, start=1):
            print(f"{idx}. {item.name}")

    def use_item(self, index: int, target):
        if 0 <= index < len(self._items):
            item = self._items.pop(index)
            return item.use(target)
        return "Nie ma przedmiotu o takim numerze."