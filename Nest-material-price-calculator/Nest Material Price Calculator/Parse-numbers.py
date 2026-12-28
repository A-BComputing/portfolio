from fractions import Fraction
def parse_number(s: str) -> float:
    """Parse a user input number string to float.

    Accepts:
    - integers/floats (e.g. '5', '5.2')
    - comma decimals (e.g. '5,2')
    - simple fractions (e.g. '3/4')
    - mixed numbers (e.g. '7 1/8')
    Raises ValueError on invalid input or empty string.
    """
    if s is None:
        raise ValueError('empty')
    s = s.strip()
    if s == '':
        raise ValueError('empty')
    
    # Handle mixed numbers like '7 1/8' BEFORE comma replacement
    if ' ' in s:
        parts = s.split()
        if len(parts) == 2:
            try:
                whole = float(parts[0])
                frac = float(Fraction(parts[1]))
                return whole + frac
            except Exception:
                raise ValueError('invalid mixed number')
    
    # NOW replace comma with dot for decimal support
    s = s.replace(',', '.')
    
    # support simple fractions like '3/4'
    if '/' in s:
        try:
            return float(Fraction(s))
        except Exception:
            raise ValueError('invalid fraction')
    try:
        return float(s)
    except Exception:
        raise ValueError('invalid number')