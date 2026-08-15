x = float(input("What's is the X? "))
y = float(input("What's is the Y? "))

z = (x / y)

print(f"{z:.2f}")


def hello(to):
    print("hello,",to)

name = input("What's your name? ")

hello(name)