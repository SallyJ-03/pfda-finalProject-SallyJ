import random
import entity


from timer import Timer


class Battle:

    def __init__(self, player: entity.Player, stage):
        match stage:
            case 0:
                self.enemy = entity.Enemy()
            case 1:
                self.enemy = entity.Enemy(max_health=75, attack=20, defense=20, max_energy=40, difficulty=stage)
            case 2:
                self.enemy = entity.Enemy(max_health=100, attack=25, defense=25, max_energy=50, difficulty=stage)
            case 3:
                self.enemy = entity.Enemy(max_health=130, attack=30, defense=30, max_energy=60, difficulty=stage)
            case 4:
                self.enemy = entity.Enemy(max_health=150, attack=35, defense=35, max_energy=70, difficulty=stage)
        self.player = player
        self.turn_count = -1
        self.dodge_timer = Timer(750 - (self.enemy.difficulty * 100))
        self.in_action = False
        self.can_dodge = False

        self.damage = 0
        self.heal_value = 20


    def _choose_enemy_move_(self, diff: int):
        move_chance = random.randint(1,100)
        move = 0
        if self.enemy.energy < 10:   
            return move
        
        if diff == 0:
            move = random.randint(0,1)
        elif diff == 1:
            if move_chance < 70:
                move = 1
        elif diff == 2:
            if move_chance < 80:
                move = 1
        elif diff == 3:
            if move_chance < 90:
                move = 1
        else:
            move = 1
        return move    

    def _calculate_damage_(self, attack: int, defense: int, move: int):
        move_damage = 50.0
        if move == 1:
            move_damage = 70.0

        rand_mult = random.uniform(0.9, 1.1)
        
        dmg = int(rand_mult * (2.0 * (float(attack) / float(defense)) * move_damage) / 10)
        if dmg <= 0:
            dmg = 1
        return dmg

    def _use_item_(self):
        self.player.health += self.heal_value
        self.player.item_count -= 1

        if self.player.health > self.player.max_health:
            self.player.health = self.player.max_health

    def start_dodge_timer(self):
        self.dodge_timer.activate()
        self.turn_count += 1

    def set_up_turns(self, player_move):
        self.player.move = player_move
        self.enemy.move = self._choose_enemy_move_(self.enemy.difficulty)
        self.turn_count = 0
        self.in_action = True

    def execute_turn(self, turn):
        self.turn_count += 1
        if turn == 'PLAYER':
            if self.player.move == 2:
                before_heal = self.player.health
                self._use_item_()
                self.damage = self.player.health - before_heal
            else:
                self.damage = self._calculate_damage_(self.player.attack, self.enemy.defense, self.player.move)
                if self.damage > self.enemy.health:
                    self.damage = self.enemy.health
                self.enemy.health -= self.damage
                if self.player.move == 1:
                    self.player.energy -= 10

            if self.player.move != 1 and self.player.energy != self.player.max_energy:
                self.player.energy += 5
                
        elif turn == 'ENEMY':
            self.damage = self._calculate_damage_(self.enemy.attack, self.player.defense, self.enemy.move)
            if self.damage > self.player.health:
                self.damage = self.player.health
            self.player.health -= self.damage
            if self.enemy.move == 1:
                self.enemy.energy -= 10
            else:
                self.enemy.energy += 5
            self.in_action = False
            
