import customtkinter as ctk
import math

# ---------- WINDOW ----------
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("NEON SCIENTIFIC CALCULATOR")
app.geometry("1200x750")
app.minsize(900,600)

# ---------- COLORS ----------
BG = "#0D1117"
BTN = "#161B22"
HOVER = "#00F5FF"
TEXT = "#00FFD1"

app.configure(fg_color=BG)

# ---------- DISPLAY ----------
expression = ""

display = ctk.CTkEntry(
    app,
    font=("Consolas",30,"bold"),
    height=70,
    justify="right",
    text_color=TEXT,
    border_color=HOVER,
    border_width=2
)
display.pack(fill="x", padx=20, pady=20)

# ---------- FUNCTIONS ----------
def click(value):
    global expression
    expression += str(value)
    display.delete(0,"end")
    display.insert(0, expression)

def clear():
    global expression
    expression = ""
    display.delete(0,"end")

def backspace():
    global expression
    expression = expression[:-1]
    display.delete(0,"end")
    display.insert(0, expression)

def calculate():
    global expression
    try:
        exp = expression.replace("^","**")

        exp = exp.replace("π", str(math.pi))
        exp = exp.replace("e", str(math.e))

        result = eval(exp)

        display.delete(0,"end")
        display.insert(0, str(result))
        expression = str(result)

    except:
        display.delete(0,"end")
        display.insert(0,"ERROR")
        expression = ""

def sin_func():
    global expression
    try:
        value=float(display.get())
        result=math.sin(math.radians(value))
        display.delete(0,"end")
        display.insert(0,result)
        expression=str(result)
    except:
        display.insert(0,"ERROR")

def cos_func():
    global expression
    try:
        value=float(display.get())
        result=math.cos(math.radians(value))
        display.delete(0,"end")
        display.insert(0,result)
        expression=str(result)
    except:
        display.insert(0,"ERROR")

def tan_func():
    global expression
    try:
        value=float(display.get())
        result=math.tan(math.radians(value))
        display.delete(0,"end")
        display.insert(0,result)
        expression=str(result)
    except:
        display.insert(0,"ERROR")

def sqrt_func():
    global expression
    try:
        value=float(display.get())
        result=math.sqrt(value)
        display.delete(0,"end")
        display.insert(0,result)
        expression=str(result)
    except:
        display.insert(0,"ERROR")

def log_func():
    global expression
    try:
        value=float(display.get())
        result=math.log10(value)
        display.delete(0,"end")
        display.insert(0,result)
        expression=str(result)
    except:
        display.insert(0,"ERROR")

def ln_func():
    global expression
    try:
        value=float(display.get())
        result=math.log(value)
        display.delete(0,"end")
        display.insert(0,result)
        expression=str(result)
    except:
        display.insert(0,"ERROR")

def factorial_func():
    global expression
    try:
        value=int(float(display.get()))
        result=math.factorial(value)
        display.delete(0,"end")
        display.insert(0,result)
        expression=str(result)
    except:
        display.insert(0,"ERROR")

# ---------- BUTTON FRAME ----------
frame = ctk.CTkFrame(app, fg_color=BG)
frame.pack(expand=True, fill="both", padx=15, pady=10)

buttons = [

["AC","⌫","(",")","/","√"],
["7","8","9","*","sin","cos"],
["4","5","6","-","tan","log"],
["1","2","3","+","ln","!"],
["0",".","π","e","^","="]

]

for r,row in enumerate(buttons):
    frame.grid_rowconfigure(r, weight=1)

for c in range(6):
    frame.grid_columnconfigure(c, weight=1)

for r,row in enumerate(buttons):
    for c,text in enumerate(row):

        cmd = lambda t=text: click(t)

        if text=="=":
            cmd=calculate
        elif text=="AC":
            cmd=clear
        elif text=="⌫":
            cmd=backspace
        elif text=="sin":
            cmd=sin_func
        elif text=="cos":
            cmd=cos_func
        elif text=="tan":
            cmd=tan_func
        elif text=="√":
            cmd=sqrt_func
        elif text=="log":
            cmd=log_func
        elif text=="ln":
            cmd=ln_func
        elif text=="!":
            cmd=factorial_func

        btn = ctk.CTkButton(
            frame,
            text=text,
            command=cmd,
            font=("Segoe UI",24,"bold"),
            fg_color=BTN,
            hover_color=HOVER,
            text_color="white",
            corner_radius=18,
            border_width=1,
            border_color=HOVER
        )

        btn.grid(
            row=r,
            column=c,
            sticky="nsew",
            padx=8,
            pady=8
        )

# ---------- KEYBOARD SUPPORT ----------
def keypress(event):
    key = event.char

    if key in "0123456789+-*/().":
        click(key)

    elif event.keysym=="Return":
        calculate()

    elif event.keysym=="BackSpace":
        backspace()

app.bind("<Key>",keypress)

# ---------- RUN ----------
app.mainloop()