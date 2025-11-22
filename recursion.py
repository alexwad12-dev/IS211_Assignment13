def fibbonacci(n):
    if n == 0:
        return 0
    if n == 1:
        return 1
    else:
        return fibbonacci(n - 1) + fibbonacci(n - 2)


def gcd(a, b):
    if a == 0:
        return b
    return gcd(b % a, b)


def compareTo(s1, s2):

    # Case 1: both empty
    if len(s1) == 0 and len(s2) == 0:
        return 0

    # Case 2: one string ran out
    if len(s1) == 0:
        return -1
    if len(s2) == 0:
        return 1

    # Case 3: first characters differ
    if s1[0] < s2[0]:
        return -1
    if s1[0] > s2[0]:
        return 1

    # Case 4: first characters same → recurse
    return compareTo(s1[1:], s2[1:])
