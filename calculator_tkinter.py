import tkinter as tk

expression = ""

def press(value):
    global expression
    expression += str(value)
    equation.set(expression)


def clear():
    global expression
    expression = ""
    equation.set("")


def equalpress():
    global expression

    try:
        operator = None
        for op in ['+', '-', '*', '/']:
            if op in expression:
                operator = op
                break

        if operator is None:
            equation.set("Error")
            expression = ""
            return

      
        num1, num2 = expression.split(operator)

        num1 = float(num1)
        num2 = float(num2)

        
        if operator == '+':
            result = num1 + num2
        elif operator == '-':
            result = num1 - num2
        elif operator == '*':
            result = num1 * num2
        elif operator == '/':
            if num2 == 0:
                equation.set("Division by zero")
                expression = ""
                return
            result = num1 / num2

        equation.set(str(result))
        expression = str(result)

    except:
        equation.set("Error")
        expression = ""




window = tk.Tk()
window.title("Calculator")
window.geometry("300x350")

equation = tk.StringVar()


entry = tk.Entry(window, textvariable=equation, font=('Arial', 20), bd=10)
entry.grid(columnspan=4)


buttons = [
    ('7',1,0), ('8',1,1), ('9',1,2), ('/',1,3),
    ('4',2,0), ('5',2,1), ('6',2,2), ('*',2,3),
    ('1',3,0), ('2',3,1), ('3',3,2), ('-',3,3),
    ('0',4,0), ('.',4,1), ('=',4,2), ('+',4,3)
]

for (text,row,col) in buttons:
    if text == "=":
        btn = tk.Button(window, text=text, width=7, height=2, command=equalpress)
    else:
        btn = tk.Button(window, text=text, width=7, height=2, command=lambda t=text: press(t))

    btn.grid(row=row, column=col)


clear_btn = tk.Button(window, text="C", width=30, height=2, command=clear)
clear_btn.grid(row=5, columnspan=4)

window.mainloop()