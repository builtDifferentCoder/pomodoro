from tkinter import *
import math
# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = "Courier"
WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20
reps=0
timer=None

# ---------------------------- TIMER RESET ------------------------------- # 

# ---------------------------- TIMER MECHANISM ------------------------------- # 

# ---------------------------- COUNTDOWN MECHANISM ------------------------------- # 

# ---------------------------- UI SETUP ------------------------------- #

window=Tk()
window.title("Pomodoro")
window.config(padx=100, pady=50,bg=YELLOW)

label=Label(text="Timer", fg=GREEN, font=(FONT_NAME, 35, "bold"))
label.config(bg=YELLOW)
label.grid(row=0, column=1)


def count_down(count):
    count_minutes=math.floor(count/60)
    count_seconds=math.floor(count%60)
    if count_seconds<10:
        count_seconds=f"0{count_seconds}"
    canvas.itemconfig(timer_text, text=f"{count_minutes}:{count_seconds}")
    if count > 0:
        global timer
        timer=window.after(1000,count_down, count - 1)
    else:
        start_timer()
        marks=""
        for _ in range(math.floor(reps/2)):
            marks+="✅"
        check_marks.config(text=marks)


def  reset_timer():
    global timer
    window.after_cancel(timer)
    canvas.itemconfig(timer_text, text="00:00")
    label.config(text="Timer")
    check_marks.config(text="")
    global reps
    reps=0

def start_timer():
    global reps
    reps += 1
    work_secs=WORK_MIN*60
    short_break_secs=SHORT_BREAK_MIN*60
    long_break_secs=LONG_BREAK_MIN*60
    if reps%8==0:
        count_down(long_break_secs)
        label.config(text="Break",fg=RED)
    elif reps%2==0:
        count_down(short_break_secs)
        label.config(text="Break", fg=PINK)
    else:
        count_down(work_secs)
        label.config(text="Work", fg=GREEN)



tomato=PhotoImage(file="tomato.png")
canvas=Canvas(width=200,height=224,bg=YELLOW,highlightthickness=0)
canvas.create_image(100,112,image=tomato)
timer_text=canvas.create_text(100,130,text="00:00",fill="white",
                              font=(FONT_NAME, 35, "bold"))
canvas.grid(row=1,column=1)

button_start=Button(text="Start",command=start_timer)
button_start.config(bg=GREEN,padx=10,highlightthickness=0,activebackground=GREEN)
button_start.grid(row=2,column=0)

button_reset=Button(text="Reset")
button_reset.config(bg=GREEN,padx=10,highlightthickness=0,
                    activebackground=GREEN,command=reset_timer)
button_reset.grid(row=2,column=2)

check_marks=Label(text="",fg=GREEN,bg=YELLOW,font=FONT_NAME)
check_marks.grid(row=3,column=1)

window.mainloop()