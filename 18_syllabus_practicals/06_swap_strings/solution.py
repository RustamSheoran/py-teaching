s1 = input('String 1: ')
s2 = input('String 2: ')
n = int(input('n: '))

new_s1 = s2[:n] + s1[n:]
new_s2 = s1[:n] + s2[n:]

print("New String 1:", new_s1)
print("New String 2:", new_s2)
