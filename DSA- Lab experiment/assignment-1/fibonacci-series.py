#memoized
call_count_memo = 0
memo = {}

def fibonacci_memo(n):
    global call_count_memo
    call_count_memo += 1
    if n in memo:
        return memo[n]
    if n <= 1:
        memo[n] = n
    else:
        memo[n] = fibonacci_memo(n-1) + fibonacci_memo(n-2)
    return memo[n]

call_count_memo = 0
memo.clear()
print("Fibonacci:", fibonacci_memo(n))
print("Function calls (Memo):", call_count_memo)

#naive
call_count = 0

def fibonacci_naive(n):
    global call_count
    call_count += 1
    if n <= 1:
        return n
    return fibonacci_naive(n-1) + fibonacci_naive(n-2)

n = int(input("Enter n: "))
call_count = 0
print("Fibonacci:", fibonacci_naive(n))
print("Function calls:", call_count)