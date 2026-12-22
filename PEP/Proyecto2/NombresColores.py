
import turtle

# Nombre completo en mayúsculas
nombre = "ADRIAN MOLINA"

# Lista de colores
colores = ["red", "orange", "gold", "green", "blue", "purple"]

# Posición inicial
turtle.penup()
turtle.goto(-350, 50)
turtle.pendown()

# Recorremos el nombre letra a letra
for i, letra in enumerate(nombre):

    if letra == " ":
        turtle.penup()
        turtle.forward(20)
        turtle.pendown()

    else:
        # Elegimos el color
        turtle.color(colores[i % len(colores)])

        # Dibujamos el cuadrado
        turtle.begin_fill()
        for lado in range(4):
            turtle.forward(30)
            turtle.right(90)
        turtle.end_fill()

        # Escribimos la letra
        turtle.penup()
        turtle.goto(turtle.xcor() + 5, turtle.ycor() - 23)
        turtle.color("black")
        turtle.write(letra, font=("Arial", 18, "bold"))

        # Nos colocamos para la siguiente letra
        turtle.goto(turtle.xcor() + 25, turtle.ycor() + 23)
        turtle.pendown()

turtle.done()
