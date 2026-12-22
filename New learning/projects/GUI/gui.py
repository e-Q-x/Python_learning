import customtkinter as ctk
import random
import time
secret = random.randint(1, 10)
print(secret)
bank = 1000
attempt = 3
def check():
    print("clik")
    try:
        guess = int(entry.get())
    except ValueError:
        result.configure(text="Не корректный ввод, введите целое число")
        return
    print(guess)
    global attempt
    if secret == guess:
        #print("Вы угадали число")
        result.configure(text="Вы угадали число")
    elif secret > guess:
        #print("Загаданное число больше")
        result.configure(text=f"Загаданное число больше, осталось попыток: {attempt}")
        attempt -= 1

    elif secret < guess:
        #print("Загаданное число меньше")
        result.configure(text=f"Загаданное число меньше, осталось попыток: {attempt}")
        attempt -= 1
    if attempt == 0 and secret != guess:
        result.configure(text=f"Попытки закончились. Было загадано: {secret}")
        time.sleep(2)
        app.destroy()

# def event():
#     print("clik")
def topic():
    mode = ctk.get_appearance_mode()
    ctk.set_appearance_mode("Light" if mode == "Dark" else "Dark")

app = ctk.CTk()
app.title("Угадай число")
app.geometry("800x600")
app.resizable(False, False)
title = ctk.CTkLabel(app, text="Компьютер загадал число от 1 до 10 его нужно угадать.", font=("Consolas", 16, "bold"))
title.pack(pady=(10, 10))
entry = ctk.CTkEntry(app, placeholder_text="Твое число")
entry.pack()
# entry_bet = ctk.CTkEntry(app, placeholder_text="Твоя ставка")
# entry_bet.pack()
button = ctk.CTkButton(app, text="Проверить", command=check)
button.pack(pady=10)
# button_bet = ctk.CTkButton(app, text="Проверить", command=check)
# button_bet.pack(pady=10)
button_2 = ctk.CTkButton(app, text="тема", width=60, height=24, font=("arial", 14), command=topic)
button_2.pack(side="left",anchor="s")#, padx=0, pady=0)
result = ctk.CTkLabel(app, text="")
result.pack()

app.mainloop()
