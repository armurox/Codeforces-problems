import math
def main():
    t = int(input())
    for _ in range(t):
        n = int(input())
        a = []
        for i in reversed(range(1, n + 1)):
            a.append(i)
        for i in range(len(a) - 1):
            if is_prime(a[i + 1]):
                temp = a[i]
                a[i] = a[i + 1]
                a[i + 1] = temp
        for elem in a:
            print(elem, end=" ")
        print()
                


def is_prime(n):
    if n <= 1:
        return False
    if n == 2:
        return True
    for elem in range(2, math.ceil(math.sqrt(n)) + 1):
        if n % elem == 0:
            return False
    return True

if __name__ == '__main__':
    main()


