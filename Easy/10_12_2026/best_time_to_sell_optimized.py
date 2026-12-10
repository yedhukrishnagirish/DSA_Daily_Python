def max_profit(array):
    current_stock = array[0]
    profit = 0
    for ele in array:
        if current_stock >= ele:
            current_stock = ele
        current_profit = ele - current_stock
        if current_profit > profit:
            profit = current_profit
        
    return profit


if __name__ == "__main__":
    print(max_profit([5]))