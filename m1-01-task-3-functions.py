def string_float(str1):
    try:
        return float(str1)
    except:
        return None

def string_clean(str2):
    return str2.strip().lower()

list_of_values = ["Mall", "d1ns", "Firuddin", "1.23", "A12"]

new_list_float = []

new_list_clean = []

for i in list_of_values:
    new_list_float.append(string_float(i))
    
print(new_list_float) #[None, None, None, 1.23, None]

for i in list_of_values:
    new_list_clean.append(string_clean(i))

print(new_list_clean) #['mall', 'd1ns', 'firuddin', '1.23', 'a12']
