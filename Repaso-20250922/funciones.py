def nombre_fn():
    print("Hola mundo")


def suma_fn(x, y):
    print(x + y)

def resta_fn(x, y):
    print(x - y)

def multiplicar_n_fn(*args):
    for i in args:
        print(i)

def division_fn(**kwargs):
    a = kwargs['a']
    b = kwargs.get('b')
    z = kwargs.get('z')
    print(kwargs)
    print(a)
    print(b)
    print(z)

nombre_fn()
suma_fn(10, 5)

resta = resta_fn(20, 5)
print(resta)

multiplicar_n_fn(1, 2, 3, 50)
division_fn(a=1, b=2, c=3, d=4)