from tkinter import *
def multiply():
    num1 = float(box1.get())
    num2 = float(box2.get())
    answer = num1 * num2
    result_box.delete("1.0", END)
    result_box.insert(END, answer)

window = Tk()
window.geometry("400x300")
window.title("Getting Started with Widgets")
info_label = Label(window, text="This app takes two numbers and finds the product.")
info_label.pack()
label1 = Label(window, text="First Number:")
label1.pack()
box1 = Entry(window)
box1.pack()

label2 = Label(window, text="Second Number:")
label2.pack()
box2 = Entry(window)
box2.pack()
calc_btn = Button(window, text="Calculate", command=multiply)
calc_btn.pack()
result_box = Text(window, height=2, width=20)
result_box.pack()

window.mainloop()