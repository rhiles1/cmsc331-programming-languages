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
def factor_gen(n):
    ''' generates the prime factors of the input number n '''
    if (n <= 3):
        raise Exception("n should be a positive int greater than 3")
    else:
        for i in range(2, int(n)):
            while n % i == 0:
                yield i
                n = n / i


factors_51 = factor_gen(51)
print(factors_51)
print(sorted(list(factors_51)))

factors_18000 = factor_gen(18000)
print(factors_18000)
print(sorted(list(factors_18000)))

factors_16 = factor_gen(16)
print(factors_16)
print(sorted(list(factors_16)))

factors_625 = factor_gen(625)
print(factors_625)
print(sorted(list(factors_625)))

factors_753 = factor_gen(753)
print(factors_753)
print(sorted(list(factors_753)))

# Q8
import random


def random_gen(m, n):
    ''' generates m random integer numbers between 0 and n '''
    for i in range(0, m):
        ran_num = random.randint(0, n)
        print("Next random score is: " + str(ran_num))
        yield ran_num


def converter_gen(scores):
    ''' converts the numeric scores to letter grades '''
    for score in scores:
        if 0 <= score < 60:
            yield 'F'
        elif 60 <= score < 70:
            yield 'D'
        elif 70 <= score < 80:
            yield 'C'
        elif 80 <= score < 90:
            yield 'B'
        elif 90 <= score <= 100:
            yield 'A'
        else:
            raise Exception("score should be a positive int less than or equal to 100")


random_grades = converter_gen(random_gen(3, 100))
print(random_grades)
print(list(random_grades))

random_grades = converter_gen(random_gen(5, 100))
print(random_grades)
print(list(random_grades))
