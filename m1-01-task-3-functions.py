def strFloat(str1):
    try:

        return float(str1)
    
    except (ValueError, TypeError):

        return None

def cleanStr(str1):
    
    nstr = str1.strip()
    nstr = nstr.lower()
    return nstr


inputList = ["   sdFaEDei ", "12.4", "  123. ", ".hEllO.12.3 ! ", "3.1_data_structures_lists", "168.5893  "]

for i in inputList:
    print(strFloat(i),"\t", cleanStr(i))
