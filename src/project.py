import sys


import pygame


from ui_comp import Button, Health_Bar
from battle import Battle
from text_particle import Text_Particle
from timer import Timer
import entity
import animated_sprite


WIDTH = 1080
HEIGHT = 720


def draw_text(text, x, y, surface, scale=1, color=(255, 255, 255)):
    font = pygame.font.SysFont('arialblack', int(30*scale))

    img = font.render(text, True, color)
    surface.blit(img, (x, y))


def button_list():
    buttons = []
    buttons.append(Button(15, 260, "Play", scale=0.8))

    buttons.append(Button(20, 440, "Fight",scale=1))
    buttons.append(Button(20, 570, "Heavy", scale=1))
    buttons.append(Button(540, 440, "Item",scale=1))
    buttons.append(Button(540, 570, "Menu", scale=1))

    buttons.append(Button(330, 235, "Resume", scale=0.8))
    buttons.append(Button(330, 300, "Controls", scale=0.8))
    buttons.append(Button(330, 550, "Back", scale=0.8))
    buttons.append(Button(330, 450, "Quit", scale=0.8))
    buttons.append(Button(330, 100, "Main Menu", scale=0.8))

    return buttons


def bar_list(player: entity.Player, enemy: entity.Enemy):
    bars = []
    bars.append(Health_Bar(9, 9, 450, 50, player.max_health))
    bars.append(Health_Bar(9, 65, 400, 20, player.max_energy, (250, 250, 50)))
    bars.append(Health_Bar(620, 9, 450, 50, enemy.max_health, reverse=True))
    bars.append(Health_Bar(670, 65, 400, 20, enemy.max_energy, (250, 250, 50), reverse=True))

    return bars


def anim_list():
    animations = []
    player_sheet = pygame.image.load('ui_img/player_sheet_temp.png').convert_alpha()
    animations.append(animated_sprite.Animation(player_sheet, [4, 9, 13, 8, 6, 9, 6]))
    enemy_sheet = pygame.image.load('ui_img/enemy_sheet_temp.png').convert_alpha()
    animations.append(animated_sprite.Animation(enemy_sheet, [4, 4, 8, 12, 6, 5]))

    return animations


def main():
    pygame.init()
    clock = pygame.time.Clock()
    dt = 0
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Turn-based RPG")

    battle_background = pygame.image.load('ui_img/battle_bkground.png').convert_alpha()
    menu_background = pygame.image.load('ui_img/menu_bkground.png').convert_alpha()
    main_menu_background = pygame.image.load('ui_img/main_menu_bkground.png').convert_alpha()

    text_particles = Text_Particle()

    player = entity.Player()
    stage = 0
    battle_begin = True
    battle_start_timer = Timer(1000)
    battle = Battle(player, stage)
    menu_type = 'MAIN'
    screen_state = 'MAIN'
    game_win = False

    ui_buttons = button_list()
    ui_bars = bar_list(player, battle.enemy)
    animations = anim_list()

    
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE and battle.turn_count > 0 and battle.turn_count < 3:
                    if battle.enemy.move == 0:
                        animations[1].play_anim(2)
                    elif battle.enemy.move == 1:
                        animations[1].play_anim(3)

                    if battle.can_dodge:
                        battle.in_action = False
                        battle.dodge_timer.deactivate()
                        text_particles.add("DODGED", 'PLAYER')
                        animations[0].play_anim(6)
                        if battle.enemy.move == 1:
                            battle.enemy.energy -= 9
                    else:
                        battle.turn_count = 2
                        

        text_particles.update(dt)

        screen.fill((200, 200, 255))

        if screen_state == 'GAME':

            screen.blit(battle_background)

            battle.dodge_timer.update()
            player.update(battle.player)
            ui_bars[0].update(screen, player.health)
            ui_bars[1].update(screen, player.energy)
            ui_bars[2].update(screen, battle.enemy.health)
            ui_bars[3].update(screen, battle.enemy.energy)

            draw_text(f"items left: {player.item_count}", 9, 365, screen)
            draw_text(f"stage {stage + 1}", 480, 9, screen)

            battle_start_timer.update()

            if battle_begin or battle_start_timer.active:
                battle_begin = False
                if not battle_start_timer.active:
                    text_particles.add(f"Stage {stage + 1}", size=100, move=False, start_time=1000)
                    battle_start_timer.activate()

            elif player.health <= 0:
                screen_state = 'GAME_OVER'
                battle.in_action = False
            elif battle.enemy.health <= 0 or game_win:
                animations[1].play_anim(5)
                if animations[1].finished:
                    stage += 1
                    if stage > 4:
                        screen_state = 'GAME_WIN'
                        game_win = True
                    else:
                        battle = Battle(player, stage)
                        ui_bars[2].max_hp = battle.enemy.max_health
                        ui_bars[3].max_hp = battle.enemy.max_energy
                        battle_begin = True
                    battle.in_action = False

            elif battle.dodge_timer.active:
                pass

            elif battle.in_action:
                if battle.turn_count == 0:
                    if animations[0].finished:
                        battle.execute_turn('PLAYER')
                        location = 'ENEMY'
                        if player.move == 2:
                            location = 'PLAYER'
                            animations[1].finished = True
                        else:
                            animations[1].play_anim(4)
                        text_particles.add(battle.damage, location, player.move)
                elif battle.turn_count == 1:
                    if animations[1].finished:
                        animations[1].play_anim(1)
                        if animations[1].finished:
                            battle.start_dodge_timer()
                            battle.can_dodge = True
                else:
                    battle.can_dodge = False
                    if battle.enemy.move == 0:
                        animations[1].play_anim(2)
                    else:
                        animations[1].play_anim(3)
                    
                    if animations[1].finished:
                        battle.execute_turn('ENEMY')
                        text_particles.add(battle.damage, 'PLAYER', battle.enemy.move)
                        animations[0].play_anim(4)

            elif ui_buttons[1].draw(screen):
                battle.set_up_turns(player_move=0)
                animations[0].play_anim(1)
            elif ui_buttons[2].draw(screen):
                if player.energy < 9:
                    text_particles.add("Not enough energy!", 'PLAYER')
                    battle.in_action = False
                else:
                    battle.set_up_turns(player_move=1)
                    animations[0].play_anim(2)
            elif ui_buttons[3].draw(screen):
                if player.item_count <= 0:
                    text_particles.add("No items left!", 'PLAYER')
                    battle.in_action = False
                else:
                    battle.set_up_turns(player_move=2)
                    animations[0].play_anim(3)
            elif ui_buttons[4].draw(screen):
                screen_state = 'MENU'

            if animations[0].finished:
                animations[0].play_anim(0, True)
            if animations[1].action != 1 and animations[1].finished:
                animations[1].play_anim(0, True)

            animations[0].update_anim(dt, screen, (100, 200))
            animations[1].update_anim(dt, screen, (800, 200))
            text_particles.draw(screen)


        elif screen_state == 'GAME_OVER':
            screen.blit(menu_background)
            ui_buttons[9].rect.topleft = (330, 370)
            draw_text("YOU DIED", 330, 100, screen, 2.5)
            if ui_buttons[9].draw(screen):
                player = entity.Player()
                stage = 0
                battle = Battle(player, stage)
                ui_bars[2].max_hp = battle.enemy.max_health
                ui_bars[3].max_hp = battle.enemy.max_energy
                screen_state = 'MAIN'


        elif screen_state == 'GAME_WIN':
            screen.blit(menu_background)
            ui_buttons[9].rect.topleft = (330, 370)
            draw_text("YOU WIN", 340, 100, screen, 2.5)
            if ui_buttons[9].draw(screen):
                player = entity.Player()
                stage = 0
                battle = Battle(player, stage)
                ui_bars[2].max_hp = battle.enemy.max_health
                ui_bars[3].max_hp = battle.enemy.max_energy
                screen_state = 'MAIN'


        elif screen_state == 'MENU':
            screen.blit(menu_background)
            menu_type = 'MENU'
            ui_buttons[6].rect.topleft = (330, 370)

            if ui_buttons[9].draw(screen):
                screen_state = 'MAIN'
            elif ui_buttons[5].draw(screen):
                screen_state = 'GAME'
            elif ui_buttons[6].draw(screen):
                screen_state = 'CONTROLS'


        elif screen_state == 'CONTROLS':
            screen.blit(menu_background)
            draw_text("Controls:\n\n\nClick buttons to act\n\nPress [SPACE] when enemy\nflashes to dodge attack", 330, 100, screen, scale=0.8)
            if ui_buttons[7].draw(screen):
                screen_state = menu_type


        elif screen_state == 'MAIN':
            menu_type = 'MAIN'
            screen.blit(main_menu_background)
            draw_text("DUNGEON RPG", 20, 100, screen, scale=3)
            ui_buttons[6].rect.topleft = (15, 380)
            ui_buttons[8].rect.topleft = (15, 500)

            if ui_buttons[0].draw(screen):
                screen_state = 'GAME'
                player = entity.Player()
                stage = 0
                battle = Battle(player, stage)
                battle_begin = True
                game_win = False
                ui_bars[2].max_hp = battle.enemy.max_health
                ui_bars[3].max_hp = battle.enemy.max_energy
            elif ui_buttons[6].draw(screen):
                screen_state = 'CONTROLS'
            elif ui_buttons[8].draw(screen):
                pygame.quit()
                sys.exit()


        pygame.display.flip()
        dt = clock.tick(60)


if __name__ == "__main__":
    main()