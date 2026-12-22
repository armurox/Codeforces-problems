def main():
    t = int(input())
    for _ in range(t):
        n, d = map(int, input().split())
        s_n = input()
        s_d = input()
        for elem in s_n:
            if elem in s_n and elem in s_d:
                s_n = s_n.replace(elem, "", 1)
                s_d = s_d.replace(elem, "", 1)
        for elem in s_d:
            if elem in s_n and elem in s_d:
                s_n = s_n.replace(elem, "", 1)
                s_d = s_d.replace(elem, "", 1)
        if "s" in s_n and "i" in s_n and "x" in s_n and len(s_n) == 3 and len(s_d) == 0:
            print("YES")
        else:
            print("NO")


if __name__ == "__main__":
    main()

