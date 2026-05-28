import time,os,sys
from xgolib import XGO

current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
sys.path.append(parent_dir)

from uiutils import display
from PIL import Image,ImageDraw,ImageFont


xgo=XGO("xgolite")


##前进
def Dog_forword(delay_time):
    xgo.move_x(20) 
    time.sleep(delay_time)
    xgo.stop()

## 后退
def Dog_back(delay_time):
    xgo.move_x(-20) 
    time.sleep(delay_time)
    xgo.stop()

## 左平移
def Dog_Left_move(delay_time):
    xgo.move_y(12) 
    time.sleep(delay_time)
    xgo.stop()

## 右平移
def Dog_Rihgt_move(delay_time):
    xgo.move_y(-12) 
    time.sleep(delay_time)
    xgo.stop()

## 左旋转
def Dog_LeftTurn(delay_time):
    xgo.turn(-30)
    time.sleep(delay_time)
    xgo.stop()

## 右旋转
def Dog_RightTurn(delay_time):
    xgo.turn(30)
    time.sleep(delay_time)
    xgo.stop()


def Dog_get_down():#趴下
    xgo.action(1)
    time.sleep(3)

def Dog_Stand_Up():#站起
    xgo.action(2)
    time.sleep(3)

def Dog_Turn_Around():#转圈
    xgo.action(4)
    time.sleep(5)

def Dog_Crawl():#匍匐前进
    xgo.action(3)
    time.sleep(5)

def Dog_Squat():#蹲起
    xgo.action(6)
    time.sleep(4)

def Dog_3_Axis():#三轴转动
    xgo.action(10)
    time.sleep(7)

def Dog_Pee():#撒尿
    xgo.action(11)
    time.sleep(7)

def Dog_Sit_Down():#坐下
    xgo.action(12)
    time.sleep(5)

def Dog_Wave_Hand():#招手
    xgo.action(13)
    time.sleep(7)

def Dog_Stretch():#伸懒腰
    xgo.action(14)
    time.sleep(10)

def Dog_Wave_Body():#波浪运动
    xgo.action(15)
    time.sleep(6)

def Dog_Swing():#摇摆运动
    xgo.action(16)
    time.sleep(6)

def Dog_Handshake():#握手
    xgo.action(19)
    time.sleep(10)

def Dog_Dance():#跳舞
    xgo.action(23)
    time.sleep(6)

def Dog_push_up():#俯卧撑
    xgo.action(21)
    time.sleep(8)

def Dog_show_arm():#展示机械臂(鸡头)
    xgo.action(20)
    time.sleep(9)

def arm_up():#机械臂上抓
    xgo.action(128)
    time.sleep(10)

def arm_middle():#机械臂中抓
    xgo.action(129)
    time.sleep(10)

def arm_down():#机械臂下抓
    xgo.action(130)
    time.sleep(10)

def Climb_The_Stairs():#上楼梯
    xgo.action(144)
    time.sleep(12)


#拍照
import cv2
from picamera2 import Picamera2
def take_photo():
    print("take a photo")
    time.sleep(0.5)
    picam2 = Picamera2()
    picam2.configure(
        picam2.create_preview_configuration(main={"format": "RGB888", "size": (320, 240)})
    )
    picam2.start()
    time.sleep(2)
    path = "./demos/dog_agent/rec.jpg"  
    picam2.capture_file(path)
    time.sleep(0.5)
    
    image = cv2.imread(path)
    
    b, g, r = cv2.split(image)
    image = cv2.merge((r, g, b))
    image = cv2.flip(image, 1)
    imgok = Image.fromarray(image)
    display.ShowImage(imgok)
    time.sleep(1)
    picam2.stop()
    picam2.close()
    cv2.destroyAllWindows()
    print("camera close")



from subprocess import Popen
#惊喜的叫
def play_sound_surprised():
    proc = Popen("sudo mplayer ./demos/dog_agent/surprised.wav", shell=True)
    proc.wait()
    time.sleep(2)

#生气的叫
def play_sound_anger():
    proc = Popen("sudo mplayer ./demos/dog_agent/anger.wav", shell=True)
    proc.wait()
    time.sleep(2)
  
    
#介绍自己 Introduce yourself
def play_myself():
    proc = Popen("sudo mplayer ./demos/dog_agent/myself.wav", shell=True)
    proc.wait()
    time.sleep(2)
    
    