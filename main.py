import turtle as turtle
import random

print("Welcome to your drawing app! Select a shape you want to draw. After typing the number and hitting enter, go to the result tab!")

turtle.penup()
turtle.left(90)
turtle.forward(250)
turtle.left(90)
turtle.forward(300)
turtle.pendown()

turtle.write("Drawing App!", font=("Arial", 16, "normal"))

turtle.penup()
turtle.left(90)
turtle.forward(50)
turtle.pendown()

turtle.write("To draw a shape, go to the Console tab and choose an option!", font=("Arial", 16, "normal"))

turtle.penup()
turtle.forward(150)
turtle.left(90)
turtle.forward(150)
turtle.pendown()

def star():
  for i in range(0,5):
    turtle.forward(110)
    turtle.right(216)
  turtle.done()

def square():
  for i in range(4):
    turtle.forward(100)
    turtle.right(90)
  turtle.done()

def hexagon():
  for i in range(0,6):
    turtle.forward(100)
    turtle.right(60)
  turtle.done()

def rectangle():
  for i in range(2):
    turtle.forward(100)
    turtle.right(90)
    turtle.forward(50)
    turtle.right(90)
  turtle.done()

selection = input("1. Star\n2. Square\n3. Hexagon\n4. Rectangle\nSelect a number: ")
if selection == "1":
  print("Excellent choice! Go to the result tab to see your creation.")
  star()
elif selection == "2":
  print("Excellent choice! Go to the result tab to see your creation.")
  square()
elif selection == "3":
  print("Excellent choice! Go to the result tab to see your creation.")
  hexagon()
elif selection == "4":
  print("Excellent choice! Go to the result tab to see your creation.")
  rectangle()