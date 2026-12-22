import time
import customtkinter as ctk
import random

current_color = ""
correct_answer = 0
wrong_answer = 0
time_left = 30
game_running = True

# Слова и соответствующие им цвета.
words = [
    "КРАСНЫЙ",
    "СИНИЙ",
    "ЗЕЛЁНЫЙ",
    "ЖЁЛТЫЙ",
    "ОРАНЖЕВЫЙ",
    "ФИОЛЕТОВЫЙ",
    "РОЗОВЫЙ",
    "ГОЛУБОЙ",
    "БЕЛЫЙ",
    "СЕРЫЙ",
    "КОРИЧНЕВЫЙ",
    "БИРЮЗОВЫЙ",
    "САЛАТОВЫЙ",
    "ЗОЛОТОЙ",
]

colors = [
    "#FF0000",  # Красный
    "#4169E1",  # Синий
    "#008000",  # Зелёный
    "#FFFF00",  # Жёлтый
    "#FF8C00",  # Оранжевый
    "#A020F0",  # Фиолетовый
    "#FF69B4",  # Розовый
    "#87CEFA",  # Голубой
    "#FFFFFF",  # Белый
    "#A9A9A9",  # Серый
    "#A0522D",  # Коричневый
    "#40E0D0",  # Бирюзовый
    "#ADFF2F",  # Салатовый
    "#FFD700",  # Золотой
]


def check_answer(event = None):
    print(event)
    print("win")
    if not game_running:
        return
    global correct_answer, wrong_answer
    gues = answer_entry.get().strip().upper()
    gues = gues.replace("Е", "Ё")
    expected_answer = current_color.replace("Е", "Ё")
    if gues == expected_answer:
        correct_answer += 1
    else:
        wrong_answer += 1
    score_label.configure(text=f"Правильно: {correct_answer}, Ошибки: {wrong_answer}")
    show_word()
    answer_entry.delete(0, "end")
    answer_entry.focus()




def show_word():
    global current_color
    words_i = random.randint(0, len(words) -1)
    colors_i = random.randint(0, len(colors) -1)
    current_color = words[colors_i]
    word_label.configure(text=words[words_i], text_color=colors[colors_i])



def update_timer():
    global time_left, game_running
    timer_label.configure(text=f"Время: {time_left} сек.")
    if time_left != 0:
        time_left -= 1
        app.after(1000, update_timer)
    else:
        word_label.configure(text=f"Время вышло", text_color="white")
        game_running = False













app = ctk.CTk()
app.title("win")
app.geometry("800x600")
title = ctk.CTkLabel(app, text="Напиши цвет букв, а не само слово.", font=("Arial", 18))
title.pack(pady=20)
timer_label = ctk.CTkLabel(app, text="", font=("Arial", 20))
timer_label.pack(pady=5)
word_label = ctk.CTkLabel(app, text="", font=("Arial", 38, "bold"))
word_label.pack(pady=20)
answer_entry = ctk.CTkEntry(app, placeholder_text="Введите цвет", width=220, font=("Arial", 18))
answer_entry.pack(pady=10)
answer_entry.bind("<Return>", check_answer)
check_button = ctk.CTkButton(app, text="Ответ", command=check_answer)
check_button.pack(pady=10)
score_label = ctk.CTkLabel(app, text="правильно: 0  ошибки: 0", font=("Arial", 18))
score_label.pack(pady=10)
show_word()
update_timer()
app.mainloop()