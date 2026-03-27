import time
import pyautogui

time.sleep(5)
fazer = "S"

if fazer == "S":
    print(pyautogui.position())
else:
    pyautogui.scroll(-1000)