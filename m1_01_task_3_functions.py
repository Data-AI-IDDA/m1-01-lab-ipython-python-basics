def first_function(string=''):
    if not isinstance(string, str):
        return None
    string = string.strip()

    if string == '':
        return None
    
    try:
        return float(string)
    except ValueError:
        return None
        
    
    
def second_function(string):
    if isinstance(string, str):
        return string.strip().lower()


