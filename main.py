import pygame
import sys
from settings import *
from entities.player import Player
from entities.enemy import Enemy
from levels.tile import Tile

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Killer Cowboy - Phase 2 Combat 8-Way")
        self.clock = pygame.time.Clock()
        self.running = True

        # Inisiasi Setup UI sederhana
        pygame.font.init()
        self.font = pygame.font.SysFont('Arial', 24)

        # Deklarasi Sprite Groups Penuh
        self.all_sprites = pygame.sprite.Group()
        self.tiles_group = pygame.sprite.Group()
        self.bullets_group = pygame.sprite.Group()
        self.enemies_group = pygame.sprite.Group()

        self.setup_level()

    def setup_level(self):
        # Lantai dasar panjang
        floor = Tile(0, SCREEN_HEIGHT - 40, SCREEN_WIDTH, 40)
        self.tiles_group.add(floor)
        self.all_sprites.add(floor)

        # Platform
        platform1 = Tile(300, 500, 200, 20)
        platform2 = Tile(700, 400, 200, 20)
        platform3 = Tile(100, 300, 150, 20)
        
        # Dinding penghalang vertikal
        wall1 = Tile(500, 500, 40, 180)

        for p in [platform1, platform2, platform3, wall1]:
            self.tiles_group.add(p)
            self.all_sprites.add(p)

        # Inisialisasi Musuh Target Dummy Praktik
        enemy1 = Enemy(400, 450)
        enemy2 = Enemy(750, 350)
        self.enemies_group.add(enemy1, enemy2)
        self.all_sprites.add(enemy1, enemy2)

        # Inisialisasi Player di ujung
        self.player = Player(100, 200)
        self.all_sprites.add(self.player)

    def run(self):
        """Main game loop"""
        while self.running:
            dt = self.clock.tick(FPS) / 1000.0

            self.handle_events()
            self.update(dt)
            self.draw()

    def handle_events(self):
        """Menangani input dan event Pygame"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False


    def update(self, dt):
        """Memperbarui logika simulasi game lintas group"""
        
        # Cek update player dan kirim semua referensi Group
        self.player.update(dt, self.tiles_group, self.bullets_group, self.all_sprites)

        # Memajukan pergerakan posisi proyektil tembakan
        self.bullets_group.update(dt)

        # COLLISION TEST AREA:
        # Jika peluru nabrak grup lantai/tembok -> hapus(Kill) peluru (True), jangan temboknya (False)
        pygame.sprite.groupcollide(self.bullets_group, self.tiles_group, True, False)

        # Jika peluru menyentuh musuh dummy -> Hancurkan keduanya! (True pelurunya, True musuhnya)
        pygame.sprite.groupcollide(self.bullets_group, self.enemies_group, True, True)

    def draw(self):
        """Merender kanvas"""
        self.screen.fill(BLACK)
        
        # Gambar semua sprite ke layar (termasuk tile, player, musuh, peluru)
        self.all_sprites.draw(self.screen)

        # UI Indikator Amunisi Pistol Teks
        color_ammo = GREEN if self.player.ammo > 0 else RED
        ammo_text = self.font.render(f"Ammunition: {self.player.ammo}/{MAX_AMMO} [Press R to Reload]", True, color_ammo)
        
        # Melacak bidikan
        aim_text = self.font.render(f"Direction Aim: (X: {int(self.player.facing.x)}, Y: {int(self.player.facing.y)})", True, WHITE)
        
        self.screen.blit(ammo_text, (20, 20))
        self.screen.blit(aim_text, (20, 50))

        pygame.display.flip()

    def quit(self):
        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    game = Game()
    game.run()
    game.quit()
