
def knapsack(n, weights, values, W):
    dp = [[0 for _ in range(W + 1)] for _ in range(n + 1)]

    for i in range(1, n + 1):
        for w in range(W + 1):

            if weights[i - 1] <= w:
                dp[i][w] = max(
                    values[i - 1] + dp[i - 1][w - weights[i - 1]],
                    dp[i - 1][w]
                )
            else:
                dp[i][w] = dp[i - 1][w]

    print("Maximum Profit:", dp[n][W])


# User Input
n = int(input("Enter number of items: "))

weights = []
values = []

print("Enter weight and value of each item:")

for i in range(n):
    w, v = map(int, input().split())
    weights.append(w)
    values.append(v)

W = int(input("Enter knapsack capacity: "))

knapsack(n, weights, values, W)
