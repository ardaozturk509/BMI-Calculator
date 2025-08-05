from tkinter import *

def get_weight_and_height():
    weight = entry1.get()
    height = entry2.get()
    if weight == '' or height == '':
        result_label.config(text="Enter both weight and height!")
        result_label.pack()
    else:
        try:
            float(weight)
            float(height)
            bmi = float(weight)/(float(height)*float(height)/10000)
            if float(weight) <=0 or float(height) <=0:
                result_label.config(text=f"Please don't enter negative numbers")
                result_label.pack()
            elif bmi < 18.5 and bmi >0:
                result_label.config(text=f"Your BMI is {round(bmi,2)}. You are underweight")
                result_label.pack()
            elif bmi >= 18.5 and bmi < 25:
                result_label.config(text=f"Your BMI is {round(bmi,2)}. You are normal weight")
                result_label.pack()
            elif bmi >= 25 and bmi < 30:
                result_label.config(text=f"Your BMI is {round(bmi,2)}. You are overweight")
                result_label.pack()
            elif bmi >= 30 and bmi < 40:
                result_label.config(text=f"Your BMI is {round(bmi,2)}. You are obese")
                result_label.pack()
            elif bmi >= 40:
                result_label.config(text=f"Your BMI is {round(bmi,2)}. You are morbidly obese")
                result_label.pack()
        except:
            result_label.config(text="Enter a valid Number")
            result_label.pack()
screen = Tk()
screen.title("BMI")
screen.minsize(width=190,height=180)
weight_label = Label(text="Enter Your Weight (kg)")
weight_label.pack(pady=(30,0))
entry1 = Entry(width=13)
entry1.pack()
height_label = Label(text="Enter Your Height (cm)")
height_label.pack()
entry2 = Entry(width=13)
entry2.pack()
calculate = Button(text="Calculate",width=10,command=get_weight_and_height)
calculate.pack()
result_label = Label()
screen.mainloop()

