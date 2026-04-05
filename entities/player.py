import pygame
from settings import *
from entities.bullet import Bullet

class Player(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((50, 50))
        self.image.fill(BLUE)
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)

        self.pos = pygame.math.Vector2(x, y)
        self.vel = pygame.math.Vector2(0, 0)

        # FSM State & Status lingkungan
        self.state = 'idle'
        self.on_ground = False
        self.jump_pressed = False

        # Variabel Bidikan dan Tembakan
        self.facing = pygame.math.Vector2(1, 0) # Default menghadap Kanan
        self.ammo = MAX_AMMO
        self.last_shot_time = 0
        self.is_shooting = False

    def get_aim_direction(self, keys):
        # Deteksi arah bidikan dari Arrow Keys
        aim = pygame.math.Vector2(0, 0)
        if keys[pygame.K_LEFT]:
            aim.x = -1
        if keys[pygame.K_RIGHT]:
            aim.x = 1
        if keys[pygame.K_UP]:
            aim.y = -1
        if keys[pygame.K_DOWN]:
            aim.y = 1
            
        # Jika tombol ditekan, update normalisasinya (untuk mendukung diagonal presisi)
        if aim.length() > 0:
            aim = aim.normalize()
            self.facing = aim
            
        return self.facing

    def shoot(self, bullets_group, all_sprites):
        current_time = pygame.time.get_ticks()
        
        # Cek ketersediaan peluru dan batasan Cooldown
        if self.ammo > 0 and current_time - self.last_shot_time > FIRE_COOLDOWN:
            self.ammo -= 1
            self.last_shot_time = current_time
            
            # Melahirkan objek Bullet dari tengah posisi Player dengan membawa arah peluncuran
            bullet = Bullet(self.rect.centerx, self.rect.centery, self.facing)
            bullets_group.add(bullet)
            all_sprites.add(bullet)

    def reload(self):
        # Mengembalikan kapasitas peluru ke angka peluru maksimum
        self.ammo = MAX_AMMO
        print("Reloaded! Kapasitas peluru kembali penuh.")

    def input(self, bullets_group, all_sprites):
        keys = pygame.key.get_pressed()
        
        # Gerakan Horizontal (A, D)
        if keys[pygame.K_a]:
            self.vel.x = -PLAYER_SPEED
            # Jika user tidak sedang bidik pakai Panah, biarkan ia menghadap ke belakang saat mundur
            if not (keys[pygame.K_UP] or keys[pygame.K_DOWN] or keys[pygame.K_LEFT] or keys[pygame.K_RIGHT]):
                self.facing = pygame.math.Vector2(-1, 0)
        elif keys[pygame.K_d]:
            self.vel.x = PLAYER_SPEED
            if not (keys[pygame.K_UP] or keys[pygame.K_DOWN] or keys[pygame.K_LEFT] or keys[pygame.K_RIGHT]):
                self.facing = pygame.math.Vector2(1, 0)
        else:
            self.vel.x = 0

        # Update Aim Direction via Arrow Keys
        self.get_aim_direction(keys)

        # Gerakan Vertikal (Lompat W)
        if keys[pygame.K_w]:
            if self.on_ground and not self.jump_pressed:
                self.jump()
            self.jump_pressed = True
        else:
            self.jump_pressed = False

        # Tembak dengan tombol X
        if keys[pygame.K_x]:
            if not self.is_shooting:
                self.shoot(bullets_group, all_sprites)
            self.is_shooting = True
        else:
            self.is_shooting = False

        # Reload manual pakai R
        if keys[pygame.K_r]:
            self.reload()

    def jump(self):
        self.vel.y = JUMP_FORCE
        self.on_ground = False

    def check_collisions(self, direction, tiles_group):
        if direction == 'horizontal':
            for sprite in tiles_group:
                if sprite.rect.colliderect(self.rect):
                    if self.vel.x > 0:
                        self.rect.right = sprite.rect.left
                    if self.vel.x < 0:
                        self.rect.left = sprite.rect.right
                    self.pos.x = self.rect.x

        if direction == 'vertical':
            self.on_ground = False
            for sprite in tiles_group:
                if sprite.rect.colliderect(self.rect):
                    if self.vel.y > 0:
                        self.rect.bottom = sprite.rect.top
                        self.vel.y = 0
                        self.on_ground = True
                    if self.vel.y < 0:
                        self.rect.top = sprite.rect.bottom
                        self.vel.y = 0
                    self.pos.y = self.rect.y

    def get_state(self):
        if self.vel.y < 0:
            self.state = 'jump'
        elif self.vel.y > 1:
            self.state = 'fall'
        elif self.vel.x != 0:
            self.state = 'run'
        else:
            self.state = 'idle'

    def update(self, dt, tiles_group, bullets_group, all_sprites):
        self.input(bullets_group, all_sprites)

        # X Constraint Update
        self.pos.x += self.vel.x * dt
        self.rect.x = round(self.pos.x)
        self.check_collisions('horizontal', tiles_group)

        # Y Constraint Update 
        self.vel.y += GRAVITY * dt
        if self.vel.y > TERMINAL_VELOCITY:
            self.vel.y = TERMINAL_VELOCITY
        self.pos.y += self.vel.y * dt
        self.rect.y = round(self.pos.y)
        self.check_collisions('vertical', tiles_group)

        self.get_state()
