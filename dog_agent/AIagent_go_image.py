# 机械狗智能体主要程序入口文件
from dog_record import * #唤醒并录音
from dog_speak_iat import * #音频识别

import os,sys,time,threading,requests
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
sys.path.append(parent_dir)


from uiutils import (
    clear_top,lcd_draw_string, display, splash, 
    line_break, scroll_text_on_lcd, draw_offline, draw, 
    font2, Button, get_font,la
)

SPLASH_COLOR = (15, 21, 46)
def show_message(text, color=(255, 255, 255)):
    draw.rectangle((0, 0, display.height, display.width), fill=SPLASH_COLOR)
    draw.text((80, 100), text, fill=color, font=font2)
    display.ShowImage(splash)

if la=="cn":
    show_message("正在启动，请稍后", color=(255, 255, 255))
else:
    show_message("Starting up...", color=(255, 255, 255))

from dog_agent_Image import * #动作编排+图像的
from dog_base_control import * #基础动作
from dog_caw_api import * #抓取
from dog_football_api import * #踢球
from dog_tts import * #语音合成并播放
from dog_qa_api import * #动态查询时间日期

from dog_Track_food_api import Tarck_Food #追踪物体 Tracking objects
from dog_Track_line_api import Track_line #巡线 line patrol
from dog_Face_api import Face_recog #人脸 face
from dog_license_api import car_license #车牌 license plate
from dog_pose_api import pose_api #骨骼 bones
from dog_yolo_api import yolo_api #物体 object

font2 = get_font(16)
button=Button()

def button_listener():
    while True:
        if button.press_b():
            print("Button B pressed, exiting...")
            os._exit(0) 
        time.sleep(0.1)


response = ''
def Speak_Vioce():
    global response
    Dog_speaktts(response)


#Start button listening thread
button_thread = threading.Thread(target=button_listener)
button_thread.daemon = True  
button_thread.start()


def play_agent_image():
    print("start")
    global response
    while True:
        if detect_keyword():
            clear_top()
            #先把存在的录音删掉 First, delete the existing recording
            if os.path.exists('./demos/dog_agent/myrec.wav'):
                os.remove('./demos/dog_agent/myrec.wav')
            os.system("sudo pkill mplayer") 
            time.sleep(0.2)
            

            start_recording()
            time.sleep(0.2)
            rectext = rec_wav_music()#进行语音识别 Perform speech recognition
            

            #rectext = '描述下你看到了什么'
            print(rectext)
            
            if rectext != "":
                draw.rectangle([(0, 111), (320, 240)], fill=splash_theme_color)
                speech_list = line_break(rectext)
                ##print(speech_list)
               
                display_text = speech_list

                take_photo() #调用摄像头拍照  Call the camera to take photos
                time.sleep(0.5)
                
                try:
                    #进行动作编排 Perform action choreography
                    agent_plan_output = Dog_agent_plan_Image(rectext)#通义千问调用
                    #agent_plan_output = eval(Dog_agent_plan_Image(rectext))#讯飞星火使用
                    print('具体图像智能体编排动作如下\n', agent_plan_output)

                    response = agent_plan_output['response'] # 获取机器人想对我说的话 Get what the robot wants to say to me
                    print('开始语音合成并播放：'+response)
                except:
                    display_text = "请重试..."
                    lcd_draw_string(
                        draw,
                        10,
                        110,
                        display_text, 
                        color=(255, 255, 255),
                        scale=font2,
                        mono_space=False,
                    )
                    display.ShowImage(splash)
                    continue


                display_text = "Q:"+ display_text + '\n'+"A:"+response

                lcd_draw_string(
                    draw,
                    10,
                    110,
                    display_text, 
                    color=(255, 255, 255),
                    scale=font2,
                    mono_space=False,
                )
                display.ShowImage(splash)
                

                #开启语音线程,使其能边动边用 Activate the voice thread so that it can be used while moving
                tts_thread = threading.Thread(target=Speak_Vioce)
                tts_thread.daemon = True  
                tts_thread.start()
                
                time.sleep(2)

                for each in agent_plan_output['function']: # 运行智能体规划编排的每个函数 Run each function of intelligent agent planning and orchestration
                    print('开始执行动作', each)
                    try: #有异常往下接着运行 There is an abnormality and it continues to run downwards
                        eval(each)
                    except:
                        continue

        else :
            draw.rectangle([(0, 111), (320, 240)], fill=splash_theme_color)
            lcd_draw_string(
                draw,
                10,
                110,
                "没有识别到任何信息,请重试", 
                color=(255, 255, 255),
                scale=font2,
                mono_space=False,
            )
            display.ShowImage(splash)
            
        if rectext == 0:
            break
        
        
#运行验证部分 Run verification section

if __name__ == '__main__':
    #Test the network
    net = False
    try:
        html = requests.get("http://www.baidu.com", timeout=2)
        net = True
    except Exception as e:
        print(f"Network check failed: {e}")
        net = False

    if net:    
        play_agent_image()

    else:
        draw_offline()
        while True:
            time.sleep(0.1)