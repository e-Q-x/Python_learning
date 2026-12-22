status_1 = "ready"
status_2 = "ready "
result = status_1 == status_2
print(type(result))
age = 19
guest = False
if age >= 18 and guest == False:
    print("доступ разрешен")

owner = True
administrator = False
can_view = owner and administrator
print(can_view)


short_and_result = False and 10 // 0
print(short_and_result)

summ = bool(2 + 2)
print(summ)