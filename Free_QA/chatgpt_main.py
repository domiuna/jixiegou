import os,sys,time,threading,requests
from audio import start_recording, detect_keyword
from language_recognize import test_one

from xinghou_UltraAPI import *
from xinghou_tts import *

current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
sys.path.append(parent_dir)



from uiutils import (
    clear_top,lcd_draw_string, display, splash, 
    line_break, scroll_text_on_lcd, draw_offline, draw, lcd_rect,
    font2, Button, get_font,la,font3,font1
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

from Free_API_en import FreeGPT_en
from speak_iat_en import rec_wav_music_en
from tts_en import Xinghou_speaktts_en

splash_theme_color = (15,21,46)
font2 = get_font(16)
button=Button()


def button_listener():
    while True:
        if button.press_b():
            print("Button B pressed, exiting...")
            #停止播放
            os.system("sudo pkill mplayer") 
            os._exit(0) 
        time.sleep(0.1)


#Start button listening thread
button_thread = threading.Thread(target=button_listener)
button_thread.daemon = True  
button_thread.start()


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
    clear_top()
    display.ShowImage(splash)
    while True:
        if detect_keyword():
            time.sleep(.3)
            os.system("sudo pkill mplayer") 
            start_recording()
            
            if la == 'cn':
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
                    
                draw.rectangle([(0, 111), (320, 240)], fill=splash_theme_color)    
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
                
                #big model
                sctext = "正在识别" if la == 'cn' else "Identifying"
                lcd_draw_string(draw, 30, 40, sctext, color=(0, 255, 255), scale=font2, mono_space=False)
                display.ShowImage(splash)
                
                if la == 'cn':
                    re = Ultra_gpt(content)
                else:
                    print("*******************")
                    re = FreeGPT_en(content)
                re_e = line_break(re)
                print(re_e)
                re_text = re_e

                lcd_rect(0,40,320,290,splash_theme_color,-1)
                draw.rectangle((20,30,300,80), splash_theme_color, 'white',width=3)

                ananan = "正在回答" if la == 'cn' else "Answering now"
                lcd_draw_string(draw,35,40, ananan, color=(255,0,0), scale=font3, mono_space=False)


                lcd_draw_string(
                draw,
                10,
                111,
                re_text, 
                color=(255, 255, 255),
                scale=font2,
                mono_space=False,
                )
                display.ShowImage(splash)

                relines = len(re_text.split("\n"))  
                tick = 0.3
                if relines > 6:
                    scroll_text_on_lcd(re_text, 10, 111, 6, tick)
                try:
                    if la == 'cn':
                        Xinghou_speaktts(re)#播放音频
                    else:
                        Xinghou_speaktts_en(re) #识别英文的
                except:
                    pass
            if content == 0:
               break

        time.sleep(0.1)  
else:
    draw_offline()
    while True:
        time.sleep(0.1)

