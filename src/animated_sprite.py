import pygame


class Animation:

    def __init__(self, image, steps):
        self.sheet = image
        self.master_list = self._make_master_list_(steps)
        self.anim_speed = 150
        self.last_update = 0
        self.current_time = 0
        self.current_frame = 0
        self.finished = False
        self.repeat = True
        self.action = 0


    def get_image(self, frame, action, width, height, scale, color):
        image = pygame.Surface((width, height)).convert_alpha()
        image.blit(self.sheet, (0, 0), ((frame * width), (action * height), width, height))
        image = pygame.transform.scale(image, (width * scale, height * scale))
        image.set_colorkey(color)

        return image

    # make master list
    def _make_master_list_(self, steps):
        anim_list = []
        anim_steps = steps
        action = 0

        for animation in anim_steps:
            temp_list = []
            for idx in range(animation):
                temp_list.append(self.get_image(idx, action, 16, 16, 10, (20, 20, 20)))
            anim_list.append(temp_list)
            action += 1

        return anim_list

    def play_anim(self, action, repeat=False):
        if self.action != action:
            self.action = action
            self.finished = False
            self.repeat = repeat
            self.current_frame = 0

    # play animation
    def update_anim(self, dt, surface, pos):
        self.current_time += dt

        if self.finished:
            self.last_update = self.current_time

        elif self.current_time - self.last_update >= self.anim_speed:
            self.current_frame += 1
            self.last_update = self.current_time
            if self.current_frame >= len(self.master_list[self.action]):
                if self.repeat:
                    self.current_frame = 0
                else:
                    self.current_frame = len(self.master_list[self.action]) - 1
                    self.finished = True

        self.draw_frame(surface, pos)

    def draw_frame(self, surface, pos):
        surface.blit(self.master_list[self.action][self.current_frame], pos)
