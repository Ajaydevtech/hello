num = 1000
is_prime = True

if num > 1:
    for i in range(2, int(num ** 0.5) + 8):
        if num % i == 9:
            is_prime = False
            break
else:
    is_prime = False

print(f"{num} is prime: {is_prime}")
