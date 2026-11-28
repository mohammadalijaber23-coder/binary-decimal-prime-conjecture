def smallest_prime_factor(n):
    if n % 2 == 0:
        return 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return d
        d += 2
    return n

def f(n):
    spf = smallest_prime_factor(n)
    binary = bin(n)[2:]
    if spf == n:  # n is prime
        digit_sum = sum(int(d) for d in str(n))
        ones_count = binary.count('1')
        return n + digit_sum * ones_count
    else:  # n is composite
        zeros_count = binary.count('0')
        return (n // spf) + zeros_count

def verify_range(limit=1_000_000):
    counts = {"{4}": 0, "{5, 15}": 0, "{7, 8, 12, 16, 28}": 0}
    for n in range(2, limit + 1):
        curr = n
        seen = set()
        while curr not in seen:
            seen.add(curr)
            curr = f(curr)
        if curr == 4:
            counts["{4}"] += 1
        elif curr in {5, 15}:
            counts["{5, 15}"] += 1
        elif curr in {7, 8, 12, 16, 28}:
            counts["{7, 8, 12, 16, 28}"] += 1
        else:
            print(f"COUNTEREXAMPLE FOUND at n={n}: ended at {curr}")
            return
    print(f"Verified all n from 2 to {limit:,} with 0 exceptions!")
    print("Attractor distribution:", counts)

if __name__ == "__main__":
    verify_range(1_000_000)
