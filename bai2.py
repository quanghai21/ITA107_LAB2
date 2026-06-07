# =========================
# LAB 2 - BÀI 2
# =========================

import time


# ======================================
# Phần A – Fibonacci đệ quy đơn giản
# ======================================

def fibonacci_naive(n):
    """
    Fibonacci đệ quy đơn giản - CHẬM
    """

    # Base case
    if n <= 1:
        return n

    # Recursive case
    return fibonacci_naive(n - 1) + fibonacci_naive(n - 2)


print("Fibonacci naive:")
print(fibonacci_naive(10))  # 55
print(fibonacci_naive(20))  # 6765

# Độ phức tạp: O(2^n)
# Giải thích: Mỗi lời gọi tiếp tục gọi thêm 2 hàm con.


# ======================================
# Phần B – Fibonacci với memoization
# ======================================

def fibonacci_memo(n, memo=None):
    """
    Fibonacci với memoization - NHANH
    """

    # Khởi tạo memo
    if memo is None:
        memo = {}

    # Kiểm tra trong memo
    if n in memo:
        return memo[n]

    # Base case
    if n <= 1:
        memo[n] = n
        return memo[n]

    # Recursive case
    memo[n] = fibonacci_memo(n - 1, memo) + fibonacci_memo(n - 2, memo)

    return memo[n]


print("\nFibonacci memo:")
print(fibonacci_memo(10))   # 55
print(fibonacci_memo(50))   # nhanh

# Độ phức tạp: O(n)
# Giải thích: Mỗi giá trị Fibonacci chỉ tính đúng 1 lần rồi lưu vào memo.


# ======================================
# Phần C – Fibonacci vòng lặp
# ======================================

def fibonacci_iterative(n):
    """
    Fibonacci dùng vòng lặp
    """

    # Base case
    if n <= 1:
        return n

    prev = 0
    curr = 1

    for i in range(2, n + 1):
        prev, curr = curr, prev + curr

    return curr


print("\nFibonacci iterative:")
print(fibonacci_iterative(10))  # 55
print(fibonacci_iterative(20))  # 6765

# Độ phức tạp: O(n)
# Giải thích: Chỉ dùng 1 vòng lặp chạy từ 2 đến n.


# ======================================
# So sánh thời gian
# ======================================

print("\n--- So sánh hiệu suất ---")

start = time.time()
result1 = fibonacci_naive(30)
time1 = time.time() - start

print(f"Naive F(30) = {result1}, thời gian: {time1:.4f}s")

start = time.time()
result2 = fibonacci_memo(100)
time2 = time.time() - start

print(f"Memo F(100) = {result2}, thời gian: {time2:.6f}s")

start = time.time()
result3 = fibonacci_iterative(100)
time3 = time.time() - start

print(f"Iterative F(100) = {result3}, thời gian: {time3:.6f}s")