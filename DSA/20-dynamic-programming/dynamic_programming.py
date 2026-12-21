def minimum_coins(coins, amount):
    unreachable = amount + 1
    best = [unreachable] * (amount + 1)
    best[0] = 0

    for current_amount in range(1, amount + 1):
        for coin in coins:
            if coin <= current_amount:
                best[current_amount] = min(
                    best[current_amount],
                    best[current_amount - coin] + 1,
                )
    return -1 if best[amount] == unreachable else best[amount]


def main():
    coins = [1, 3, 4]
    print(f"Minimum coins for amount 6 using {coins}: {minimum_coins(coins, 6)}")
    print(f"Minimum coins for amount 2 using [3, 4]: {minimum_coins([3, 4], 2)}")


if __name__ == "__main__":
    main()
