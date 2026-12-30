# [x] safe_divide(a, b) returns a / b
# [x] returns None if b is 0
# [x] uses try / except ZeroDivisionError
# [x] tested with a normal case AND the zero case

def safe_divide(a,b):
    try:
        return a/b
    except ZeroDivisionError:
        return None

value1 = safe_divide(8,4)
print(f"8 divided by 4 gives {value1}")
value1 = safe_divide(8,0)
print(f"8 divided by 0 gives {value1}")