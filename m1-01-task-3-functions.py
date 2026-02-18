# Function 1: convert string to float if valid, else return None
def to_float(s):
    try:
        return float(s)
    except (ValueError, TypeError):
        return None

# Function 2: clean string (strip whitespace, make lowercase)
def clean_str(s):
    if not isinstance(s, str):  # handle non-string inputs
        return None
    return s.strip().lower()

test_inputs = [" 123 ", "45.67", "abc", "", "  98 "]

float_results = [to_float(x) for x in test_inputs]
print(float_results)

clean_results = [clean_str(x) for x in test_inputs]
print(clean_results)
