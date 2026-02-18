def converter(a):
    if type(a) == str:
        if a.isdigit():
            return float(a)
        else:
            return None
    else:
        print("not str")
        return 0

def cleaner(text):
    if type(text) == str:
        result=text.strip().lower()
        return result
    else:
        print("not str")
        return 0

a=["90c","85",74,"79.8",12.4]
b= ["   Hello World   ", 48,"   OpenAI  ","gPt-5 Mini","   MACHINE learning  ","Data Science  ","  ChatGPT ","  tEsTiNg STRINGS "]

for x in a:
    print(converter(x))
for y in b:
    print(cleaner(y))