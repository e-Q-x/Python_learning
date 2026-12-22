import random
print("Привет, это игра угадай число. Рады тебя видеть!")
print("У вас есть 3 попытки чтобы угадать число")
print("Я загадаю Вам число от 1 до 100")
secret_number = random.randint(1, 100)
print(secret_number)
attempts = 3
#решить задачу со ставкой, клиент должен ставить и выиграть или проиграть

# while True:
#     try:
#         bet = int(input("Введите свою ставку, целое число от 1 до 100: "))
#         if bet >=1 and bet <= 100:
#         # if 1 <= bet <= 100:
#             break
#     except ValueError:
#         print("Ошибка! Это не целое число попробуйте еще раз.")
bank = 100
# bet = int(input("Введите ставку: "))
while True:
    bet = input("Введите свою ставку, целое число от 1 до 100: ")
    if bet.isdigit() and 1 <= int(bet) <= 100:
        print("ставка принята.")
        bet_i = int(bet)
        break
    else:
        print("Ошибка! Нужно ввести целое число от 1 до 100")
while attempts > 0:
    user_number = int(input("Введите число и попробуйте угадать: "))
    if secret_number == user_number:
        print("угадано")
        break
    elif secret_number < user_number:
        print("Ваше число больше")
        print("Вы теряете одну попытку")
        #attempts = attempts - 1
        attempts -= 1
        print(f"У Вас осталось {attempts}, попыток")
    elif secret_number > user_number:
        print("ваше число меньше")
        print("Вы теряете одну попытку")
        #attempts = attempts - 1
        attempts -= 1
        print(f"У Вас осталось {attempts}, попыток")
if attempts > 0:
    bank += bet_i
    print("победа")
    print(bank)
else:
    bank -= bet_i
    print("проиграл")
    print(f"Осталось денег: {bank}")