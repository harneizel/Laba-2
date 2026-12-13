class GameObject:
    def __init__(self, id, name, x, y):
        self.id = id
        self.name = name
        self.x = x
        self.y = y
    def getId(self):
        return self.id
    def getName(self):
        return self.name
    def getX(self):
        return self.x
    def getY(self):
        return self.y

class Unit(GameObject):
    def __init__(self, id, name, x, y, hp):
        super().__init__(id, name, x, y)
        self.hp = hp
    def isAlive(self):
        return self.hp > 0
    def getHp(self):
        return self.hp
    def receiveDamage(self, dmg):
        if dmg > 0:
            self.hp = max(0, self.hp - dmg)

class Attacker:
    def attack(self, unit):
        pass

class Moveable:
    def move(self, x, y):
        pass

class Archer(Unit, Attacker, Moveable):
    def __init__(self, id, name, x, y, hp, dmg):
        super().__init__(id, name, x, y, hp)
        self.dmg = dmg
    def attack(self, unit):
        if self.isAlive():
            unit.receiveDamage(self.dmg)
    def move(self, x, y):
        if self.isAlive():
            self.x = x
            self.y = y

class Building(GameObject):
    def __init__(self, id, name, x, y, built=False):
        super().__init__(id, name, x, y)
        self.built = built
    def isBuilt(self):
        return self.built
    def build(self):
        self.built = True

class Fort(Building, Attacker):
    def __init__(self, id, name, x, y, dmg, built=False):
        super().__init__(id, name, x, y, built)
        self.dmg = dmg
    def attack(self, unit):
        if self.isBuilt():
            unit.receiveDamage(self.dmg)

class MobileHouse(Building, Moveable):
    def move(self, x, y):
        if self.isBuilt():
            self.x = x
            self.y = y


archer = Archer(1, 'лучник', 0, 0, 100, 20)
enemy = Archer(2, 'орк', 5, 5, 80, 15)
fort = Fort(3, 'минастирит', 2, 3, 60)
house = MobileHouse(4, 'повозка', 1, 1, True)
archer.move(3, 4)
archer.attack(enemy)
print(enemy.getName(), enemy.getHp())
fort.build()
fort.attack(enemy)
print('враг жив:', enemy.isAlive())
house.move(6, 7)
print(house.getName(), house.getX(), house.getY())
