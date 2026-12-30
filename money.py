def add_paise(a: int, b: int) -> int:
    if not (isinstance(a,int) and isinstance(b,int)):
        raise TypeError("paise must be int")
    return a+b