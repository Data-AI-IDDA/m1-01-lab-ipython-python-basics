def to_float(s):
    try:
        if s is None:
            return None 
        return float(s)
    except (ValueError, TypeError):
        return None
def clean_str(s):
    if not isinstance(s, str):
        return None
    return s.strip().lower()

tests = ['123', ' 45.84 ', 'abcd', "", "       ", None, '-54,7']


float_results = [to_float(t) for t in tests]
clean_results = [clean_str(t) for t in tests]

print(float_results, clean_results)