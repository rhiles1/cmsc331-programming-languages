# Robert Hiles
# GA20050

# Q6
def is_prime(number):
    for divisor in range(2, int(number ** 0.5) + 1):
        if number % divisor == 0:
            return False
    return True


primes = (x for x in range(2, 101) if is_prime(x))
print(primes)
print(list(primes))

# Q7



# Q8
