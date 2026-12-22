# # # int("")
# # int('3.5')
# # # int("три")
# # print(int(3.5))
# # print(float("3.5"))
#
#
# large_identifier = 9_007_199_254_740_993
# identifier_as_float = float(large_identifier)
# restored_identifier = int(identifier_as_float)
# print(large_identifier)
# print(restored_identifier)
# print(large_identifier == restored_identifier)
#
# print(bool(""))
# print(bool("нет"))
# print(bool("False"))
# print(bool("0"))

public_text = "нет"
public_text_is_allowed = public_text == "да" or public_text == "нет"
report_is_public = None
if public_text_is_allowed:
    report_is_public = public_text == "да"
print(report_is_public)  # False