def main():
    t = int(input())
    for _ in range(t):
        a, b = map(int, input().split())
        if 0 in [a, b]:
            ans = (abs(abs(a) - abs(b)))
            ans = ans - 1 if ans != 0 else ans
            print(ans)
        elif (a < 0 and b > 0) or (a > 0 and b < 0):
            ans = abs(abs(a) - abs(b))
            ans = ans - 1 if ans != 0 else ans
            print(ans)
        else:
            print(abs(abs(a) - abs(b)))
    
    
if __name__ == "__main__":
    main()
