from dog_UltraAPI import Ultra_gpt #中文版
from dog_API_en import dogGPT_Image_en #英文版

from dog_tts import Dog_speaktts #音频合成

import time

from uiutils import (
    clear_top,lcd_draw_string, display, splash, 
    line_break, scroll_text_on_lcd, draw_offline, draw, 
    font2, Button, get_font,la
)

splash_theme_color = (15, 21, 46)

def QA_Contect(str = "今天的天气如何"):
    re = Ultra_gpt(str)
    print("A:"+re)
    
    draw.rectangle([(0, 111), (320, 240)], fill=splash_theme_color)    
    re_e = line_break(re)
    re_text = re_e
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
        
        
    time.sleep(3)
    Dog_speaktts(re)
    
    
    
def QA_Contect_en(str = "who are you"):
    re = dogGPT_Image_en(str+"English reply")
    print("A:"+re)
    re_e = line_break(re)
    re_text = re_e
    
    draw.rectangle([(0, 111), (320, 240)], fill=splash_theme_color)    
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
        
    time.sleep(3)
    Dog_speaktts(re)
    