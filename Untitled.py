
def function1(string1):
    try:
        return float(string1)
    except ValueError:
        return None


def function2(string2):
    return string2.strip().lower()


def process_list(my_lst):
    result = []
    for s in my_lst:
        cleaned = function2(s)          
        converted = function1(cleaned)  
        result.append(converted)
    return result


my_lst = ["  grape  ", "34.9", "esli2006", "56", "a"]
result = process_list(my_lst)
result  