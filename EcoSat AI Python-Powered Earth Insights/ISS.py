import ISS_Info
import turtle
import time
import os

# الحصول على مسار مجلد البرنامج وتغيير مجلد العمل إليه
script_dir = os.path.dirname(os.path.abspath(__file__))
os.chdir(script_dir)

screen = turtle.Screen()
screen.setup(720,360)
screen.setworldcoordinates(-180,-90,180,90)
screen.bgpic("world.png")
screen.register_shape("iss.gif")

iss = turtle.Turtle()
iss.shape("iss.gif")
iss.penup()

while True:
    location = ISS_Info.iss_current_loc()
    lat = location['iss_position']['latitude']
    lon = location['iss_position']['longitude']
    print("Position: \n latitude {}, longitude {}".format(lat, lon))
    iss.goto(float(lon), float(lat))
    time.sleep(5)
