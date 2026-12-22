#Написать функцию которая принимает строку с адресом электронной
# почты, и возвращает домен второго уровня.
from curses.ascii import isdigit

# input_mail = input("Введите свой имейл ")
#
# def out_mail(mail):
#     search = "@"
#     pos = mail.find(search)
#     if pos != -1:
#         result = mail
#         domen = result[pos +1:]
#         host = "."
#         point = domen.find(host)
#         print(domen[:point])
#     else:
#         print("Похоже вы ввели что то другое")
# out_mail(input_mail)

#
# def find_mail_domen(mail):
#     domen = mail.split("@")[1]
#     host = domen.split(".")[0]
#     print(host)
#
# mail = "vova@mailru"
# find_mail_domen(mail)

#Пользователь вводит с клавиатуры текст. Написать функцию которая выводит первое слово текста,последние слово текста и кол-во слов текста.


#выводит первое слово
# enter_words = input("Введите слово ")
# def words(new_word):
#     word = new_word.split(" ")
#
#     print(word[0])
# words(enter_words)
# пока оставить если будет время разобраться с правилами на ввод сначала цифр и т.п.

#выводит последние слово
# enter_words = input("Введите слово ")
# def words(new_word):
#     word = new_word.split(" ")
#
#     print(word[-1])
# words(enter_words)


#выводит кол-во слов. (разобраться с пробелами)
# enter_words = input("Введите слово ")
# def words(new_word):
#     word = new_word.split(" ")
#
#     print(len(word))
# words(enter_words)


#Функция принимает строку с датой рождения в формате дд.мм.гггг. функция возвращает тру (инстина)
#если это действительно дата рождения и фолс(лож) в обратном случае.

# input_date_of_birth_day = input("Введите день своего рождения. ")
# input_date_of_birth_month = input("Введите месяц своего рождения. ")
# input_date_of_birth_year = input("Введите год своего рождения. ")
# #input_date_of_birth = input_date_of_birth_day, input_date_of_birth_month, input_date_of_birth_year
# def date_of_birth(day, month, year):
#     if input_date_of_birth_day.isdigit() and input_date_of_birth_month.isdigit() and input_date_of_birth_year.isdigit():
#         print(True)
#     else:
#         print(False)
# date_of_birth(input_date_of_birth_day, input_date_of_birth_month, input_date_of_birth_year)


#Функция принимает строку с номером авто рус формата, возвращает тру если верно и фолс в обратном случаае. формат номер (бцццбб"цц"ц")


# input_numbers_auto_ru = input("Введите номер авто в формате: А.111.АА.198: ")
#
# def numbers_auto_ru(numbers):
#     input_numbers_part1 = numbers.split(".")[0]
#     input_numbers_part2 = numbers.split(".")[1]
#     input_numbers_part3 = numbers.split(".")[2]
#     input_numbers_part4 = numbers.split(".")[3]
#     input_numbers_part1_len = len(input_numbers_part1)
#     if input_numbers_part1_len == 1:
#         input_numbers_part2_len = len(input_numbers_part2)
#         if input_numbers_part2_len == 3:
#             input_numbers_part3_len = len(input_numbers_part3)
#             if input_numbers_part3_len == 2:
#                 input_numbers_part4_len = len(input_numbers_part4)
#                 if input_numbers_part4_len == 2 or input_numbers_part4_len == 3:
#                     print("True")
#                 else:
#                     print("Похоже что то пошло не так:)")
#             else:
#                 print("Похоже что то пошло не так:)")
#         else:
#             print("Похоже что то пошло не так:)")
#     else:
#         print("Похоже что то пошло не так:)")
#     #print(input_numbers_part1_len)
#
# numbers_auto_ru(input_numbers_auto_ru)






# import re
#
# def russian_car_number(number: str) -> bool:
#     pattern = r'^[АВЕКМНОРСТУХ]\d{3}[АВЕКМНОРСТУХ]{2}\d{2,3}$'
#     number = number.upper()
#     return bool(re.match(pattern, number))
#
#
# print(russian_car_number('А123ВС77'))

