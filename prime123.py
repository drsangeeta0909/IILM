# Program to check if a number is prime or not

def is_prime(num):
    # Numbers less than 2 are not prime
    if num < 2:
        return False
    # Check for factors from 2 to square root of num
    for i in range(2, int(num ** 0.5) + 1):
        # If divisible, not a prime number
        if num % i == 0:
            return False
    return True

if __name__ == "__main__":
    # Loop to continuously accept user input
    while True:
        user_input = input("Enter a number (or 'exit' to quit): ")
        # Exit condition
        if user_input.lower() == "exit":
            print("Goodbye!")
            break
        n = int(user_input)
        if is_prime(n):
            print(f"{n} is a prime number")
        else:
            print(f"{n} is not a prime number")
