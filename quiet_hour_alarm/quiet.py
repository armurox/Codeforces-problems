def main():
    t = int(input())
    for _ in range(t):
        a, d, l, r, k = map(int, input().split())
        count = 0
        while count < k:
            if l <= a <= r:
                a = r + 1
                count += 1
                continue
            elif count == 0:
                count += 1
                continue
            a += d
            if l <= a <= r:
                continue
            count += 1
        print(a)
    
    
if __name__ == "__main__":
    main()
