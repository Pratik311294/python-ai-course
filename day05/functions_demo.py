def greet(name,greeting="Hello"):
    return f'{greeting},{name}!'

print(greet('Pratik'))

def add(a,b):
    res = a+b
    return res

print(add(1,2))

def multiple(val):
    return val*2

print(multiple(5))
total = 10

def change():
    total = 99
    print("inside:", total)

change()
print("outside:", total)