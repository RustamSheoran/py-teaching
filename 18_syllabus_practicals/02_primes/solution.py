n = int(input('Enter n: '))

def is_prime(num):
    if num <= 1:
        return False
    for i in range(2, num):
        if num % i == 0:
            return False
    return True

# a. Check if n is prime
if is_prime(n):
    print(n, "is prime")
else:
    print(n, "is not prime")

# b. Generate all prime numbers till 'n'
primes_till_n = []
for i in range(2, n + 1):
    if is_prime(i):
        primes_till_n.append(i)
print("Primes till n:", primes_till_n)

# c. Generate first 'n' prime numbers
first_n_primes = []
current = 2
while len(first_n_primes) < n:
    if is_prime(current):
        first_n_primes.append(current)
    current += 1
print("First n primes:", first_n_primes)

# d. Sum of first 'n' natural numbers
total = sum(range(1, n + 1))
print("Sum of first n natural numbers:", total)
