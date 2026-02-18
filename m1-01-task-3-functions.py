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
