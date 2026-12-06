import pygame
from entity import Player, Enemy
from battle import Battle


player = Player()
stage = 0
battle = Battle(player, stage)


def set_game():
    stage = 0
    player = Player()
    battle = Battle(player, stage)

# turn in action func
def turn_in_action():
    if battle.turn_count == 0:
        battle.execute_turn('PLAYER')
    elif battle.turn_count == 1:
        battle.start_dodge_timer()
    else:
        battle.execute_turn('ENEMY')