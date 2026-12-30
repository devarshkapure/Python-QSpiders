# Unpacking using * - Uses tuple

def add(a , b , c):
    print(a+b+c)

x = (10,20,30)
add(*x)  # Unpack


# Unpacking using ** - Uses Dictionary

def key_val(a, b, c):
    print(a)
    print(b)
    print(c)

y = {
    'a': 'Devarsh',
    'b': 'Python',
    'c': 'IT'
}

key_val(**y)
