import os,sys,time,threading,requests
from audio import start_recording, detect_keyword
from language_recognize import test_one

current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
sys.path.append(parent_dir)

from uiutils import (
    dog, clear_bottom,clear_top,lcd_draw_string, display, splash, 
    line_break,  draw_offline, draw, 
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

from speak_iat_en import rec_wav_music_en

#define base fuctions
font2 = get_font(16)
button=Button()
'''
   Function Name:show_words_Dog
   Function Content:Cue word display 
'''

splash_theme_color = (15,21,46)

def button_listener():
    while True:
        if button.press_b():
            print("Button B pressed, exiting...")
            os._exit(0) 
        time.sleep(0.1)


#Start button listening thread
button_thread = threading.Thread(target=button_listener)
button_thread.daemon = True  
button_thread.start()

def actions_AI(act):

    if act == 0:
        return False

    command_actions_cn = [
            "跳舞",
            "俯卧撑",
            "撒尿",
            "伸懒腰",
            "祈祷",
            "鸡头",
            "找食物",
            "向下抓取",
            "波浪",
            "乞讨"
        ]


    command_actions_en = [
             "dance",
              "push up",
              "take a pee",
              "stretch body",
              "start pray",
              "chicken head",
              "look for food",
              "pick up",
              "do wave",
              "beg"
              ]

    if la == 'cn':
        commands = command_actions_cn
    else :
        commands = command_actions_en
        
    mincmd=0
    minindex=len(commands)
    mark=False

    if la == 'cn':
        for i,cmd in enumerate(commands):
            ix=act.find(cmd)
            if ix>-1 and ix<=minindex:
                mincmd=i+1
                minindex=ix
                mark=True
    else :
        for i,cmd in enumerate(commands):
            ix=act.find(cmd)
            if ix>-1:
                mincmd=i+1
                minindex=ix
                mark=True


    if mark:
        if mincmd==1 :
            dog.action(23)
            time.sleep(6)
            dog.reset()
        elif mincmd==2 :
            dog.action(21)
            time.sleep(8)
            dog.reset()
        elif mincmd==3 :
            dog.action(11)
            time.sleep(7)
            dog.reset()
        elif mincmd==4 :
            dog.action(14)
            time.sleep(10)
            dog.reset()
        elif mincmd==5 :
            dog.action(17)
            time.sleep(6)
            dog.reset()
        elif mincmd==6 :
            dog.action(20)
            time.sleep(9)
            dog.reset()
        elif mincmd==7 :
            dog.action(18)
            time.sleep(3)
            dog.reset()
        elif mincmd==8 :
            dog.action(130)
            time.sleep(6)
            dog.reset()
        elif mincmd==9 :
            dog.action(15)
            time.sleep(6)
            dog.reset()
        elif mincmd==10 :
            dog.action(17)
            time.sleep(6)
            dog.reset()
            
        time.sleep(3)

    else:
        print("Command not found")
        error_msg = "错误命令词，请再次尝试" if la == "cn" else "Wrong command. Please try again"
        clear_top()
        lcd_draw_string(
            draw, 60, 70, error_msg, color=(255, 0, 0), scale=font2, mono_space=False
        )
        display.ShowImage(splash)
        time.sleep(1)
        dog.reset()
        return False


def show_words_dog():
    if la=="cn":
      lcd_draw_string(draw, 10, 150, "跳舞|俯卧撑|撒尿|伸懒腰|祈祷|鸡头|找食物", color=(0, 255, 255), scale=font2, mono_space=False)
      lcd_draw_string(draw, 10, 170, "向下抓取|波浪|乞讨", color=(0, 255, 255), scale=font2, mono_space=False)
    else:
      lcd_draw_string(draw, 10, 150, "Dance|PushUp|Pee|Strech|Pray|Beg", color=(0, 255, 255), scale=font2, mono_space=False)
      lcd_draw_string(draw, 10, 170, "LookingForFood|GrabDown|Wave", color=(0, 255, 255), scale=font2, mono_space=False)
      lcd_draw_string(draw, 10, 190, "ChickenHead", color=(0, 255, 255), scale=font2, mono_space=False)
    
    display.ShowImage(splash)



#Test the network
net = False
try:
    html = requests.get("http://www.baidu.com", timeout=2)
    net = True
except Exception as e:
    print(f"Network check failed: {e}")
    net = False

#Record and control the dog
if net:
    draw.rectangle([(0, 111), (320, 240)], fill=splash_theme_color)    
    while True:
        show_words_dog()
        if detect_keyword():
            clear_top()
            start_recording()
            if la == 'cn':
                content = test_one()
            else:
                content = rec_wav_music_en()
 
            if content != "":
                clear_top()
                speech_list = content #line_break(content)
                print(speech_list)
               
                if la == "en":
                    speech_list = line_break(content)
                    english_only = ''.join(char for char in speech_list if ord(char) < 128)
                    display_text = english_only
                else:
                    display_text = speech_list
                
                
                draw.rectangle([(0, 111), (320, 240)], fill=splash_theme_color)
                time.sleep(.1)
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
                
               
                if not actions_AI(content):
                    continue  

            if content == 0:
               break

        time.sleep(0.1)  
else:
    draw_offline()
    while True:
        time.sleep(0.1)

