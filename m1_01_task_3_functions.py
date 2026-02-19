def be_float(text):
    result = []
    parts = text.split(",")
    for p in parts:
        try:
            result.append(float(p))
        except ValueError:
            result.append("None")
    return result

def clean_up(text):
    result = ""
    parts = text.split(",")
    for p in parts:
        p = p.strip()
        p = p.lower()
        result += p
    return result