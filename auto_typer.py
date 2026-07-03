import pyautogui as robot
for x in range(1,10):
    robot.sleep(3)                      #فاصله بین هر پیام
    robot.write('hi',interval=0.1)      #متن و سرعت تایپ 
    robot.press('enter') 