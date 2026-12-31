def safe(r, c):
    for i in range(r):
        if b[i] == c or abs(b[i]-c) == abs(i-r):
            return False
    return True

def solve(r):
    if r == 8:
        return True
    for c in range(8):
        if safe(r, c):
            b[r] = c
            if solve(r+1):
                return True
    return False

b = [-1]*8
solve(0)

for r in range(8):
    print(" ".join("Q" if b[r] == c else "." for c in range(8)))