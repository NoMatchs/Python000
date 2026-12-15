import curses
import os
import random

# 最高分文件路径（放在脚本同目录）
HIGH_SCORE_FILE = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "snake_highscore.txt"
)


def load_high_score():
    """读取最高分，文件不存在或读失败就返回 0"""
    try:
        with open(HIGH_SCORE_FILE, "r") as f:
            return int(f.read().strip())
    except (FileNotFoundError, ValueError):
        return 0


def save_high_score(score):
    """保存最高分"""
    try:
        with open(HIGH_SCORE_FILE, "w") as f:
            f.write(str(score))
    except OSError:
        pass  # 写文件失败就算了，不影响游戏


def main(stdscr):
    # ---------- 初始化 ----------
    curses.curs_set(0)  # 隐藏光标
    stdscr.nodelay(True)  # getch 不阻塞
    stdscr.timeout(100)  # 基础速度：100ms 一帧

    curses.start_color()
    curses.init_pair(1, curses.COLOR_RED, curses.COLOR_BLACK)  # 食物
    curses.init_pair(2, curses.COLOR_GREEN, curses.COLOR_BLACK)  # 蛇
    curses.init_pair(3, curses.COLOR_YELLOW, curses.COLOR_BLACK)  # 分数
    curses.init_pair(4, curses.COLOR_CYAN, curses.COLOR_BLACK)  # 边框

    # ---------- 窗口尺寸保护 ----------
    term_h, term_w = stdscr.getmaxyx()
    sh = min(40, term_h - 2)  # 留 1 行给分数，再留 1 行余量
    sw = min(120, term_w - 1)

    if sh < 6 or sw < 15:
        stdscr.addstr(0, 0, "窗口太小，请放大终端后重试")
        stdscr.refresh()
        stdscr.getch()
        return

    # ---------- 游戏状态 ----------
    mid_y, mid_x = sh // 2, sw // 2
    snake = [(mid_y, mid_x), (mid_y, mid_x - 1), (mid_y, mid_x - 2)]
    direction = (0, 1)  # 向右

    def random_food():
        """生成一个不在蛇身上的食物"""
        while True:
            pos = (random.randint(1, sh - 2), random.randint(1, sw - 2))
            if pos not in snake:
                return pos

    food = random_food()
    score = 0
    high_score = load_high_score()

    # ---------- 主循环 ----------
    while True:
        # 1. 读按键
        key = stdscr.getch()
        if key == curses.KEY_UP and direction != (1, 0):
            direction = (-1, 0)
        elif key == curses.KEY_DOWN and direction != (-1, 0):
            direction = (1, 0)
        elif key == curses.KEY_LEFT and direction != (0, 1):
            direction = (0, -1)
        elif key == curses.KEY_RIGHT and direction != (0, -1):
            direction = (0, 1)
        elif key == ord("q") or key == ord("Q"):
            break

        # 2. 计算新蛇头
        head = snake[0]
        new_head = (head[0] + direction[0], head[1] + direction[1])

        # 3. 碰撞检测
        if (
            new_head[0] <= 0
            or new_head[0] >= sh - 1
            or new_head[1] <= 0
            or new_head[1] >= sw - 1
            or new_head in snake
        ):
            break

        # 4. 移动蛇
        snake.insert(0, new_head)
        if new_head == food:
            score += 1
            if score > high_score:
                high_score = score
            food = random_food()
            # 吃到食物加速：每吃一个快 3ms，最快 40ms
            stdscr.timeout(max(40, 100 - score * 3))
        else:
            snake.pop()

        # 5. 重绘
        stdscr.clear()

        # 边框（Y 坐标 +1，第 0 行留给分数）
        border_attr = curses.color_pair(4)
        for x in range(sw):
            stdscr.addstr(1, x, "#", border_attr)
            stdscr.addstr(sh, x, "#", border_attr)
        for y in range(1, sh + 1):
            stdscr.addstr(y, 0, "#", border_attr)
            stdscr.addstr(y, sw - 1, "#", border_attr)

        # 蛇
        for y, x in snake:
            stdscr.addstr(y + 1, x, "O", curses.color_pair(2))

        # 食物
        stdscr.addstr(food[0] + 1, food[1], "*", curses.color_pair(1))

        # 分数（第 0 行，居中）
        score_text = f" 分数: {score}   最高分: {high_score}   [Q 退出]  "
        x_pos = max(0, (sw - len(score_text)) // 2)
        stdscr.addstr(0, x_pos, score_text, curses.color_pair(3))

        stdscr.refresh()

    # ---------- 游戏结束 ----------
    save_high_score(high_score)

    stdscr.clear()
    over_text = " GAME OVER "
    stdscr.addstr(
        sh // 2 + 1,
        max(0, (sw - len(over_text)) // 2),
        over_text,
        curses.color_pair(1) | curses.A_BOLD,
    )
    final_text = f" 本局分数: {score}   最高分: {high_score}   按任意键退出 "
    stdscr.addstr(sh // 2 + 2, max(0, (sw - len(final_text)) // 2), final_text)
    stdscr.refresh()
    stdscr.nodelay(False)  # 这里要阻塞等待按键
    stdscr.getch()


curses.wrapper(main)
