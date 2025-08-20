import turtle
from random import randint
import math
from PIL import Image

image_file = "lio_scaled.gif"
im = Image.open(image_file).convert("RGBA")
width, height = im.size
mask = [[im.getpixel((x, y))[3] > 0 for y in range(height)] for x in range(width)]

drawing_board = turtle.Screen()
drawing_board.bgcolor("dark blue")
drawing_board.addshape("lio_scaled.gif")
drawing_board.title("CatchTheTurtle")
drawing_board.setup(width=1200, height=800)
drawing_board.listen()

turtle.tracer(0)
turtle_instance = turtle.Turtle()
turtle_instance.hideturtle()
turtle_instance.color("yellow")
turtle_instance.shape("lio_scaled.gif")
turtle_instance.penup()
turtle.update()
turtle.tracer(0)

FONT = ('Arial', 20, 'normal')

text3 = turtle.Turtle()
text3.penup()
text3.hideturtle()     #score
text3.color("yellow")            
text3.goto(-350,340)

time1 = turtle.Turtle()
time1.hideturtle()
time1.color("yellow")    #time
time1.penup()
time1.goto(0, 340)
time1.write("Time: 30 ",False,"center",("Yellow",20,"normal"))

def start1_pect():
    start1.home()
    start1.pendown()
    start1.left(180)
    start1.forward(60)
    start1.left(180)
    start1.forward(120)
    start1.left(90)
    start1.forward(70)
    start1.left(90)
    start1.forward(120)
    start1.left(90)
    start1.forward(70)
    start1.penup()
    turtle.update()
start1 = turtle.Turtle()
start1.pensize(3)
start1.hideturtle()
start1.color("yellow")
start1.penup()
start1.goto(0, 0)

def start2_pect():
    start2.penup()
    start2.goto(400, 320)
    start2.pendown()
    for i in range(6):
        start2.forward(40)
        start2.left(60)
    start2.penup()
    start2.goto(420, 354.6)
    start2.hideturtle()
    turtle.update()
start2 = turtle.Turtle()
start2.penup()
start2.goto(420, 354.6)
start2.pendown()
start2.color("red","red")
start2.pensize(3)
start2.hideturtle()

label = turtle.Turtle()
label.hideturtle()
label.color("yellow")
label.penup()
label.goto(start1.xcor(), start1.ycor()+20)

label1 = turtle.Turtle()
label1.hideturtle()
label1.color("red","red")
label1.penup()
label1.goto(start2.xcor()-31, start2.ycor()-15)

line1 = turtle.Turtle()
line1.hideturtle()
line1.penup()
line1.goto(-605,310)
line1.pendown()
line1.color("yellow")
line1.pensize(3)
line1.forward(1210)

game_started = False
restart_running = False

def countdown(count):
    global restart_running
    time1.clear()
    if count > 0 and restart_running:
        time1.write(f"Time: {count}", align="center", font=FONT)
        turtle.update()
        drawing_board.ontimer(lambda: countdown(count - 1), 1000)
    else:
        restart_running = False
        time1.write(f"Time: {count}", align="center", font=FONT)
        label.write("RESTART", align="center", font=("Arial", 18, "italic"))
        label1.clear()
        start2.clear()
        turtle_instance.hideturtle()
        start1_pect()
        turtle.update()

def move_turtle():
    global restart_running
    if restart_running:
        turtle_instance.showturtle()
        turtle_instance.goto(randint(-550, 550), randint(-350, 255))
        turtle.update()
        drawing_board.ontimer(lambda: move_turtle(),750 )

def restart(x,y):
    drawing_board._root.configure(cursor="arrow")
    global score, game_started, restart_running
    text3.clear()
    score = 0
    game_started = True
    restart_running = True
    text3.write(f"Score: {score}", align="center", font=FONT)
    label.clear()
    start1.hideturtle()
    start1.clear()
    label1.write("STOP",font=("Arial",18,"normal"))
    turtle_instance.showturtle()
    start2_pect()
    move_turtle()
    countdown(30)

def stop(x,y):
    global restart_running
    restart_running = False
    turtle_instance.hideturtle()

if not game_started:
    label.write("START", align="center", font=FONT)
    text3.write(f"Score: 0", align="center", font=FONT)
    start1_pect()
    turtle.update()

def is_inside(x, y, obj):
    left = obj.xcor() +3
    right = obj.xcor() + 124
    top = obj.ycor() + 67
    bottom = obj.ycor() - 5
    return left <= x <= right and bottom <= y <= top
def is_inside1(x, y, cx, cy, r=40):
    return math.sqrt((x - cx)**2 + (y - cy)**2 )<= r
score = 0
def on_click(x, y):
    global score, restart_running
    if restart_running and turtle_instance.isvisible():
        t_x = turtle_instance.xcor() - width/2
        t_y = turtle_instance.ycor() - height/2
        px = int(x - t_x)
        py = int(height - (y - t_y))
        if 0 <= px < width and 0 <= py < height:
            if any(
                    0 <= px + dx < width and 0 <= py + dy < height and mask[px + dx][py + dy]
                    for dx in range(-1, 2)
                    for dy in range(-5, 4)):
                score +=1
                turtle_instance.hideturtle()
                text3.clear()
                text3.write(f"Score: {score}", align="center", font=FONT)
                turtle.update()
    if is_inside(x, y, start1) and not restart_running:
        start1.hideturtle()
        start1.clear()
        restart_running = True
        restart(x, y)
    elif is_inside1(x,y,cx=start2.xcor(),cy=start2.ycor(), r=40) and restart_running:
        stop(x,y)

def on_move(x, y):
    if is_inside(x, y, start1) and not restart_running:
        drawing_board._root.configure(cursor="hand2")
    elif is_inside1(x, y, cx=start2.xcor(), cy=start2.ycor(), r=40) and restart_running:
        drawing_board._root.configure(cursor="hand2")
    else:
        drawing_board._root.configure(cursor="arrow")
drawing_board.getcanvas().bind("<Motion>", lambda e: on_move(e.x - drawing_board.window_width()/2, drawing_board.window_height()/2 - e.y))

drawing_board.onscreenclick(on_click)
drawing_board.mainloop()