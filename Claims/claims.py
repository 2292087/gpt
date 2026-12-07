
def calculate_claim(claim_amount, deductible):
    return claim_amount - deductible


if __name__ == "__main__":
    result = calculate_claim(50000, 5000)
    print("Approved Claim Amount:", result)

