def calculate_policy_premium(base_amount, tax):
    return base_amount + tax

if __name__ == "__main__":
    result = calculate_policy_premium(2000, 200)
    print("Policy Premium:", result)
