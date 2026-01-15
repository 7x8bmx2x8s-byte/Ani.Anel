import math
from turtle import *

def hearta(k):
    return 15 * math.sin(k) ** 3

def heartb(k):
    return 12 * math.cos(k) - 5 * math.cos(2 * k) - 2 * math.cos(3 * k) - math.cos(4 * k)

speed(90000)
bgcolor("black")
hideturtle()

# Escribe el texto arriba del corazón
penup()
goto(0, 300)
color("#ff0080")
write("Todos los días reafirmo que quiero estar contigo. ❤️", align="center", font=("Times New Roman", 24, "bold"))

# Dibuja el corazón
for i in range(60000):
    goto(hearta(i)*20, heartb(i)*20)  #Comienza en el primer punto del corazón
    pendown()
    for j in range(2):
        color("red")
    goto(0, 0)
done()


