class Entity:

    def __init__(self, max_health, attack, defense, max_energy):
        self.max_health = max_health
        self.health = max_health
        self.attack = attack
        self.defense = defense
        self.max_energy = max_energy
        self.energy = max_energy
        self.move = 0
        self.name = 'ENTITY'


class Player(Entity):
    def __init__(self, max_health=100, attack=25, defense=25, max_energy=50):
        super().__init__(max_health, attack, defense, max_energy)
        self.name = 'PLAYER'
        self.item_count = 5

    def update(self, new_stats: Player):
        self.health = new_stats.health
        self.energy = new_stats.energy
        self.item_count = new_stats.item_count
        self.move = new_stats.move


class Enemy(Entity):

    def __init__(self, max_health=50, attack=15, defense=15, max_energy=30, difficulty=0):
        super().__init__(max_health, attack, defense, max_energy)
        self.difficulty = difficulty
        self.name = 'ENEMY'
