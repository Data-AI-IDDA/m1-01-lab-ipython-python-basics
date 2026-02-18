def float_c(num):
    try:
        num=float(num)
    except:
        return None
    return float(num)

def clean_str(text):
    if(type(text) == str):
        return text.strip().lower()
    else:
        return None