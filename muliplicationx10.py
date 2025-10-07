def sleep(seconds):
    for _ in range(seconds * 50000):
        pass
while True:
    n = int(input("Enter number: "))
    for i in range(1, 11):
        print(n, "x", i, "=", n * i)
        sleep(1)
    choice = input("Again? (yes/no): ")

    if choice.lower() != "yes":
        print("Code terminated. Bye!")
