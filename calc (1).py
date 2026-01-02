from turtle import *

penup()
speed(0)
goto(-300, 300)
pendown()
#to make screen for numbers
forward(600)
right(90)
forward(60)
right(90)
forward(600)
right(90)
forward(60)
color("white")
hideturtle()
penup()
label = Turtle()
label.speed(0)
label.hideturtle()
label.penup()
label.color("white")

#to make buttons for numbers
o_bracket = Turtle()
o_bracket.speed(0)
o_bracket.shape("square")
o_bracket.penup()
o_bracket.goto(-300, 150)
o_bracket.shapesize(stretch_wid=5, stretch_len=5)

zero = Turtle()
zero.speed(0)
zero.shape("square")
zero.penup()
zero.goto(-150, 150)
zero.shapesize(stretch_wid=5, stretch_len=5)

c_bracket = Turtle()
c_bracket.speed(0)
c_bracket.shape("square")
c_bracket.penup()
c_bracket.goto(0, 150)
c_bracket.shapesize(stretch_wid=5, stretch_len=5)

one = Turtle()
one.speed(0)
one.shape("square")
one.penup()
one.goto(-300, 0)
one.shapesize(stretch_wid=5, stretch_len=5)

two = Turtle()
two.speed(0)
two.shape("square")
two.penup()
two.goto(-150, 0)
two.shapesize(stretch_wid=5, stretch_len=5)

three = Turtle()
three.speed(0)
three.shape("square")
three.penup()
three.goto(0, 0)
three.shapesize(stretch_wid=5, stretch_len=5)

four = Turtle()
four.speed(0)
four.shape("square")
four.penup()
four.goto(-300, -150)
four.shapesize(stretch_wid=5, stretch_len=5)

five = Turtle()
five.speed(0)
five.shape("square")
five.penup()
five.goto(-150, -150)
five.shapesize(stretch_wid=5, stretch_len=5)

six = Turtle()
six.speed(0)
six.shape("square")
six.penup()
six.goto(0, -150)
six.shapesize(stretch_wid=5, stretch_len=5)

seven = Turtle()
seven.speed(0)
seven.shape("square")
seven.penup()
seven.goto(-300, -300)
seven.shapesize(stretch_wid=5, stretch_len=5)

eight = Turtle()
eight.speed(0)
eight.shape("square")
eight.penup()
eight.goto(-150, -300)
eight.shapesize(stretch_wid=5, stretch_len=5)

nine = Turtle()
nine.speed(0)
nine.shape("square")
nine.penup()
nine.goto(0, -300)
nine.shapesize(stretch_wid=5, stretch_len=5)

#buttons for 4 operations
add = Turtle()
add.speed(0)
add.shape("square")
add.penup()
add.goto(200, 0)
add.shapesize(stretch_wid=5, stretch_len=5)

minus = Turtle()
minus.speed(0)
minus.shape("square")
minus.penup()
minus.goto(350, 0)
minus.shapesize(stretch_wid=5, stretch_len=5)

multiply = Turtle()
multiply.speed(0)
multiply.shape("square")
multiply.penup()
multiply.goto(200, -150)
multiply.shapesize(stretch_wid=5, stretch_len=5)

divide = Turtle()
divide.speed(0)
divide.shape("square")
divide.penup()
divide.goto(350, -150)
divide.shapesize(stretch_wid=5, stretch_len=5)

enter = Turtle()
enter.speed(0)
enter.shape("square")
enter.penup()
enter.goto(200,-300)
enter.shapesize(stretch_wid=5, stretch_len=10)

delete = Turtle()
delete.speed(0)
delete.shape("square")
delete.penup()
delete.goto(200,150)
delete.shapesize(stretch_wid=5, stretch_len=10)

calculation = ""
raw_calc = ""
total = 0
char_limit = 28#how many characters can be listen in screen
text = Turtle()
text.penup()
text.speed(0)
text.color("black")
text.goto(-280, 250)
text.hideturtle()
#functions to add numbers & brackets
def o_br(x, y):
    global calculation, raw_calc
    label.goto(-297, 130)
    label.write("(", align="center", font=("Courier", 25, "bold"))
    calculation += "("
    text.write(calculation, align="left", font=("Courier", 25, "bold"))
    raw_calc += "("

def zero0(x, y):
    global calculation, raw_calc
    label.goto(-147, 130)
    label.write("0", align="center", font=("Courier", 25, "bold"))
    calculation += "0"
    text.write(calculation, align="left", font=("Courier", 25, "bold"))
    raw_calc += "0"

def c_br(x, y):
    global calculation, raw_calc
    label.goto(3, 130)
    label.write(")", align="center", font=("Courier", 25, "bold"))
    calculation += ")"
    text.write(calculation, align="left", font=("Courier", 25, "bold"))
    raw_calc += ")"
    
def one1(x, y):
    global calculation, raw_calc
    label.goto(-297, -20)
    label.write("1", align="center", font=("Courier", 25, "bold"))
    calculation += "1"
    text.write(calculation, align="left", font=("Courier", 25, "bold"))
    raw_calc += "1"

def two2(x, y):
    global calculation, raw_calc
    label.goto(-147, -20)
    label.write("2", align="center", font=("Courier", 25, "bold"))
    calculation += "2"
    text.write(calculation, align="left", font=("Courier", 25, "bold"))
    raw_calc += "2"

def three3(x, y):
    global calculation, raw_calc
    label.goto(3, -20)
    label.write("3", align="center", font=("Courier", 25, "bold"))
    calculation += "3"
    text.write(calculation, align="left", font=("Courier", 25, "bold"))
    raw_calc += "3"

def four4(x, y):
    global calculation, raw_calc
    label.goto(-297, -170)
    label.write("4", align="center", font=("Courier", 25, "bold"))
    calculation += "4"
    text.write(calculation, align="left", font=("Courier", 25, "bold"))
    raw_calc += "4"

def five5(x, y):
    global calculation, raw_calc
    label.goto(-147, -170)
    label.write("5", align="center", font=("Courier", 25, "bold"))
    calculation += "5"
    text.write(calculation, align="left", font=("Courier", 25, "bold"))
    raw_calc += "5"

def six6(x, y):
    global calculation, raw_calc
    label.goto(3, -170)
    label.write("6", align="center", font=("Courier", 25, "bold"))
    calculation += "6"
    text.write(calculation, align="left", font=("Courier", 25, "bold"))
    raw_calc += "6"

def seven7(x, y):
    global calculation, raw_calc
    label.goto(-297, -320)
    label.write("7", align="center", font=("Courier", 25, "bold"))
    calculation += "7"
    text.write(calculation, align="left", font=("Courier", 25, "bold"))
    raw_calc += "7"

def eight8(x, y):
    global calculation, raw_calc
    label.goto(-147, -320)
    label.write("8", align="center", font=("Courier", 25, "bold"))
    calculation += "8"
    text.write(calculation, align="left", font=("Courier", 25, "bold"))
    raw_calc += "8"

def nine9(x, y):
    global calculation, raw_calc
    label.goto(3, -320)
    label.write("9", align="center", font=("Courier", 25, "bold"))
    calculation += "9"
    text.write(calculation, align="left", font=("Courier", 25, "bold"))
    raw_calc += "9"

def add_func(x, y):
    global calculation, raw_calc
    label.goto(203, -20)
    label.write("+", align="center", font=("Courier", 25, "bold"))
    calculation += "+"
    text.write(calculation, align="left", font=("Courier", 25, "bold"))
    raw_calc += "+"

def minus_func(x, y):
    global calculation, raw_calc
    label.goto(353, -20)
    label.write("-", align="center", font=("Courier", 25, "bold"))
    calculation += "-"
    text.write(calculation, align="left", font=("Courier", 25, "bold"))
    raw_calc += "-"

def multiply_func(x, y):
    global calculation, raw_calc
    label.goto(203, -170)
    label.write("x", align="center", font=("Courier", 25, "bold"))
    calculation += "x"
    text.write(calculation, align="left", font=("Courier", 25, "bold"))
    raw_calc += "*"

def divide_func(x, y):
    global calculation, raw_calc
    label.goto(353, -170)
    label.write(str(chr(247)), align="center", font=("Courier", 25, "bold"))
    calculation += str(chr(247))
    text.write(calculation, align="left", font=("Courier", 25, "bold"))
    raw_calc += "/"

def enter_func(x, y):
    global calculation, raw_calc, total
    label.goto(203, -320)
    label.write("Enter", align="center", font=("Courier", 25, "bold"))
    try:
        text.clear()
        total += eval(raw_calc)
        text.write(str(total), align="left", font=("Courier", 25, "bold"))
        calculation = ""
        raw_calc = ""
        total = 0
    except:
        text.clear()
        calculation = ""
        raw_calc=""
        total=0

def back(x, y):
    global calculation, raw_calc
    label.goto(203, 130)
    label.write("Back", align="center", font=("Courier", 25, "bold"))
    calculation = calculation[:-1]
    raw_calc = raw_calc[:-1]
    text.clear()
    text.write(calculation, align="left", font=("Courier", 25, "bold"))




#keybinds for buttons
one.onclick(one1)
two.onclick(two2)
three.onclick(three3)
four.onclick(four4)
five.onclick(five5)
six.onclick(six6)
seven.onclick(seven7)
eight.onclick(eight8)
nine.onclick(nine9)
zero.onclick(zero0)
o_bracket.onclick(o_br)
c_bracket.onclick(c_br)
add.onclick(add_func)
minus.onclick(minus_func)
multiply.onclick(multiply_func)
divide.onclick(divide_func)
enter.onclick(enter_func)
delete.onclick(back)

#creates text on buttons
label.goto(-297, 130)
label.write("(", align="center", font=("Courier", 25, "bold"))
label.goto(-147, 130)
label.write("0", align="center", font=("Courier", 25, "bold"))
label.goto(3, 130)
label.write(")", align="center", font=("Courier", 25, "bold"))
label.goto(-297, -20)
label.write("1", align="center", font=("Courier", 25, "bold"))
label.goto(-147, -20)
label.write("2", align="center", font=("Courier", 25, "bold"))
label.goto(3, -20)
label.write("3", align="center", font=("Courier", 25, "bold"))
label.goto(-297, -170)
label.write("4", align="center", font=("Courier", 25, "bold"))
label.goto(-147, -170)
label.write("5", align="center", font=("Courier", 25, "bold"))
label.goto(3, -170)
label.write("6", align="center", font=("Courier", 25, "bold"))
label.goto(-297, -320)
label.write("7", align="center", font=("Courier", 25, "bold"))
label.goto(-147, -320)
label.write("8", align="center", font=("Courier", 25, "bold"))
label.goto(3, -320)
label.write("9", align="center", font=("Courier", 25, "bold"))
label.goto(203, -20)
label.write("+", align="center", font=("Courier", 25, "bold"))
label.goto(353, -20)
label.write("-", align="center", font=("Courier", 25, "bold"))
label.goto(203, -170)
label.write("x", align="center", font=("Courier", 25, "bold"))
label.goto(353, -170)
label.write(str(chr(247)), align="center", font=("Courier", 25, "bold"))
label.goto(203, -320)
label.write("Enter", align="center", font=("Courier", 25, "bold"))
label.goto(203, 130)
label.write("Back", align="center", font=("Courier", 25, "bold"))
mainloop()






