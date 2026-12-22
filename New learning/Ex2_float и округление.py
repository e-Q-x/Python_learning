import math
cpu_load = 0.73
print(type(cpu_load))
first_duration = 0.1
second_duration = 0.2
total_duration = first_duration + second_duration
print(total_duration)
expected_value = 0.3
print(total_duration == expected_value)
values_are_close = math.isclose(expected_value, total_duration)
print(values_are_close)
rounded_duration = round(1.12345, 2)
print(rounded_duration)
rounded_duration = round(2.676, 2)
print(rounded_duration)
print(round(2.6))
print(round(3.4))