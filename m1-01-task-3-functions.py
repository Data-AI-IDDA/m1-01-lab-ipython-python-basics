def convert(value):
    try:
        return float(value)
    except :
        return None

def cleaned_string(text):
    return text.strip().lower()


#test
input=["hello", "UsA", "123", "125.5"]
for i in input:
    print(convert(i))
    print(cleaned_string(i))