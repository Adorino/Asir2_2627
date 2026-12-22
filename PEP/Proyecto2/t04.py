import turtle

t = turtle.Turtle()
t.speed(500)

colores = ["red", "orange", "gold", "green", "blue", "purple"]

def cuadrado(lado):
    for i in range(4):
        t.forward(lado)
        t.right(90)

def triangulo(lado):
    for i in range(3):
        t.forward(lado)
        t.right(120)

def pentagono(lado):
    for i in range(5):
        t.forward(lado)
        t.right(72)

def hexagono(lado):
    for i in range(6):
        t.forward(lado)
        t.right(60)

def ectagono(lado):
    for i in range(7):
        t.forward(lado)
        t.right(52)

def poligono(numerolados, lado):
    angulo = 360 / numerolados
    for i in range(numerolados):
        t.forward(lado)
        t.right(angulo)

for i in range(172):
    t.color(colores[i % len(colores)])
    poligono(4, 100) 
    t.right(2)

#for i in range(172):
#    t.color(colores[i % len(colores)])
#    pentagono(100)
#    t.right(2)

turtle.done()