with open("data/onexbet_output.txt", "r", errors="ignore") as file:
    for i in range(20):
        print(file.readline())