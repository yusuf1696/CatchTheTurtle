import turtle
from random import randint
from PIL import Image

image_file = "assets/lio_scaled.gif"
im = Image.open(image_file).convert("RGBA")
width, height = im.size
mask = [[im.getpixel((x, y))[3] > 0 for y in range(height)] for x in range(width)]

drawing_board = turtle.Screen()
drawing_board.bgcolor("#6b724c")
drawing_board.addshape("assets/lio_scaled.gif")
drawing_board.title("CatchTheTurtle")
drawing_board.setup(width=1200, height=800)
drawing_board.listen()

turtle.tracer(0)
top_panel = turtle.Turtle()
top_panel.hideturtle()
top_panel.speed(0)
top_panel.penup()
top_panel.goto(-600,400)
top_panel.color("sienna")
top_panel.begin_fill()
for i in range(2):
    top_panel.forward(1200)
    top_panel.right(90)
    top_panel.forward(90)
    top_panel.right(90)
top_panel.end_fill()

upper_line = turtle.Turtle()
upper_line.hideturtle()
upper_line.penup()
upper_line.goto(-605,405)
upper_line.pendown()
upper_line.color("papayawhip")
upper_line.pensize(5)
for i in range(2):
    upper_line.forward(1200)
    upper_line.right(90)
    upper_line.forward(800)
    upper_line.right(90)
upper_line.penup()
upper_line.goto(-605,310)
upper_line.pendown()
upper_line.forward(1200)
turtle.update()

FONT = ('Arial', 20, 'normal')

turtle_instance = turtle.Turtle()  #lion
turtle_instance.hideturtle()
turtle_instance.shape("assets/lio_scaled.gif")
turtle_instance.penup()
turtle.update()

score_text = turtle.Turtle() #score
score_text.penup()
score_text.hideturtle()
score_text.color("papayawhip")
score_text.goto(-250,340)

best_score_text = turtle.Turtle() #best score
best_score_text.penup()
best_score_text.hideturtle()
best_score_text.color("papayawhip")
best_score_text.goto(-450,340)

time_text = turtle.Turtle() #time
time_text.hideturtle()
time_text.color("papayawhip")
time_text.penup()
time_text.goto(0, 340)
time_text.write("Time: 30 ",False,"center",font=FONT)

def start_shape():
    start.home()
    start.pendown()
    start.left(180)
    start.forward(60)
    start.left(180)
    start.forward(120)
    start.left(90)
    start.forward(70)
    start.left(90)
    start.forward(120)
    start.left(90)
    start.forward(70)
    start.penup()
    turtle.update()
start = turtle.Turtle()
start.pensize(3)
start.hideturtle()
start.color("papayawhip")
start.penup()
start.goto(0, 0)

def stop_shape():
    stop.penup()
    stop.goto(400, 320)
    stop.pendown()
    for i in range(6):
        stop.forward(40)
        stop.left(60)
    stop.penup()
    stop.goto(420, 354.6)
    stop.hideturtle()
    turtle.update()
stop = turtle.Turtle()
stop.penup()
stop.goto(420, 354.6)
stop.pendown()
stop.color("red","red")
stop.pensize(3)
stop.hideturtle()

start_button = turtle.Turtle()
start_button.hideturtle()
start_button.color("papayawhip")
start_button.penup()
start_button.goto(start.xcor(), start.ycor()+20)

stop_button = turtle.Turtle()
stop_button.hideturtle()
stop_button.color("red")
stop_button.penup()
stop_button.goto(stop.xcor()-31, stop.ycor()-15)

game_started = False
restart_running = False
best_score = 0
score = 0

if not game_started:
    start_button.write("START", align="center", font=FONT)
    score_text.write(f"Score: 0", align="center", font=FONT)
    best_score_text.write("Best: 0", align="center", font=FONT)
    start_shape()
    turtle.update()

def countdown(count):
    global restart_running, score, best_score
    time_text.clear()
    if count > 0 and restart_running:
        time_text.write(f"Time: {count}", align="center", font=FONT)
        turtle.update()
        drawing_board.ontimer(lambda: countdown(count - 1), 1000)
    else:
        restart_running = False
        time_text.write(f"Time: {count}", align="center", font=FONT)
        start_button.write("RESTART", align="center", font=("Arial", 18, "italic"))
        stop_button.clear()
        stop.clear()
        turtle_instance.hideturtle()
        start_shape()
        turtle.update()

def move_turtle():
    global restart_running
    if restart_running:
        turtle_instance.showturtle()
        turtle_instance.goto(randint(-550, 550), randint(-350, 255))
        turtle.update()
        drawing_board.ontimer(lambda: move_turtle(),750 )   #lion's disappearance rate (milliseconds)

def restart(x,y):
    drawing_board._root.configure(cursor="arrow")
    global score, game_started, restart_running
    score_text.clear()
    score = 0
    game_started = True
    restart_running = True
    score_text.write(f"Score: {score}", align="center", font=FONT)
    start_button.clear()
    start.hideturtle()
    start.clear()
    stop_button.write("STOP",font=("Arial",18,"normal"))
    turtle_instance.showturtle()
    stop_shape()
    move_turtle()
    countdown(30)  #game length

def stop_func(x,y):
    global restart_running
    restart_running = False
    turtle_instance.hideturtle()

def is_inside_turtle(x, y, obj):
    left = obj.xcor() +3
    right = obj.xcor() + 124
    top = obj.ycor() + 67
    bottom = obj.ycor() - 5
    return left <= x <= right and bottom <= y <= top

def is_inside_stop(x, y, cx, cy, r=40):
    return (x - cx) ** 2 + (y - cy) ** 2 <= r ** 2

def on_click(x, y):
    global score,best_score, restart_running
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
                if score > best_score:
                    best_score = score
                turtle_instance.hideturtle()
                score_text.clear()
                best_score_text.clear()
                score_text.write(f"Score: {score}", align="center", font=FONT)
                best_score_text.write(f"Best: {best_score}", align="center", font=FONT)
                turtle.update()
    if is_inside_turtle(x, y, start) and not restart_running:
        start.hideturtle()
        start.clear()
        restart_running = True
        restart(x, y)
    elif is_inside_stop(x,y,cx=stop.xcor(),cy=stop.ycor(), r=40) and restart_running:
        stop_func(x,y)

current_cursor = "arrow"
def on_move(x, y):
    global current_cursor
    if is_inside_turtle(x, y, start) and not restart_running and current_cursor == "arrow":
        drawing_board._root.configure(cursor="hand2")
        current_cursor = "hand2"
    elif is_inside_stop(x, y, cx=stop.xcor(), cy=stop.ycor(), r=40) and restart_running and current_cursor == "arrow":
        drawing_board._root.configure(cursor="hand2")
        current_cursor = "hand2"
    elif not is_inside_turtle(x,y,start) and not is_inside_stop(x, y, cx=stop.xcor(), cy=stop.ycor(), r=40) and current_cursor == "hand2":
        drawing_board._root.configure(cursor="arrow")
        current_cursor = "arrow"
drawing_board.getcanvas().bind("<Motion>", lambda e: on_move(e.x - drawing_board.window_width()/2, drawing_board.window_height()/2 - e.y))

drawing_board.onscreenclick(on_click)
drawing_board.mainloop()