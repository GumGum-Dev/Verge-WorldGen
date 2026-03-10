import pygame
import random
import math

class World:
    def __init__(self) -> None:
        self.tile_size = 20
        self.cols = 800 // self.tile_size
        self.rows = 600 // self.tile_size
        self.grid = [[{'type': 'grass', 'color': (74, 103, 65)} for _ in range(self.cols)] for _ in range(self.rows)]
        self.generate()
        self.trees = []
        self.rocks = []
        self.flowers = []
        self.details = []
        self.shores = []
        self.spawn_trees()
        self.spawn_rocks()
        self.spawn_flowers()
        self.spawn_details()
        self.find_shores()


    def generate(self):
        # ────────────────────────────────────────────────
        #  existing lakes
        # ────────────────────────────────────────────────
        for _ in range(random.randint(2, 3)):
            col = random.randint(0, self.cols - 1)
            row = random.randint(0, self.rows - 1)
            queue = [(row, col)]
            self.grid[row][col] = {'type': 'water', 'color': (40, 95, 100)}
            size = random.randint(30, 80)
            count = 1
            while queue and count < size:
                current = queue.pop(0)
                r, c = current
                neighbors = [(r-1, c), (r+1, c), (r, c-1), (r, c+1)]
                for nr, nc in neighbors:
                    if 0 <= nr < self.rows and 0 <= nc < self.cols and self.grid[nr][nc]['type'] == 'grass' and random.random() < 0.25:
                        self.grid[nr][nc] = {'type': 'water', 'color': (40, 95, 100)}
                        queue.append((nr, nc))
                        count += 1

        for _ in range(random.randint(3, 5)):
            col = random.randint(0, self.cols - 1)
            row = random.randint(0, self.rows - 1)
            queue = [(row, col)]
            variation = random.randint(-15, 15)
            self.grid[row][col] = {'type': 'water', 'color': (40, 95, 100)}
            size = random.randint(25, 100)
            count = 1
            while queue and count < size:
                current = queue.pop(0)
                r, c = current
                neighbors = [(r-1, c), (r+1, c), (r, c-1), (r, c+1)]
                for nr, nc in neighbors:
                    if 0 <= nr < self.rows and 0 <= nc < self.cols and self.grid[nr][nc]['type'] == 'grass' and random.random() < 0.45:
                        self.grid[nr][nc] = {'type': 'water', 'color': (40, 95, 100)}
                        queue.append((nr, nc))
                        count += 1

        # ────────────────────────────────────────────────
        #  existing rock patches
        # ────────────────────────────────────────────────
        for _ in range(random.randint(2, 3)):
            col = random.randint(0, self.cols - 1)
            row = random.randint(0, self.rows - 1)
            queue = [(row, col)]
            variation = random.randint(-15, 15)
            self.grid[row][col] = {'type': 'rock', 'color': (120 + variation, 110 + variation, 100 + variation)}
            size = random.randint(60, 150)
            count = 1
            while queue and count < size:
                current = queue.pop(0)
                r, c = current
                neighbors = [(r-1, c), (r+1, c), (r, c-1), (r, c+1)]
                for nr, nc in neighbors:
                    if 0 <= nr < self.rows and 0 <= nc < self.cols and self.grid[nr][nc]['type'] == 'grass' and random.random() < 0.5:
                        self.grid[nr][nc] = {'type': 'rock', 'color': (120 + variation, 110 + variation, 100 + variation)}
                        queue.append((nr, nc))
                        count += 1

        # ────────────────────────────────────────────────
        # forest patches 
        # ────────────────────────────────────────────────
        for _ in range(random.randint(4, 7)):        
            col = random.randint(0, self.cols - 1)
            row = random.randint(0, self.rows - 1)
            queue = [(row, col)]
            variation = random.randint(-20, 10)
            base_color = (40 + variation, 90 + variation, 35 + variation)
            self.grid[row][col] = {'type': 'forest', 'color': base_color}
            size = random.randint(70, 220)                 
            count = 1
            while queue and count < size:
                current = queue.pop(0)
                r, c = current
                neighbors = [(r-1, c), (r+1, c), (r, c-1), (r, c+1)]
                for nr, nc in neighbors:
                    if 0 <= nr < self.rows and 0 <= nc < self.cols:
                        if self.grid[nr][nc]['type'] == 'grass' and random.random() < 0.62:
                            self.grid[nr][nc] = {'type': 'forest', 'color': base_color}
                            queue.append((nr, nc))
                            count += 1

    def draw(self, screen):
        for row in range(self.rows):
            for col in range(self.cols):
                tile = self.grid[row][col]
                x = col * self.tile_size
                y = row * self.tile_size
                if tile['type'] != 'water':
                    pygame.draw.rect(screen, tile['color'], (x, y, self.tile_size, self.tile_size))
    
    def draw_water(self, screen, time):
        for row in range(self.rows):
            for col in range(self.cols):
                if self.grid[row][col]['type'] == 'water':
                    x = col * self.tile_size
                    y = row * self.tile_size
                    tile = self.grid[row][col]
                    wave = int(math.sin(time / 20 + x * 0.1) * 10)
                    r, g, b = tile['color']
                    animated_color = (r, g, max(150, min(255, b + wave)))
                    pygame.draw.rect(screen, animated_color, (x, y, self.tile_size, self.tile_size))
                    
                    ripple_offset = int(math.sin(time / 15 + col * 0.5) * 10)
                    if ripple_offset > 3:
                        pygame.draw.line(screen, ((84, 111, 155)), (x + 2, y + ripple_offset), (x + 8, y + ripple_offset), 1)

    def find_shores(self):
        for row in range(self.rows):
            for col in range(self.cols):
                if self.grid[row][col]['type'] == 'water':
                    neighbors = [(row-1, col), (row+1, col), (row, col-1), (row, col+1),
                                (row-1, col-1), (row-1, col+1), (row+1, col-1), (row+1, col+1)]
                    for nr, nc in neighbors:
                        if 0 <= nr < self.rows and 0 <= nc < self.cols:
                            if self.grid[nr][nc]['type'] != 'water':
                                x = nc * self.tile_size + self.tile_size // 2
                                y = nr * self.tile_size + self.tile_size // 2
                                # direction toward the water tile
                                dx = col - nc
                                dy = row - nr
                                self.shores.append({
                                    'x': x,
                                    'y': y,
                                    'dx': dx,
                                    'dy': dy,
                                    'variant': random.randint(0, 2)
                                })

    def spawn_trees(self):
        for row in range(self.rows):
            for col in range(self.cols):
                if self.grid[row][col]['type'] == 'forest' and random.random() < 0.4:
                    x = col * self.tile_size + self.tile_size // 2
                    y = row * self.tile_size + self.tile_size // 2
                    self.trees.append((x, y))
                if self.grid[row][col]['type'] == 'grass' and random.random() < 0.05:
                    x = col * self.tile_size + self.tile_size // 2
                    y = row * self.tile_size + self.tile_size // 2
                    self.trees.append((x, y))

    def spawn_rocks(self):
        for row in range(self.rows):
            for col in range(self.cols):
                if self.grid[row][col]['type'] == 'rock' and random.random() < 0.5:
                    x = col * self.tile_size + self.tile_size // 2
                    y = row * self.tile_size + self.tile_size // 2
                    self.rocks.append({'x': x, 'y': y, 'type': random.choice(['cluster', 'boulder', 'flat'])})
                if self.grid[row][col]['type'] == 'forest' and random.random() < 0.06:
                    x = col * self.tile_size + self.tile_size // 2
                    y = row * self.tile_size + self.tile_size // 2
                    self.rocks.append({'x': x, 'y': y, 'type': random.choice(['cluster', 'boulder', 'flat'])})

    def spawn_flowers(self):
        for row in range(self.rows):
            for col in range(self.cols):
                if self.grid[row][col]['type'] == 'grass' and random.random() < 0.08 or self.grid[row][col]['type'] == 'forest' and random.random() < 0.13:
                    x = col * self.tile_size + self.tile_size // 2
                    y = row * self.tile_size + self.tile_size // 2
                    self.flowers.append({
                        'x': x,
                        'y': y,
                        'type': random.choice(['daisy', 'wildflower', 'sunflower', 'poppy', 'tulip', 'rose'])
                    })

    def spawn_details(self):
        for row in range(self.rows):
            for col in range(self.cols):
                tile_type = self.grid[row][col]['type']
                tx = col * self.tile_size
                ty = row * self.tile_size
                if tile_type == 'grass':
                    for _ in range(3):
                        self.details.append({
                            'x': tx + random.randint(2, 18),
                            'y': ty + random.randint(2, 18),
                            'color': (55, 80, 48),
                            'size': 1
                        })
                elif tile_type == 'forest':
                    for _ in range(3):
                        self.details.append({
                            'x': tx + random.randint(2, 18),
                            'y': ty + random.randint(2, 18),
                            'color': ((25, 65, 25)),
                            'size': 1
                        })
                elif tile_type == 'rock':
                    for _ in range(3):
                        self.details.append({
                            'x': tx + random.randint(2, 18),
                            'y': ty + random.randint(2, 18),
                            'color': ((100, 95, 90)),
                            'size': 1
                        })
                elif tile_type == 'water':
                    for _ in range(3):
                        self.details.append({
                            'x': tx + random.randint(2, 18),
                            'y': ty + random.randint(2, 19),
                            'color': ((74, 98, 139)),
                            'size': 1
                        })

    def createFlowers(self, screen):
        for flower in self.flowers:
            x = flower['x']
            y = flower['y']
            if flower['type'] == 'daisy':
                pygame.draw.circle(screen, (180, 175, 100), (x + 1, y + 1), 3)
                pygame.draw.circle(screen, (230, 225, 140), (x, y), 3)
                pygame.draw.circle(screen, (255, 248, 180), (x - 1, y - 1), 2)
            elif flower['type'] == 'wildflower':
                pygame.draw.circle(screen, (90, 40, 110), (x + 1, y + 1), 3)
                pygame.draw.circle(screen, (140, 80, 170), (x, y), 3)
                pygame.draw.circle(screen, (175, 120, 200), (x - 1, y - 1), 2)
            elif flower['type'] == 'sunflower':
                pygame.draw.circle(screen, (140, 90, 10), (x + 1, y + 1), 3)
                pygame.draw.circle(screen, (210, 160, 20), (x, y), 3)
                pygame.draw.circle(screen, (255, 200, 50), (x - 1, y - 1), 2)
            elif flower['type'] == 'poppy':
                pygame.draw.circle(screen, (120, 15, 15), (x + 1, y + 1), 3)
                pygame.draw.circle(screen, (180, 30, 30), (x, y), 3)
                pygame.draw.circle(screen, (220, 70, 60), (x - 1, y - 1), 2)
            elif flower['type'] == 'tulip':
                pygame.draw.circle(screen, (130, 30, 90), (x + 1, y + 1), 3)
                pygame.draw.circle(screen, (185, 55, 130), (x, y), 3)
                pygame.draw.circle(screen, (220, 100, 165), (x - 1, y - 1), 2)
            elif flower['type'] == 'rose':
                pygame.draw.circle(screen, (110, 10, 30), (x + 1, y + 1), 3)
                pygame.draw.circle(screen, (165, 25, 50), (x, y), 3)
                pygame.draw.circle(screen, (210, 60, 80), (x - 1, y - 1), 2)

    def creatRocks(self, screen):
        for rock in self.rocks:
            x = rock['x']
            y = rock['y']
            for ox, oy, size in [(-4, 1, 3), (3, 2, 3), (0, -3, 3)]:
                pygame.draw.circle(screen, (55, 52, 48), (x + ox + 1, y + oy + 1), size)
                pygame.draw.circle(screen, (120, 115, 108), (x + ox, y + oy), size)
                pygame.draw.circle(screen, (160, 155, 148), (x + ox - 1, y + oy - 1), size - 1)


    def createTrees(self, screen, time):
        for x, y in self.trees:
            sway = math.sin(time/ 30 + x) * 2
            sx = int(x + sway)
            # shadow
            pygame.draw.circle(screen, (10, 35, 10), (sx + 3, y + 3), 13)
            # main canopy
            pygame.draw.circle(screen, (30, 90, 30), (sx, y), 12)
            # mid highlight
            pygame.draw.circle(screen, (45, 115, 35), (sx - 2, y - 2), 8)
            # top highlight
            pygame.draw.circle(screen, (60, 140, 45), (sx - 4, y - 4), 5)
            # bright spot
            pygame.draw.circle(screen, (80, 165, 60), (sx - 5, y - 5), 2)

    def createDetails(self, screen):
        for detail in self.details:  # loop through every detail we stored
            pygame.draw.circle(
                screen,           # the screen to draw on
                detail['color'],  # the color we stored
                (detail['x'], detail['y']),  # the position we stored
                detail['size']    # the size we stored
            )
