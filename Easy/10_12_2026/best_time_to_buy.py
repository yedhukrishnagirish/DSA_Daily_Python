def max_profit(array):
    current_stock = array[0]
    profit = 0
    for i,ele in enumerate(array):
        if current_stock >= ele:
            current_stock = ele
            current_index = i
            # print("length ",len(array))best
            while current_index < len(array):
                # print(current_index)
                current_profit = array[current_index] - current_stock
                print("current_profit ",current_profit)
                if( current_profit > profit):
                    profit = current_profit
                current_index +=1
    return profit


if __name__ == "__main__":
    print(max_profit([2, 8, 1, 5]))