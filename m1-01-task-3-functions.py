def to_float(input):
    try:
       return float(input)
    except(ValueError, TypeError):
       return None
    

def clean(input):
   return str(input).strip().lower()


inputs=["3.1231215413",214.5,123,"hello",True]

to_float_res=[to_float(i) for i in inputs]
clean_res=[clean(i) for i in inputs]

print(to_float_res)
print(clean_res)
