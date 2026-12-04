# Turtle Cheatsheet

Docs: https://docs.python.org/3/library/turtle.html

```python
import turtle
t = turtle.Turtle()
# ... draw ...
turtle.done()   # last line
```

## Moving
```python
t.forward(100)   t.backward(50)      # fd / bk
t.left(90)       t.right(45)         # lt / rt, in degrees
t.goto(x, y)     t.setx(x)   t.sety(y)
t.setheading(90) # 0 east, 90 north, 180 west, 270 south
t.home()         # back to (0, 0)
```

## Position
```python
t.pos()   t.xcor()   t.ycor()   t.heading()   t.distance(x, y)
```

## Pen
```python
t.penup()   t.pendown()      # pu / pd: move without / with drawing
t.pensize(3)
t.speed(0)                   # 1 slow … 10 fast, 0 fastest
t.pencolor("red")   t.fillcolor("yellow")   t.color("red", "yellow")
```

## Shapes
```python
t.circle(50)            # radius
t.circle(50, 180)       # arc
t.dot(20, "red")
t.begin_fill()  ...  t.end_fill()
t.write("Hi", align="center", font=("Arial", 16, "bold"))
```

## Turtle & screen
```python
t.shape("turtle")   # arrow, circle, square, triangle, classic
t.hideturtle()   t.showturtle()
t.clear()   t.reset()

screen = turtle.Screen()
screen.bgcolor("black")
screen.setup(800, 600)
```

## Input & events
```python
turtle.textinput("Title", "Question?")   # str
turtle.numinput("Title", "Number?")      # float

screen.onkey(func, "Up")       # tick "Interactive" in the viewer
screen.onclick(func)           # func(x, y)
screen.listen()
screen.ontimer(func, 100)      # ms
```
