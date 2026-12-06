import pygame
from entity import Player, Enemy
from battle import Battle


player = Player()
stage = 0
battle = Battle(player, stage)


def set_game():
    # reset stage
    # reset player
    # reset battle
    stage = 0
    player = Player()
    battle = Battle(player, stage)

# turn in action func
