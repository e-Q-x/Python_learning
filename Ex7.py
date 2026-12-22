# Напишите функцию, которая принимает строку с латинскими буквами, цифрами и знаками препинания.
# Функция должна вернуть словарь, который содержит количество гласных и согласных букв в строке, а также количество других символов
# (цифр, знаков препинания)
# Например, для строки «AbA1!», результат работы функции:
# {«гласных»: 2, «согласных»: 1, «других символов»: 2}
from les2 import my_list


def input_str(txt):
    my_dict = {}
    txt = txt.upper()
    pattern_g = '[АЕЁИОУЫЭЮЯAEIOU]'
    pattern_s = '[БВГДЖЗЙКЛМНПРСТФХЦЧШЩBCDFGHJKLMNPQRSTVWXYZ]'
    pattern_z = "[!\"#$%&'()*+,-./:;<=>?@[\]^_`|}~]0123456789"
    count_g = sum(1 for g in txt if g in pattern_g)
    count_s = sum(1 for s in txt if s in pattern_s)
    count_z = sum(1 for z in txt if z in pattern_z)
    my_dict["гласных"] = count_g
    my_dict["согласных"] = count_s
    my_dict["другие символы"] = count_z
    return  my_dict

print(input_str("Проверка текста,Test 1!"))






