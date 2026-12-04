# 50 ИМПОРТ МОДУЛЯ 
# import math
# print(math.sqrt(16))

# 73 PI (ЧИСЛО ПИ)
# from math import pi
# print(pi)

# 74 GCD (НОД)
# from math import gcd
# print(gcd(12, 6))

# 75 COS (КОСИНУС)
# import math
# print(math.cos(math.radians(60)))

# 51 FROM .... IMPORT
# from random import randint
# print(randint(1, 10))

# 52 AS ПСЕВДОНИМ
# import numpy as np

# 53 ОТКРФТЬ ФАЙЛ (ЧТЕНИЕ) (R)
# with open(r"D:\test.txt", "r", encoding="utf-8") as f:
#     text = f.read()
# print(text)

# 54 ЗАПИСАТЬ В ФАЙЛ (W)
# with open(r"D:\test.txt", "w", encoding="utf-8") as f:
#     f.write("Привет")

# 55 ДОБАВИТЬ В ФАЙЛ (A)
# with open(r"D:\test.txt", "a", encoding="utf-8") as f:
#     f.write(" Мир")

# 56 ЧИТАТЬ ПО СТРОКАМ ?
# with open(r"D:\test.txt", "r", encoding="utf-8") as f:
#     lines = f.readlines()
# print(lines)

# 57 OS: ПРОВЕРКА ФАЙЛОВ
# import os
# print(os.path.exists("text.txt"))

# 58.1 OS: СОЗДАНИЕ ФАЙЛА 
# with open("text.txt", "w", encoding="utf-8") as f:
#     f.write("Привет! \n")

# 58.2 OS: УДАЛЕНИЕ ФАЙЛА 
# import os
# os.remove("text.txt")

# 59 OS: СОЗДАНИЕ ПАПКУ
# import os
# os.mkdir("data")

# 60 OS: УДАЛЕНИЕ ПАПКИ
# import os
# os.rmdir("data")


# 61 СОЗДАНИЕ ОКНА (TKINTER)
#import tkinter as tk;
#root = tk.Tk()
# # 65 КНОПКА (BUTTON)
#btn = tk.Button(root, text = "sex" )
#btn.place(relx=0.5, rely=0.5, anchor="center")
#btn.config(fg="red", bg= "yellow")
# # 66 НАДПИСЬ (LABEL)
#lbl = tk.Label(root, text="Привет")
#lbl.place(relx=0.47, rely=0.3 )
# # 68 ЦВЕТ ТЕКСТА/ФОНА
#lbl.config(fg="red", bg= "yellow")
# # 67 ПОЛЕ ВВОДА (ENTRY)
#ent = tk.Entry(root)
#ent.place (relx= 0.8, rely=0.9)
# # 62 ЦВЕТ ОКНА
#root.config (bg="lightblue")
# # 63 РАЗМЕР ОКНА
#root.geometry("800x800")
# # 64 ЗАПРЕТ ИЗМЕНЕНИЙ РАЗМЕРА
# root.resizable(False, False)
#root.title("Окно 1")
#root.mainloop()


# 69 RANDIT (ЦЕЛОЕ ЧИСЛО)
# from random import randint
# num = randint (1, 100)
# print(num)

# 71 UNIFORM (ДРОБНОЕ ЧИСЛО)
# from random import uniform
# num = uniform (1.5, 12.5)
# print(num)

# 70 CHOICE (ЭЛЕМЕНТ)
# from random import choice
# fruits = ["Яблоко", "Сливы", "Виноград"]
# c = choice(fruits)
# print(c)

# 72 SAMPLE (ВЫБОРКА)
# from random import sample
# fruits = ["Яблоко", "Сливы", "Виноград"]
# c = sample(fruits, 2)
# print(c)

# 76 REQUESTS (GET)????
# import requests
# r = requests.get ("https://api.github.com")
# print(r.status_code)   # 200 — успех
# print(r.ok)            # True
# print(r.headers["content-type"])  # application/json; charset=utf-8
# print(r.text[:300])    # первые 300 символов тела

# 77 JSON (ЧТЕНИЕ)
# import json
# data_str = '{"имя": "Иван"}'
# data = json.loads(data_str)
# print(data["имя"])

# 78 JSON (ЗАПИСЬ)
# import json
# data_dict = {"возраст": 25}
# json_str = json.dumps(data_dict, ensure_ascii=False)
# print(json_str)

# 79 JSON (РАБОТА С ФАЙЛОМ)
# import json
# with open("data.json", "w") as f:\
#         json.dump({"город": "Москва"}, f)

### читать json
# import json
# with open ("data.json" , "r", encoding="utf-8") as f:
#     data = json.load(f)
# print(data)
