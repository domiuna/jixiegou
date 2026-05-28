# ============================================================
# 阳光彩虹小白马 主题表演
# 歌曲：大张伟《阳光彩虹小白马》(约3分钟)
# ============================================================

from subprocess import Popen
from demos.uiutils import dog, draw, display, Button

import sys, time
from PIL import Image

# Init Key
button = Button()

# PIC PATH
pic_path = "./demos/expression/"


def show(expression_name, pic_num):
    """播放表情动画序列"""
    for i in range(pic_num):
        exp = Image.open(pic_path + expression_name + "/" + str(i + 1) + ".png")
        display.ShowImage(exp)
        time.sleep(0.1)
        if button.press_b():
            proc.kill()
            dog.reset()
            sys.exit()


def show_multi(expr, pic_num, times):
    """重复播放某个表情多次"""
    for _ in range(times):
        show(expr, pic_num)
        if button.press_b():
            proc.kill()
            dog.reset()
            sys.exit()


# ============================================================
# 表演开始
# ============================================================

dog.reset()

# Play Music (保持不变)
proc = Popen("mplayer ./demos/music/sunshinerainbowwhitepony.mp3", shell=True)

# -----------------------------------------------------------
# Scene 1: 阳光升起 ~20s
# 阳光唤醒大地，小白马伸懒腰起床
# -----------------------------------------------------------
show_multi("sleepy", 19, 2)       # 困倦赖床 ~3.8s
dog.action(14); time.sleep(10)    # 伸懒腰 ~10s
show_multi("eyes", 15, 2)         # 眨眨眼 ~3.0s
dog.action(2); time.sleep(3)      # 站起来 ~3s
show_multi("happy", 12, 3)        # 阳光真好 ~3.6s

if button.press_b():
    proc.kill(); dog.reset(); sys.exit()

# -----------------------------------------------------------
# Scene 2: 快乐问候 ~25s
# 小白马向大家打招呼
# -----------------------------------------------------------
dog.action(13); time.sleep(7)     # 招手 "大家好!" ~7s
show_multi("love", 13, 3)         # 爱心眼 ~3.9s
dog.action(19); time.sleep(10)    # 握手 ~10s
show_multi("naughty", 14, 3)      # 俏皮眨眼 ~4.2s

if button.press_b():
    proc.kill(); dog.reset(); sys.exit()

# -----------------------------------------------------------
# Scene 3: 彩虹舞步 ~35s
# 一道彩虹挂天上，跳舞庆祝
# -----------------------------------------------------------
dog.action(4); time.sleep(5)      # 转圈圈 ~5s
show_multi("guffaw", 8, 3)        # 哈哈大笑 ~2.4s
show_multi("happy", 12, 3)        # 好开心 ~3.6s
dog.action(23); time.sleep(6)     # 跳舞 ~6s
show_multi("love", 13, 3)         # 散发爱心 ~3.9s
dog.action(16); time.sleep(6)     # 摇摆运动 ~6s
show_multi("naughty", 14, 3)      # 调皮模样 ~4.2s
show_multi("surprise", 15, 2)     # 惊喜表情 ~3.0s

if button.press_b():
    proc.kill(); dog.reset(); sys.exit()

# -----------------------------------------------------------
# Scene 4: 小白马奔腾 ~35s
# 小白马儿快快跑，左看看右看看
# -----------------------------------------------------------
show_multi("seek", 12, 2)         # 寻觅前方 ~2.4s
dog.move_x(20); time.sleep(2)     # 前进 ~2s
dog.stop()
show_multi("lookaround", 12, 2)   # 左顾右盼 ~2.4s
dog.turn(-30); time.sleep(2)      # 左转 ~2s
dog.stop()
show_multi("eyes", 15, 2)         # 睁大眼睛 ~3.0s
dog.move_x(20); time.sleep(2)     # 前进 ~2s
dog.stop()
show_multi("seek", 12, 2)         # 继续寻找 ~2.4s
dog.turn(30); time.sleep(2)       # 右转 ~2s
dog.stop()
show_multi("lookaround", 12, 2)   # 看看周围 ~2.4s
dog.move_x(20); time.sleep(2)     # 前进 ~2s
dog.stop()
show_multi("happy", 12, 3)        # 跑得好快乐 ~3.6s
dog.action(23); time.sleep(6)     # 兴奋跳舞 ~6s
show_multi("guffaw", 8, 3)        # 大笑 ~2.4s

if button.press_b():
    proc.kill(); dog.reset(); sys.exit()

# -----------------------------------------------------------
# Scene 5: 彩虹舞台 ~35s
# 彩虹彩虹真漂亮，展示才艺
# -----------------------------------------------------------
dog.action(15); time.sleep(6)     # 波浪运动 ~6s
show_multi("surprise", 15, 3)     # 惊叹不已 ~4.5s
dog.action(10); time.sleep(7)     # 三轴转体 ~7s
show_multi("love", 13, 3)         # 爱意满满 ~3.9s
dog.action(20); time.sleep(9)     # 展示机械臂 ~9s
show_multi("happy", 12, 4)        # 阳光开心 ~4.8s

if button.press_b():
    proc.kill(); dog.reset(); sys.exit()

# -----------------------------------------------------------
# Scene 6: 快乐告别 ~33s
# 阳光彩虹小白马，再见啦
# -----------------------------------------------------------
show_multi("love", 13, 3)         # 舍不得 ~3.9s
dog.action(6); time.sleep(4)      # 蹲起运动 ~4s
show_multi("naughty", 14, 2)      # 调皮一下 ~2.8s
dog.action(2); time.sleep(3)      # 挺直站好 ~3s
dog.action(23); time.sleep(6)     # 最后一支舞 ~6s
show_multi("guffaw", 8, 3)        # 开怀大笑 ~2.4s
dog.action(13); time.sleep(7)     # 招手说再见 ~7s
show_multi("happy", 12, 4)        # 阳光微笑 ~4.8s

# ============================================================
# 表演结束
# ============================================================
dog.reset()
proc.kill()
