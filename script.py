import random
import time


class Enemy:
    def __init__(self, name, hp, damage):
        self.name = name
        self.hp = hp
        self.damage = damage

    def take_damage(self, taken_damage):
        self.hp -= taken_damage
        if self.hp < 0:
            self.hp = 0
        print(f"{self.name} отримав {taken_damage} шкоди. Залишилось {self.hp} життя!")

    def attack(self, target):
        print(f"{self.name} атакував {target.name}...")
        target.take_damage(self.damage)

    def drop_item(self):
        chance = random.randint(0, 100)
        item_counter = 0
        if chance < 5:
            item_counter = 3
        elif chance < 25:
            item_counter = 2
        elif chance < 50:
            item_counter = 1

        if item_counter > 0:
            print(f"Ви знайшли {item_counter} предметів!")
            for i in range(item_counter):
                class_item = random.randint(0, 1)
                if class_item == 0:
                    dropped_item = random.choice(list_of_weapon)
                else:
                    dropped_item = random.choice(list_of_armor)
                print(f"Ваша здобич: {dropped_item.name}!\n"
                      f"\tБонусна шкода:{dropped_item.bonus_damage}\n"
                      f"\tБонусна броня:{dropped_item.bonus_armor}\n"
                      f"\tБонусне ХП:{dropped_item.bonus_hp}\n"
                      f"Екіпіювати(1) чи Викинути(Будь яка кнопка)?")
                user_answer = input("Зробіть вибір(1 чи 2):")
                if user_answer == "1":
                    my_hero.equip_weapon(dropped_item) if class_item == 0 else my_hero.equip_armor(dropped_item)
                else:
                    print(f"Ви викинули {dropped_item.name}")
        else:
            print("На жаль, вам нічого не випало!Успіхів в боях!")


class Player:
    def __init__(self, name, player_class, maxhp, damage):
        self.name = name
        self.player_class = player_class
        self.bonus_armor = 0
        self.weapon = None
        self.armor = None
        self.max_hp = maxhp
        self.hp = maxhp
        self.damage = damage
        self.accessories = None

    def take_damage(self, taken_damage):
        self.hp -= taken_damage
        if self.hp < 0:
            self.hp = 0
        print(f"{self.name} отримав {taken_damage} шкоди. Залишилось {self.hp} життя!")

    def attack(self, target):
        print(f"{self.name} атакував {target.name}...")
        target.take_damage(self.damage)

    def player_info(self):
        print(f"-----{self.name}-----\n"
              f"Клас:{self.player_class}\n"
              f"Життя:{self.hp}\n"
              f"Шкода:{self.damage}\n")

    def equip_weapon(self, item):
        if item.item_class != self.player_class:
            print(f"Оуу, я не можу використовувати {item.name}")
            return
        self.weapon = item
        self.damage += item.bonus_damage
        print(f"Ви екіпіювали {item.name}, ваша шкода збільшена на {item.bonus_damage}")

    def equip_armor(self, item):
        if item.item_class != self.player_class:
            print(f"Оуу, я не можу використовувати {item.name}")
            return
        self.armor = item
        self.max_hp += item.bonus_hp
        self.armor += item.bonus_armor
        print(
            f"Ви екіпіювали {item.name}, ваше ХП збільшилось на {item.bonus_hp}, ваша броня збільшилась на {item.bonus_armor}")
    def equip_accessories(self,item):
        self.armor = item.bonus_armor
        self.max_hp += item.bonus_hp
        self.damage += item.bonus_damage
        self.accessories = item
    def healing(self, procent):
        heal = (self.max_hp / 100) * procent
        if self.hp + heal > self.max_hp:
            self.hp = self.max_hp
            print(f"Ви повністю відновились!")

        else:
            self.hp += heal
            print(f"Ви відновили {heal} ХП!Тепер у вас {self.hp} з {self.max_hp}")


class Item:
    def __init__(self, name, item_class, bonus_damage, bonus_hp, bonus_armor):
        self.name = name
        self.item_class = item_class
        self.bonus_damage = bonus_damage
        self.bonus_hp = bonus_hp
        self.bonus_armor = bonus_armor


list_of_enemy = [
    # Рядові вороги (Слабкі)
    Enemy("Слизовик", 20, 3), Enemy("Кажан", 15, 5), Enemy("Щур", 25, 4), Enemy("Скелет-новобранець", 40, 6),
    Enemy("Гоблін", 35, 7), Enemy("Павук", 30, 5), Enemy("Зомбі", 50, 4), Enemy("Дикий пес", 25, 8),
    Enemy("Тінь", 20, 10), Enemy("Кобольд", 40, 6), Enemy("Заражена рослина", 45, 5), Enemy("Гнилий труп", 55, 3),
    Enemy("Малий біс", 30, 9), Enemy("Крадій", 40, 8), Enemy("Кам'яний жук", 60, 4), Enemy("Лісовий дух", 35, 7),
    Enemy("Вогонь-блукач", 25, 12), Enemy("Зміїний воїн", 45, 9), Enemy("Гарпія-молодик", 35, 10),
    Enemy("Орк-слуга", 55, 8),
    Enemy("Культист", 40, 11), Enemy("Живий обладунок (іржавий)", 70, 5), Enemy("Мімік (малий)", 50, 10),
    Enemy("Крижаний уламок", 30, 11),
    Enemy("Гієна", 30, 9), Enemy("Бандит", 45, 10), Enemy("Скелет-лучник", 35, 12), Enemy("Темний пацюк", 20, 15),
    Enemy("Морський гад", 50, 8), Enemy("Загублена душа", 15, 18), Enemy("Варан", 65, 7), Enemy("Гниле дерево", 80, 4),
    Enemy("Гриб-паразит", 40, 6), Enemy("Мандрівний вогник", 20, 14), Enemy("Старий вовк", 50, 11),
    Enemy("Здичавілий кріп", 45, 9),
    Enemy("Падлоїд", 55, 7), Enemy("Болотна жаба", 40, 8), Enemy("Тюремник", 60, 10), Enemy("Найманець", 50, 12),

    # Елітні вороги (Середні)
    Enemy("Орк-центуріон", 120, 15), Enemy("Скелет-лицар", 150, 12), Enemy("Великий павук-мисливець", 110, 18),
    Enemy("Вогняний елементаль", 130, 20), Enemy("Вервольф", 160, 22), Enemy("Некромант-відступник", 100, 25),

    # БОСИ (Сильні)
    Enemy("Стародавній Гігнат", 400, 25),
    Enemy("Король Скелетів", 350, 35),
    Enemy("Верховний Маг Тіней", 250, 50),
    Enemy("Дракон Пустоти", 600, 40)
]
list_of_weapon = [
    # Для Воїна (Середня шкода)
    Item("Іржавий меч", "Воїн", 5, 0, 0),
    Item("Сталевий паладин", "Воїн", 12, 0, 0),
    Item("Бойова сокира", "Воїн", 18, 0, 0),
    Item("Дворучний молот", "Воїн", 25, 0, 0),
    Item("Меч правосуддя", "Воїн", 35, 0, 0),
    Item("Клеймор люті", "Воїн", 45, 0, 0),
    Item("Руйнівник світів", "Воїн", 60, 0, 0),

    # Для Захисника (Низька шкода)
    Item("Короткий спис", "Захисник", 3, 0, 0),
    Item("Залізний цеп", "Захисник", 6, 0, 0),
    Item("Булава варти", "Захисник", 10, 0, 0),
    Item("Шипований кулак", "Захисник", 14, 0, 0),
    Item("Молот стримування", "Захисник", 20, 0, 0),
    Item("Освячена палиця", "Захисник", 28, 0, 0),

    # Для Мага (Висока шкода)
    Item("Дерев'яний посох", "Маг", 10, 0, 0),
    Item("Кристальна сфера", "Маг", 20, 0, 0),
    Item("Жезл вогню", "Маг", 35, 0, 0),
    Item("Фоліант стихій", "Маг", 50, 0, 0),
    Item("Посох хаосу", "Маг", 70, 0, 0),
    Item("Заклинач зірок", "Маг", 90, 0, 0),
    Item("Око безодні", "Маг", 120, 0, 0)
]
list_of_armor = [
    # Для Воїна (Збалансовано)
    Item("Шкіряна куртка", "Воїн", 0, 20, 5),
    Item("Обладунок найманця", "Воїн", 0, 30, 10),
    Item("Кольчуга мандрівника", "Воїн", 0, 40, 15),
    Item("Панцир ветерана", "Воїн", 0, 50, 20),
    Item("Кираса лицаря", "Воїн", 0, 65, 25),
    Item("Обладунок чемпіона", "Воїн", 0, 80, 30),
    Item("Луска дракона", "Воїн", 0, 100, 40),

    # Для Захисника (Максимум HP та Броні)
    Item("Щит піхотинця", "Захисник", 0, 50, 20),
    Item("Важка плита", "Захисник", 0, 70, 35),
    Item("Сталева стіна", "Захисник", 0, 100, 50),
    Item("Обладунок вартівника", "Захисник", 0, 120, 60),
    Item("Бастіон королів", "Захисник", 0, 150, 80),
    Item("Титановий панцир", "Захисник", 0, 180, 100),
    Item("Егіда вічності", "Захисник", 0, 250, 150),

    # Для Мага (Мінімум захисту, акцент на HP)
    Item("Мантія учня", "Маг", 0, 10, 2),
    Item("Ряса адепта", "Маг", 0, 20, 5),
    Item("Шовк чарівника", "Маг", 0, 30, 8),
    Item("Одяг вищого мага", "Маг", 0, 45, 12),
    Item("Покров астралу", "Маг", 0, 60, 15),
    Item("Ряса архімага", "Маг", 0, 80, 20)
]
list_of_accessories = [
    Item("Мідне кільце", "Звичайний", 5, 2, 1),
    Item("Старий амулет", "Звичайний", 10, 0, 2),
    Item("Шкіряний ремінець", "Звичайний", 0, 1, 5),
    Item("Точильний камінь", "Звичайний", 0, 5, 0),
    Item("Щаслива монета", "Звичайний", 5, 5, 5),
    Item("Срібна брошка", "Рідкісний", 20, 0, 10),
    Item("Кільце вогню", "Рідкісний", 0, 15, 0),
    Item("Наручі стійкості", "Рідкісний", 15, 2, 12),
    Item("Медальйон бадьорості", "Рідкісний", 40, 0, 0),
    Item("Підвіска мисливця", "Рідкісний", 10, 12, 5),
    Item("Тіньова мітка", "Рідкісний", -5, 18, 2),
    Item("Обсидіановий знак", "Рідкісний", 25, 0, 15),
    Item("Серце дракона", "Епічний", 100, 5, 10),
    Item("Корона короля-духа", "Епічний", 30, 25, 5),
    Item("Пояс велетня", "Епічний", 50, 10, 20),
    Item("Кристал безодні", "Епічний", 0, 40, -10),
    Item("Руна безсмертя", "Епічний", 150, 0, 0),
    Item("Браслет зоряного світла", "Епічний", 20, 20, 20),
    Item("Око шторму", "Епічний", 10, 35, 10),
    Item("Егіда титанів", "Епічний", 60, 0, 50)
]

def fight_with_enemy():
    enemy = random.choice(list_of_enemy)

    print(f"УВАГА! На вас напав {enemy.name}")

    while True:
        print("\n")
        my_hero.attack(enemy)
        if enemy.hp <= 0:
            print(f"{enemy.name} переможено!")
            enemy.drop_item()
            break

        print("\n")
        enemy.attack(my_hero)
        if my_hero.hp <= 0:
            print(f"{my_hero.name} пав в бою із {enemy.name}!")
            break
        time.sleep(3)

def found_a_treasure():
    my_chance = random.randint(0,100)

    user_choice = input("Воу! Ви знайшли скарб! Хочете переглянути що там? Можливо там буде МІМІК!/n"
                        "Відкрити(1) або Втекти(2)")

    if user_choice == 2:
        print("Ха-Ха, ви втекли від сундука! Боягуз!")
        return

    if my_chance <= 20:
        treasure =  random.choice(list_of_accessories)
        print(f"Вітаю! Тобі випав скарб: {treasure.name}!\n"
              f"\tБонусна шкода:{treasure.bonus_damage}\n"
              f"\tБонусна броня:{treasure.bonus_armor}\n"
              f"\tБонусне ХП:{treasure.bonus_hp}\n"
              f"Екіпіювати(1) чи Викинути(Будь яка кнопка)?")
        user_answer = input()
        if user_answer == "1":
            my_hero.equip_accessories(treasure)
        if user_answer == "1":
            pass
        else:
            pass
    elif my_chance <= 40:
        pass
    elif my_chance <= 60:
        pass
    elif my_chance <= 80:
        pass
    else:
        pass
print("Вітаємо вас в світі Неверленд! \nДавайте створимо для вас ваш аватар!")
player_name = input("Введіть ім'я вашого аватара:")
print(f"Чудовий вибір, {player_name}")

# Створення персонажа
my_hero = None
while my_hero is None:
    player_class = input("Оберіть ваш клас. Введіть цифру, щоб підтвердити вибір:\n"
                         "1) Воїн(100 хп, 10 шкоди)\n"
                         "2) Захисник(200 хп, 5 шкоди)\n"
                         "3) Маг(80 хп, 15 шкоди)\n")

    if player_class == "1":
        my_hero = Player(player_name, "Воїн", 100, 10)
    elif player_class == "2":
        my_hero = Player(player_name, "Захисник", 200, 5)
    elif player_class == "3":
        my_hero = Player(player_name, "Маг", 80, 15)
    else:
        print("Будь ласка, зробіть правильний вибір")

situation_list = ["Ворог", "Відпочинок", "Скарб"]
while my_hero.hp > 0:
    situation = random.choice(situation_list)
    if situation == "Ворог":
        fight_with_enemy()
    elif situation == "Відпочинок":
        my_hero.healing(random.randint(20, 80))
    elif situation == "Скарб":
        found_a_treasure()
    input("Для наступного кроку натисніть Ентер!")