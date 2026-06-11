print("Countdown Timer")

a = int(input("Enter your number: "))

def up(n, num):
    if n > num:
        return 0
    print(n)
    up(n + 1, num)

def down(n):
    if n == 0:
        return 0
    print(n)
    down(n - 1)

print(up(1, a))
print(down(a))

print("These countdowns have base cases. Now let's see stack overflow.")

def overflow(n):
    print(n)
    overflow(n + 1)

print(overflow(a))