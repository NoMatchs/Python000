# import pygame
# import math
# import random
# import sys

# # 初始化
# pygame.init()
# WIDTH, HEIGHT = 900, 700
# screen = pygame.display.set_mode((WIDTH, HEIGHT))
# pygame.display.set_caption("圣诞树粒子效果")
# clock = pygame.time.Clock()

# # 颜色
# BLACK = (0, 0, 0)
# WHITE = (255, 255, 255)
# GREEN = (0, 255, 0)
# RED = (255, 50, 50)
# GOLD = (255, 215, 0)
# BLUE = (100, 150, 255)
# PINK = (255, 150, 200)

# # 圣诞树粒子
# particles = []
# # 装饰粒子（星星、彩灯等）
# decorations = []
# # 飘落的雪花
# snowflakes = []

# # 树的参数
# TREE_X = WIDTH // 2
# TREE_TOP_Y = 80
# TREE_BOTTOM_Y = 580
# TREE_WIDTH = 380  # 最宽处的宽度


# # 生成圣诞树粒子
# def create_tree():
#     """在锥形区域内生成绿色粒子"""
#     for _ in range(1200):
#         # 随机y坐标（从顶部到底部）
#         y = random.uniform(TREE_TOP_Y, TREE_BOTTOM_Y)
#         # 计算该高度处的树宽（线性增长）
#         t = (y - TREE_TOP_Y) / (TREE_BOTTOM_Y - TREE_TOP_Y)
#         half_width = (TREE_WIDTH * t) / 2

#         # 随机x坐标，可以稍微超出边界以增加自然感
#         x = random.uniform(TREE_X - half_width, TREE_X + half_width)

#         # 颜色：深绿到亮绿变化
#         g = random.randint(120, 255)
#         r = random.randint(0, 40)
#         b = random.randint(0, 60)
#         color = (r, g, b)

#         # 粒子大小
#         size = random.uniform(1.5, 3.5)
#         # 闪烁速度
#         speed = random.uniform(0.5, 2.0)
#         phase = random.uniform(0, 2 * math.pi)

#         particles.append(
#             {
#                 "x": x,
#                 "y": y,
#                 "base_color": color,
#                 "size": size,
#                 "speed": speed,
#                 "phase": phase,
#                 "type": "tree",
#             }
#         )


# def create_decorations():
#     """生成星星和彩灯装饰"""
#     # 树顶星星
#     decorations.append(
#         {
#             "x": TREE_X,
#             "y": TREE_TOP_Y - 10,
#             "color": GOLD,
#             "size": 12,
#             "phase": 0,
#             "speed": 3,
#             "type": "star",
#         }
#     )

#     # 随机彩灯
#     for _ in range(40):
#         y = random.uniform(TREE_TOP_Y + 30, TREE_BOTTOM_Y - 10)
#         t = (y - TREE_TOP_Y) / (TREE_BOTTOM_Y - TREE_TOP_Y)
#         half_width = (TREE_WIDTH * t) / 2 * 0.8  # 稍微靠内
#         x = random.uniform(TREE_X - half_width, TREE_X + half_width)

#         # 随机颜色
#         color = random.choice([RED, GOLD, BLUE, PINK, (255, 100, 100), (100, 255, 200)])
#         size = random.uniform(4, 7)
#         phase = random.uniform(0, 2 * math.pi)
#         speed = random.uniform(1.0, 3.0)

#         decorations.append(
#             {
#                 "x": x,
#                 "y": y,
#                 "color": color,
#                 "size": size,
#                 "phase": phase,
#                 "speed": speed,
#                 "type": "light",
#             }
#         )

#     # 随机小星星（装饰）
#     for _ in range(15):
#         y = random.uniform(TREE_TOP_Y + 20, TREE_BOTTOM_Y - 30)
#         t = (y - TREE_TOP_Y) / (TREE_BOTTOM_Y - TREE_TOP_Y)
#         half_width = (TREE_WIDTH * t) / 2 * 0.7
#         x = random.uniform(TREE_X - half_width, TREE_X + half_width)
#         decorations.append(
#             {
#                 "x": x,
#                 "y": y,
#                 "color": (255, 255, 180),
#                 "size": random.uniform(3, 5),
#                 "phase": random.uniform(0, 2 * math.pi),
#                 "speed": random.uniform(2, 4),
#                 "type": "small_star",
#             }
#         )


# def create_snowflakes():
#     """创建雪花粒子"""
#     for _ in range(150):
#         snowflakes.append(
#             {
#                 "x": random.uniform(0, WIDTH),
#                 "y": random.uniform(0, HEIGHT),
#                 "size": random.uniform(1.5, 4),
#                 "speed_y": random.uniform(0.5, 2.0),
#                 "speed_x": random.uniform(-0.3, 0.3),
#                 "alpha": random.uniform(100, 255),
#                 "phase": random.uniform(0, 2 * math.pi),
#                 "sway_speed": random.uniform(0.5, 1.5),
#             }
#         )


# # 初始化
# create_tree()
# create_decorations()
# create_snowflakes()


# # 绘制星星（五角星）
# def draw_star(surface, x, y, size, color):
#     """绘制一个五角星"""
#     points = []
#     for i in range(10):
#         angle = math.pi / 2 + i * math.pi / 5
#         if i % 2 == 0:
#             r = size
#         else:
#             r = size * 0.4
#         px = x + r * math.cos(angle)
#         py = y - r * math.sin(angle)
#         points.append((px, py))
#     pygame.draw.polygon(surface, color, points)


# # 主循环
# running = True
# time_elapsed = 0

# while running:
#     dt = clock.tick(60) / 1000.0  # 秒
#     time_elapsed += dt

#     # 事件处理
#     for event in pygame.event.get():
#         if event.type == pygame.QUIT:
#             running = False
#         elif event.type == pygame.KEYDOWN:
#             if event.key == pygame.K_ESCAPE:
#                 running = False

#     # 清屏
#     screen.fill((5, 5, 15))  # 深蓝黑色背景

#     # 绘制背景星星（固定的小点）
#     for i in range(100):
#         sx = (i * 137) % WIDTH
#         sy = (i * 291) % HEIGHT
#         brightness = 100 + int(80 * math.sin(time_elapsed * 2 + i))
#         pygame.draw.circle(screen, (brightness, brightness, brightness), (sx, sy), 1)

#     # 绘制雪花
#     for sf in snowflakes:
#         # 更新位置
#         sf["y"] += sf["speed_y"] * 60 * dt
#         sf["x"] += (
#             sf["speed_x"] * 60 * dt
#             + math.sin(time_elapsed * sf["sway_speed"] + sf["phase"]) * 0.3
#         )

#         # 重置出界的雪花
#         if sf["y"] > HEIGHT + 10:
#             sf["y"] = -10
#             sf["x"] = random.uniform(0, WIDTH)
#         if sf["x"] < -10:
#             sf["x"] = WIDTH + 10
#         if sf["x"] > WIDTH + 10:
#             sf["x"] = -10

#         # 绘制雪花
#         alpha = sf["alpha"]
#         color = (alpha, alpha, alpha)
#         pygame.draw.circle(screen, color, (int(sf["x"]), int(sf["y"])), int(sf["size"]))

#     # 绘制树的粒子（先绘制，作为底层）
#     for p in particles:
#         if p["type"] == "tree":
#             # 闪烁效果
#             flicker = 0.7 + 0.3 * math.sin(time_elapsed * p["speed"] + p["phase"])
#             r = int(p["base_color"][0] * flicker)
#             g = int(p["base_color"][1] * flicker)
#             b = int(p["base_color"][2] * flicker)
#             color = (r, g, b)
#             pygame.draw.circle(
#                 screen, color, (int(p["x"]), int(p["y"])), int(p["size"])
#             )

#     # 绘制装饰
#     for d in decorations:
#         flicker = 0.5 + 0.5 * math.sin(time_elapsed * d["speed"] + d["phase"])

#         if d["type"] == "star":
#             # 树顶大星星
#             draw_star(screen, d["x"], d["y"], d["size"], d["color"])
#             # 光晕
#             glow_size = d["size"] + 4 + 2 * math.sin(time_elapsed * 4)
#             pygame.draw.circle(
#                 screen, (255, 255, 200), (int(d["x"]), int(d["y"])), int(glow_size), 1
#             )

#         elif d["type"] == "light":
#             # 彩灯
#             size = d["size"] * (0.7 + 0.5 * flicker)
#             color = tuple(int(c * (0.6 + 0.4 * flicker)) for c in d["color"])
#             pygame.draw.circle(screen, color, (int(d["x"]), int(d["y"])), int(size))
#             # 添加光晕效果
#             glow_color = tuple(min(255, c + 80) for c in color)
#             pygame.draw.circle(
#                 screen, glow_color, (int(d["x"]), int(d["y"])), int(size * 1.8), 1
#             )

#         elif d["type"] == "small_star":
#             # 小星星闪烁
#             if flicker > 0.3:
#                 draw_star(
#                     screen,
#                     d["x"],
#                     d["y"],
#                     d["size"] * (0.6 + 0.4 * flicker),
#                     d["color"],
#                 )

#     # 绘制树干
#     trunk_width = 50
#     trunk_height = 70
#     trunk_rect = pygame.Rect(
#         TREE_X - trunk_width // 2, TREE_BOTTOM_Y - 10, trunk_width, trunk_height
#     )
#     pygame.draw.rect(screen, (100, 60, 20), trunk_rect)
#     # 树干纹理
#     for i in range(5):
#         ty = TREE_BOTTOM_Y - 10 + i * 15
#         pygame.draw.line(
#             screen,
#             (70, 40, 10),
#             (TREE_X - trunk_width // 2 + 5, ty),
#             (TREE_X + trunk_width // 2 - 5, ty),
#             2,
#         )

#     # 绘制一些飘落的彩色小粒子（增加氛围）
#     for i in range(30):
#         angle = time_elapsed * 1.5 + i * 0.8
#         radius = 180 + 30 * math.sin(time_elapsed * 1.2 + i)
#         px = TREE_X + radius * math.cos(angle)
#         py = TREE_BOTTOM_Y - 50 + radius * 0.3 * math.sin(angle * 1.3)
#         color = random.choice([RED, GOLD, GREEN, BLUE])
#         # 固定随机状态，这里简化处理
#         pygame.draw.circle(screen, color, (int(px), int(py)), 2)

#     # 绘制底部地面光晕
#     for i in range(30):
#         y_off = TREE_BOTTOM_Y + 30 + i * 3
#         alpha_val = 80 - i * 2
#         if alpha_val > 0:
#             color = (0, alpha_val, 0)
#             pygame.draw.ellipse(
#                 screen, color, (TREE_X - 220 + i * 4, y_off, 440 - i * 8, 40 - i * 2), 1
#             )

#     # 绘制文字
#     font = pygame.font.Font(None, 40)
#     text = font.render("Merry Christmas!", True, (255, 220, 150))
#     text_rect = text.get_rect(center=(WIDTH // 2, HEIGHT - 40))
#     screen.blit(text, text_rect)

#     # 添加柔和的光晕到树顶星星周围
#     glow_surface = pygame.Surface((200, 200), pygame.SRCALPHA)
#     for r in range(100, 0, -10):
#         alpha = 2 if r < 60 else 1
#         pygame.draw.circle(glow_surface, (255, 255, 200, alpha), (100, 100), r)
#     screen.blit(
#         glow_surface, (TREE_X - 100, TREE_TOP_Y - 110), special_flags=pygame.BLEND_ADD
#     )

#     pygame.display.flip()

# pygame.quit()
# sys.exit()

x = [1, 2, 1, 1, 1, 2]
for i in x:
    if i == 1:
        x.remove(1)
print(x)
