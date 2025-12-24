import subprocess
import pyperclip
import pygetwindow as gw
import time
import pyautogui

gp_path = r"C:\Program Files\Palo Alto Networks\GlobalProtect\PanGPA.exe"
subprocess.Popen(gp_path)# 啟動 GlobalProtect 

login_vpn="vpn.ntut.edu.tw"
login_account="yourstudientid"
login_password="Yourpassword"

time.sleep(1)
for _ in range(2):
    try:
        win = gw.getWindowsWithTitle('GlobalProtect')[0] 
        win.activate()
        time.sleep(0.1)
    except:
        print("找不到 GlobalProtect 視窗")
    try:
        winL0=pyautogui.locateCenterOnScreen("alreadylogin.png",confidence=0.8)
        if winL0:
            print ("successed login vpn")
            break
    except pyautogui.ImageNotFoundException:
        print ("start login")

    try:
        winL0=pyautogui.locateCenterOnScreen("neverinput.png",confidence=0.6)
        if (winL0):
            pyautogui.hotkey("ctrl"+"a")
            pyperclip.copy(login_vpn)
            pyautogui.hotkey('ctrl', 'v')
            pyautogui.press("enter")
            time.sleep(0.1)
    except pyautogui.ImageNotFoundException:
        print("alread_input_vpn_web")

    try:
        winL1=pyautogui.locateCenterOnScreen("loginstate.png",confidence=0.8)
        if (winL1):
            pyperclip.copy(login_account)
            pyautogui.hotkey('ctrl', 'v')
            pyautogui.press("tab")
            pyperclip.copy(login_password)
            pyautogui.hotkey('ctrl', 'v')
            pyautogui.press("enter")
    except pyautogui.ImageNotFoundException:
        print("login_fail")