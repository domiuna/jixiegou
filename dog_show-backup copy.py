from subprocess import Popen
from demos.uiutils import dog, draw, display, Button
import sys, time
from PIL import Image

# IniT Key
button = Button()

# PIC PATH
pic_path = "./demos/expression/"

# 退出标志
exit_flag = [False]

def check():
    """检查 B 键退出"""
    if button.press_b():
        exit_flag[0] = True
        dog.reset()

def show(expression_name_cs, pic_num):
    global canvas
    for i in range(0, pic_num):
        exp = Image.open(pic_path + expression_name_cs + "/" + str(i + 1) + ".png")
        display.ShowImage(exp)
        time.sleep(0.1)
        if button.press_b():
            dog.perform(0)
            sys.exit()


def grab_blue_ball():
    """
    自动定位并抓取蓝色小球，无需语音指令。
    流程：追踪 → 靠近 → 夹取 → 举起 → 放下 → 复位
    """
    import cv2
    import numpy as np
    from picamera2 import Picamera2
    from demos import PID

    if exit_flag[0]:
        return

    # --- PID 初始化 ---
    Px = 0.25
    Ix = 0
    Dx = 0.0001
    X_Middle_error = 160  # 图像X轴中心 (320/2)
    X_track_PID = PID.PositionalPID(Px, Ix, Dx)

    pos = 252  # 夹爪闭合位置（根据小球大小调节）

    # --- 蓝色 HSV 范围 ---
    color_lower = np.array([100, 150, 100])
    color_upper = np.array([120, 255, 255])

    # --- 机器狗准备姿态 ---
    dog.translation(['z'], [75])
    time.sleep(0.3)
    dog.attitude(['p'], [15])
    time.sleep(0.3)
    dog.pace('slow')

    # --- 摄像头启动 ---
    picam2 = Picamera2()
    picam2.configure(
        picam2.create_preview_configuration(main={"format": "RGB888", "size": (320, 240)})
    )
    picam2.start()
    time.sleep(1)

    # --- 追踪状态变量 ---
    g_mode = 1      # 1=追踪, 2=夹取
    step = 0         # 到达目标帧计数
    color_x = 0
    color_y = 0

    print("[抓球] 开始自动搜寻蓝色小球...")

    def limit_fun(input_val, vmin, vmax):
        if input_val < vmin:
            return vmin
        elif input_val > vmax:
            return vmax
        return input_val

    try:
        while not exit_flag[0]:
            # --- B键退出 ---
            if button.press_b():
                exit_flag[0] = True
                break

            frame = picam2.capture_array()
            frame_blur = cv2.GaussianBlur(frame, (5, 5), 0)
            hsv = cv2.cvtColor(frame_blur, cv2.COLOR_BGR2HSV)
            mask = cv2.inRange(hsv, color_lower, color_upper)
            mask = cv2.erode(mask, None, iterations=2)
            mask = cv2.dilate(mask, None, iterations=2)
            mask = cv2.GaussianBlur(mask, (3, 3), 0)
            cnts = cv2.findContours(mask.copy(), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)[-2]

            # ======= g_mode=1: 追踪 =======
            if g_mode == 1:
                if len(cnts) > 0:
                    cnt = max(cnts, key=cv2.contourArea)
                    (color_x, color_y), color_radius = cv2.minEnclosingCircle(cnt)
                    if color_radius > 10:
                        # 标记检测到的球
                        cv2.circle(frame, (int(color_x), int(color_y)),
                                   int(color_radius), (255, 0, 255), 2)

                        # PID 横向追踪
                        X_track_PID.SystemOutput = color_x
                        X_track_PID.SetStepSignal(X_Middle_error)
                        X_track_PID.SetInertiaTime(0.01, 0.1)
                        x_real_value = int(X_track_PID.SystemOutput)
                        x_real_value = limit_fun(x_real_value, -18, 18)
                        dog.move('y', x_real_value)

                        # 纵向：靠近小球
                        if color_y > 200 or color_y == 0:
                            if color_y > 208:
                                dog.move('x', -2)   # 太近，后退
                            else:
                                dog.move('x', 0)    # 最佳距离，停下
                        else:
                            dog.move('x', 10)       # 前进追赶

                    # --- 触发夹取条件 ---
                    if color_y > 200:
                        if abs(color_x - 160) < 20:
                            step += 1
                            dog.move('y', 0)        # 对正了，横向停下
                        else:
                            step = 0
                        if step > 5 and color_y < 208:
                            dog.stop()
                            g_mode = 2
                            print(f"[抓球] 已定位! 坐标:({int(color_x)},{int(color_y)}) ，开始夹取...")
                else:
                    color_x = 0
                    color_y = 0
                    dog.stop()

                cv2.putText(frame, "X:%d  Y:%d" % (int(color_x), int(color_y)),
                           (40, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 255), 3)

            # ======= g_mode=2: 夹取 =======
            elif g_mode == 2:
                dog.claw(0)                          # 张开夹爪
                time.sleep(1)
                dog.motor([52, 53], [19, 6])         # 下放手臂
                time.sleep(0.5)
                dog.motor([52, 53], [-20, 80])       # 调整角度
                time.sleep(2)
                dog.claw(pos)                        # 夹住小球
                time.sleep(1.5)
                dog.motor([52, 53], [20, -20])       # 抬起手臂
                time.sleep(0.5)
                dog.attitude(['p'], [0])             # 站立
                time.sleep(0.5)
                dog.motor([52, 53], [-13, -20])      # 收回手臂
                time.sleep(0.5)
                time.sleep(0.5)
                dog.turn(10)                         # 转身展示
                time.sleep(6)
                dog.stop()
                time.sleep(1.5)
                dog.claw(0)                          # 放下小球
                time.sleep(1)
                dog.claw(127)                        # 夹爪复位
                time.sleep(1)
                print("[抓球] 抓取完成!")
                break

            # --- 显示追踪画面 ---
            b, g, r = cv2.split(frame)
            img = cv2.merge((r, g, b))
            imgok = Image.fromarray(img)
            display.ShowImage(imgok)

    finally:
        dog.reset()
        picam2.stop()
        picam2.close()
        cv2.destroyAllWindows()
        print("[抓球] 摄像头已关闭，机器狗已复位。")


# ============================================================
# Phase 0: 自动抓取蓝色小球
# ============================================================
dog.reset()
grab_blue_ball()
check()

# ============================================================
# 以下内容完全未改动：舞蹈、表情、计时器均保持原样
# ============================================================
dog.perform(1)

# Play Music
proc = Popen("mplayer ./demos/music/Dream.mp3", shell=True)

# ========== 添加计时器 ==========
start_time = time.time()  # 记录开始时间
duration = 180  # 3分钟 = 180秒

# 定义所有表情列表（方便计算总时长，可选）
expressions = [
    ("sad", 14), ("naughty", 14), ("boring", 14), ("angry", 13),
    ("shame", 11), ("surprise", 15), ("happy", 12), ("sleepy", 19),
    ("seek", 12), ("lookaround", 12), ("love", 13), ("awkwardness", 11),
    ("eyes", 15), ("guffaw", 8), ("query", 7), ("Shakehead", 7),
    ("Stun", 8), ("wronged", 14)
]

while True:
    for exp_name, frames in expressions:
        # 检查是否超时
        if time.time() - start_time >= duration:
            break  # 跳出内层循环
        
        show(exp_name, frames)
    
    # 检查是否超时，如果是则退出外层循环
    if time.time() - start_time >= duration:
        break

# ========== 结束表演 ==========
dog.perform(0)
# 优雅停止音乐（发送信号让mplayer慢慢停止）
proc.terminate()  # 或者 proc.send_signal(15)
time.sleep(0.5)   # 等待半秒
if proc.poll() is None:  # 如果还没停止
    proc.kill()   # 强制停止
print("表演结束（3分钟已到）")
