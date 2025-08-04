from tkinter import *
import math
from PIL import Image, ImageTk

# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = "Courier"
WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20
reps =0
timer = None
# ---------------------------- TIMER RESET ------------------------------- #
def reset_timer():
    window.after_cancel(timer)
    canvas.itemconfig(timer_text, text= "00:00")
    my_label.config(text="Timer", fg=GREEN)
    green_tick.config(text = "",fg=GREEN)
    canvas.itemconfig(canvas_image, image=tomatao_img)
    global reps
    reps = 0

# ---------------------------- TIMER MECHANISM ------------------------------- #
def start_timer():
    global reps
    reps += 1
    work_sec = WORK_MIN *60
    short_break_sec = SHORT_BREAK_MIN *60
    long_break_sec = LONG_BREAK_MIN *60
    if reps % 8 == 0:
        count_down(long_break_sec)
        my_label.config(text="Long break", fg=GREEN, bg=YELLOW)
        canvas.itemconfig(canvas_image, image=mountain_img)
    elif reps % 2 ==0:
        count_down(short_break_sec)
        my_label.config(text="Break", fg=PINK, bg=YELLOW)
        canvas.itemconfig(canvas_image,image=coffee_img)
    else:
        count_down(work_sec)
        my_label.config(text = "Work", fg= RED,bg=YELLOW)
        canvas.itemconfig(canvas_image, image=tomatao_img)




# ---------------------------- COUNTDOWN MECHANISM ------------------------------- #
def count_down(count):

    count_min = math.floor(count/60)
    count_sec = count % 60
    if count_sec == 0 :
        count_sec = "00"

    elif count_sec < 10:

        count_sec = f"0{count_sec}"

    canvas.itemconfig(timer_text, text= f"{count_min}:{count_sec}")

    if count>0:
        global timer

        timer = window.after(1000, count_down, count-1)
    else:
        start_timer()
        mark = ""
        for _ in range(math.floor(reps/2)):
            mark += "✅"
            green_tick.config(text = mark,fg=GREEN)

# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("Pomodoro")
window.config(padx=100,pady=50,bg=YELLOW)

my_label = Label(text="Timer", font=(FONT_NAME, 38, "bold"), fg=GREEN,bg=YELLOW)
my_label.grid(column=2, row=1)


canvas = Canvas(width=200,height=224,bg=YELLOW, highlightthickness=0)
tomatao_img = PhotoImage(file="tomato.png")
coffee = Image.open("coffee.png")
coffee_resized = coffee.resize((180,200))
coffee_img= ImageTk.PhotoImage(coffee_resized)
canvas_image = canvas.create_image(100,112,image=tomatao_img)
mountain = Image.open("Mountain.png")
mountain_resized = mountain.resize((180,200))
mountain_img= ImageTk.PhotoImage(mountain_resized)
timer_text = canvas.create_text(100,130,text="00:00",fill= "white", font=(FONT_NAME,35,"bold"))
canvas.grid(column=2,row= 3)

green_tick = Label(text = "",fg=GREEN)
green_tick.grid(column=2,row=5)

button = Button(text="Start", highlightthickness=0, command=start_timer)
button.grid(column=1,row=4)

button2 = Button(text="Reset", highlightthickness=0, command = reset_timer)
button2.grid(column=4,row=4)



window.mainloop()