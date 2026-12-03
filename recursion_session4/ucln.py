def ucln_gcd(a,b):
    # print(b)
    if a%b == 0:
        return b
    return ucln_gcd(b, a%b)

print(ucln_gcd(24,2))

