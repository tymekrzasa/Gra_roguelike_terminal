from item import HealthPotion, Inventory
from entity import Player, Enemy
from game_map import GameMap
import os

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def main(): 
    player = Player(x=5, y=5)
    goblin = Enemy(x=2,y=2,char="G")
    warrior = Enemy(x=4,y=4,char="W")
    game_map = GameMap(width=8, height=8)
    enemies = [goblin, warrior]
    items = [HealthPotion(x=3, y=2), HealthPotion(x=2, y=3)]
    backpack = Inventory()

    while True:
        clear_screen()
        print(f"Gracz HP: {player.hp}/100 | Goblin HP: {goblin.hp}/100 | Warrior HP: {warrior.hp}/100")
        print("Witaj w grze typu Roguelike")
        print("sterowanie -> w/a/s/d góra/lewo/dół/prawo \nq -> wychodzenie z gry \ni -> ekwipunek")
        

        alive_enemies = [e for e in enemies if e.is_alive()]
        render_entities = [player] + alive_enemies + items
        game_map.render(render_entities)

        if not player.is_alive():
            clear_screen()
            print("Game over")
            break

        move = input("\nTwój ruch: ").strip().lower()

        dx, dy = 0, 0
        if move == 'w': dy = -1
        elif move == 's': dy = 1
        elif move == 'a': dx = -1
        elif move == 'd': dx = 1
        elif move == 'q': break
        elif move == 'i': 
            clear_screen()
            backpack.open_inventory()
            choice = input("wybierz przedmiot: ").strip().lower()
            if choice.isdigit():
                backpack.use_item(int(choice) - 1, player)
            continue
        else:
            continue
            
        target_x = player.x + dx
        target_y = player.y + dy

        if (game_map.is_inside(target_x, target_y)):
            attacked = False
            for enemy in alive_enemies:
                if target_x == enemy.x and target_y == enemy.y:
                    player.attack(enemy)
                    attacked = True
                    break

            if not attacked:
                player.move(dx, dy)

            for item in items:
                if target_x == item.x and target_y == item.y:
                    backpack.add(item)
                    items.remove(item)

        if move != 'i':
            for enemy in alive_enemies:
                    enemy.random_movement(game_map, player)

if __name__ == "__main__":
    main()