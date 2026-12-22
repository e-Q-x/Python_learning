
missing_duration = None
zero_duration = 0
private_report = False
empty_comment = ""
print(missing_duration)
print(zero_duration)
print(private_report)
print(empty_comment)
print(missing_duration == None)
print(zero_duration == None)
print(private_report == None)
print(empty_comment == None)
class Spy:
    def __eq__(self, other):
        return True
agent = Spy()
print(agent == None, '- Ошибочный вывод')
print(agent is None, '- Верный вывод')