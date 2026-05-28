import os,sys,time,threading,requests,subprocess
from audio import start_recording, detect_keyword
from language_recognize import test_one

current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
sys.path.append(parent_dir)

from uiutils import (
    dog, clear_bottom,clear_top,lcd_draw_string, display, splash, 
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

from speak_iat_en import rec_wav_music_en


#define base fuctions
font2 = get_font(16)
button=Button()
'''
   Function Name:show_words_Dog
   Function Content:Cue word display 
'''

splash_theme_color = (15,21,46)
            
def open_AI_play():
    clear_bottom()
    
    if la == 'cn':
        text_lines = [
            ("踢走红色小球|踢红色球", 150),
            ("踢走绿色小球|踢绿色球", 170),
            ("踢走蓝色小球|踢蓝色球", 190),
            ("踢走黄色小球|踢黄色球", 210),
        ]
    else:
       text_lines = [
            ("Kick away the red ball", 150),
            ("Kick away the yellow ball" , 170),
            ("Kick away the green ball", 190),
            ("Kick away the blue ball",210)

        ]
    
    for text, y in text_lines:
        lcd_draw_string(draw, 10, y, text, color=(0, 255, 255), scale=font2, mono_space=False)
    
    display.ShowImage(splash)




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
    #print("act"+str(act))
    if act == 0:#空的
        return False

    command_actions_cn = [
                 '红色', #采用模糊识别
                 '绿色',
                 '蓝色',
                 '黄色',
                 '什么',
        ]


    command_actions_en = [
                 'red',
                 'green',
                 'blue',
                 'yellow',
                 'what',
                 'Red',
                 'Green',
                 'Blue',
                 'Yellow',
                 'What'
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
        if mincmd==1 or mincmd==6:
            time.sleep(1)
            os.system("python3 ./demos/speech_AI_football/speach_football.py red")
            #subprocess.Popen(['python', "./demos/speech_AI_football/speach_football.py", "red"])
            os._exit(0) #退出此程序 ,自动也会退出

        elif mincmd==2 or mincmd==7:
            time.sleep(1)
            os.system("python3 ./demos/speech_AI_football/speach_football.py green")
            #subprocess.Popen(['python', "./demos/speech_AI_football/speach_football.py", "green"])
            os._exit(0) #退出此程序 ,自动也会退出

        elif mincmd==3 or mincmd == 8:
            time.sleep(1)
            os.system("python3 ./demos/speech_AI_football/speach_football.py blue")
            #subprocess.Popen(['python', "./demos/speech_AI_football/speach_football.py", "blue"])
            os._exit(0) #退出此程序 ,自动也会退出

        elif mincmd==4 or mincmd==9:
            time.sleep(1)
            os.system("python3 ./demos/speech_AI_football/speach_football.py yellow")
            #subprocess.Popen(['python', "./demos/speech_AI_football/speach_football.py", "yellow"])
            os._exit(0) #退出此程序 ,自动也会退出

        elif mincmd==5 or mincmd == 10: #调用拍照视觉！
            time.sleep(1)
            os.system("python3 ./demos/speech_AI_football/speach_football.py "+act)
            #subprocess.Popen(['python', "./demos/speech_AI_football/speach_football.py", act])
            os._exit(0) #退出此程序 ,自动也会退出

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
        open_AI_play()
        if detect_keyword():
            clear_top()
            start_recording()
            if la == "cn":
                content = test_one()
            else:
                content = rec_wav_music_en()

            if content != "":
                clear_top()
                speech_list = line_break(content)
                print(speech_list)
               
                if la == "en":
                    english_only = ''.join(char for char in speech_list if ord(char) < 128)
                    display_text = english_only
                else:
                    display_text = speech_list
                    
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
                
                lines = len(display_text.split("\n"))  
                tick = 0.3
                if lines > 6:
                    scroll_text_on_lcd(display_text, 10, 111, 6, tick)
                
               
                if not actions_AI(content):
                    continue  

            if content == 0:
               break

        time.sleep(0.1)  
else:
    draw_offline()
    while True:
        time.sleep(0.1)

