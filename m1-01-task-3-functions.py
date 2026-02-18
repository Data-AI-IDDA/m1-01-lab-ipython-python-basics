def string_to_float(number):
    if number.isdigit():
     return float(number)
    else:
       return 'None'


def string_cast(string):
   return string.strip().lower()

string_cast('  Hello  WORLD ')


list = [1,2,' Hi ', '56', '  Hello  WORLD ']


for i in list:
   if type(i)== str:
      print(string_cast(i))
   else:
      print(i)

print(string_to_float('4'))
print(string_cast(' hI'))


