# import opencv
import cv2
# import hyperlpr3
import hyperlpr3 as lpr3
from PIL import Image,ImageDraw,ImageFont
import time
import numpy as np
from picamera2 import Picamera2

from uiutils import Button, dog, display

# Instantiate object
# 中文字体加载 Chinese font loading
font_ch = ImageFont.truetype("/home/pi/model/platech.ttf", 20, 0)
# 实例化识别对象 Instantiate the recognition object
catcher = lpr3.LicensePlateCatcher()#DETECT_LEVEL_HIGH640*640


button = Button()
dog.reset()#恢复站立


# 在图像上绘制车牌框及文字 Draw the license plate frame and text on the image
def draw_plate_on_image(img, box, text, font):
    x1, y1, x2, y2 = box
    cv2.rectangle(img, (x1, y1), (x2, y2), (225, 32, 39), 2, cv2.LINE_AA)
    cv2.rectangle(img, (x1, y1 - 20), (x2, y1), (225, 32, 39), -1)
    data = Image.fromarray(img)
    draw = ImageDraw.Draw(data)
    draw.text((x1 + 1, y1 - 18), text, (255, 255, 255), font=font)
    res = np.asarray(data)
    return res

try:
    picam2 = Picamera2()
    picam2.configure(
        picam2.create_preview_configuration(main={"format": "RGB888", "size": (320, 240)})
    )
    picam2.start()
    pTime, cTime = 0, 0

    while True:
        frame = picam2.capture_array() 

        # 执行识别算法
        results = catcher(frame)

        # 计算帧率
        cTime = time.time()
        fps = 1 / (cTime - pTime)
        pTime = cTime
        text = "FPS : " + str(int(fps))
        cv2.putText(frame, f"FPS: {fps:.1f}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)
        # 初始化图像变量 Initialize image variables
        image = frame.copy()  # 使用原始帧作为默认图像 Use original frame as default image
        for code, confidence, type_idx, box in results:
                text = f"{code} - {confidence:.2f}"
                image = draw_plate_on_image(frame, box, text, font=font_ch)
        
        if results and len(results) > 0:
            code, confidence, _, _ = results[0]
            carcher_str = f'carcher : {code}'
            confidence_str = f'confidence: {confidence:.2f}'

        # cv2.imshow("image",image)

        #显示在小车的lcd屏幕上
        b,g,r = cv2.split(image)
        img = cv2.merge((r,g,b))
        imgok = Image.fromarray(img)
        display.ShowImage(imgok)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
        if button.press_b():
            break

except:
    picam2.stop()
    picam2.close()
