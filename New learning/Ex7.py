from decimal import Decimal
import random
import time

# НАСТРОЙКИ ИГРЫ
min_number = 1
max_number = 100
money_step = Decimal("0.01")
zero_balans = Decimal("0.00")
min_bet = Decimal("0.01")
balance = Decimal("1.01")
payout_multiplier = 10  # множетель ставки
round_number = 0
secret_number = random.randint(min_number, max_number)

while balance > zero_balans:
    round_number += 1
    print(f"Это раунд: {round_number}")
    time.sleep(1)
    print(f"Ваш баланс: {balance}")
    time.sleep(1)
    bet_text = input(f"Введите ставку от {min_bet}, до {balance} ")
    time.sleep(1)
    bet_amount = None
    bet_characters_are_valid = (
            len(bet_text) <= 20
            and bet_text.isascii()
            and bet_text.count(".") <= 1
            and bet_text.replace(".", "", 1).isdecimal()
    )
    # print(bet_characters_are_valid)
    bet_has_valid_format = False
    if bet_characters_are_valid:
        decimal_point_position = bet_text.find(".")
        # print(decimal_point_position)
        if decimal_point_position == -1:
            decimal_places = 0
        else:
            decimal_places = len(bet_text) - decimal_point_position - 1
            # print(decimal_places)
        bet_has_valid_format = decimal_places <= 2
    # Если формат ставки не валидный, тогда.
    if not bet_has_valid_format:
        print("Ошибка: ставка должна быть обычным десятичным числом.")
        print("Используйте не больше двух цифр после точки.")
        time.sleep(1)
    else:
        checked_bet_amount = Decimal(bet_text).quantize(money_step)
        if checked_bet_amount < min_bet:
            print("Ошибка: минимальная ставка — 0.01 монеты.")
        elif checked_bet_amount > balance:
            print("Ставка не может быть больше баланса")

            # Сюда попадает ставка, прошедшая все проверки.
        else:
            # Сохраняем проверенное значение как принятую ставку.
            bet_amount = checked_bet_amount
    if bet_amount is None:
        print("Ставка не принята, попробуйте еще раз!")
    else:
        # ---------------------------------------------------------
        # НАЧАЛО РАУНДА
        # ---------------------------------------------------------
        balance -= bet_amount
        # secret_number = random.randint(min_number, max_number)
        print(secret_number)
        time.sleep(1)
        print("Ставка принята, ваша ставка:", bet_amount, "монет")
        time.sleep(1)
        print("Число загадано")
        time.sleep(1)
        guess_text = input(f"Введите число от {min_number} до {max_number}: ")
        guess_has_valid_format = (
                len(str(min_number)) <= len(guess_text) <= len(str(max_number))
                and guess_text.isascii()
                and guess_text.isdecimal()
        )
        round_is_won = False
        if not guess_has_valid_format:
            print('Число не корректное, раунд проигран.')
        else:
            player_guess = int(guess_text)
            if secret_number == player_guess:
                print("Ура, победа.")
                round_is_won = True
            elif secret_number < player_guess:
               print("Ваше число больше загаданного.")
            elif secret_number > player_guess:
                print("Ваше число меньше загаданного")
        if round_is_won:
            payout = payout_multiplier * bet_amount
            profit = payout - bet_amount
            balance += payout
            print("Выплата:", payout, "монет.")
            print("Чистый выигрыш:", profit, "монет.")
        else:
            print(f"Ставка потеряна, списали {bet_amount}")
    print(f"Ваш баланс составляет:{balance}")
    game_continue = input("Готовы продолжить? Если готовы введите: 'ДА'")
    if game_continue.upper() == "ДА":
        print("Окей сработало!")
    else:
        print("Ждем Вас снова!")
        break