def total_sum_cal(n):
    total_sum = 0
    while n > 0:
        digit = n % 10
        total_sum += digit ** 2
        n //= 10
    return total_sum

def isHappy(n):
    history = set()

    while n != 1 and n not in history:
        history.add(n)
        n = total_sum_cal(n)

    return n == 1

if __name__ == "__main__":
    sample0_output = isHappy(19)
    sample1_output = isHappy(2)
    with open("/app/bind_mount/output.txt", "w") as f:
        f.write(f"19: {sample0_output}\n")
        f.write(f"2: {sample1_output}\n")
    print("Results saved to /app/bind_mount/output.txt")