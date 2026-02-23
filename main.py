#####################################################
# Raspberry Pi Pico 用 hidエミュレータ
# ボタンでキーボードのキーを送信
# main.py にすると本体だけで動く
#####################################################
import board
import time
import usb_hid
from digitalio import DigitalInOut, Pull, Direction
from adafruit_hid.keyboard import Keyboard
from adafruit_hid.keycode import Keycode

#####################################################
# Keyboard
#####################################################
kbd = Keyboard(usb_hid.devices)



#####################################################
# BUTTON（GP11,GP20)
#####################################################
#
tact = DigitalInOut(board.GP11)
tact.direction=Direction.INPUT
#
tact.pull=Pull.UP

tact2 = DigitalInOut(board.GP20)
tact2.direction=Direction.INPUT
#
tact2.pull=Pull.UP

#####################################################
# main
#####################################################

while True:
    # 
    if not tact.value==1:  


        kbd.send(Keycode.LEFT_ARROW,Keycode.LEFT_SHIFT,Keycode.GUI)
        time.sleep(0.2)

    if not tact2.value==1:
        
        kbd.send(Keycode.RIGHT_ARROW,Keycode.LEFT_SHIFT,Keycode.GUI)
        time.sleep(0.2)
    
    time.sleep(0.1)
