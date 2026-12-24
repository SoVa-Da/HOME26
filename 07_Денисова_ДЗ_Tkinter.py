#1. Создайте приложение "Счетчик кликов". Приложение должно содержать кнопку и метку, отображающую количество нажатий на кнопку. При каждом нажатии на кнопку значение счетчика должно увеличиваться на 1.
import tkinter as tk

root = tk.Tk()
root.title("Счетчик кликов")

count = 0

def on_click():
    global count
    count += 1
    label.config(text="Количество кликов: " + str(count))

label = tk.Label(root, text="Количество кликов: 0")
label.pack()

button = tk.Button(root, text="Нажми меня", command=on_click)
button.pack()

root.mainloop()

#2. Создайте приложение "Конвертер температур". Приложение должно позволять пользователю вводить значение температуры в градусах Цельсия и конвертировать его в градусы Фаренгейта.
import tkinter as tk

root = tk.Tk()
root.title("Конвертер температур")

def convert():
    try:
        celsius = float(entry.get())
        fahrenheit = celsius * 9/5 + 32
        label_result.config(text="Результат: " + str(fahrenheit) + " °F")
    except:
        label_result.config(text="Ошибка: введите число")

entry = tk.Entry(root, width=30)
entry.pack()

button = tk.Button(root, text="Конвертировать", command=convert)
button.pack()

label_result = tk.Label(root, text="Результат: ")
label_result.pack()

root.mainloop() 