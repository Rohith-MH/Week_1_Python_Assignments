def check_even_odd(number):
    if number % 2 == 0:
        print(number, "is Even")
    else:
        print(number, "is Odd")


def check_prime(number):
    if number <= 1:
        return False

    for i in range(2, number):
        if number % i == 0:
            return False

    return True


number = int(input("Enter a number: "))

check_even_odd(number)

if check_prime(number):
    print(number, "is a Prime Number")
else:
    print(number, "is not a Prime Number")
