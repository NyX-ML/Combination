def combination():
    n = int(input("total number of character: ")) 
    n_factorial = 1
    for i in range(n, 0, -1):
        n_factorial *= i

    r = int(input("total characters being used: ")) 
    r_factorial = 1
    for j in range(r, 0, -1):
        r_factorial *= j

    x = n - r
    x_factorial = 1
    for k in range(x, 0, -1):
        x_factorial *= k

    total_combinations = n_factorial / (x_factorial * r_factorial)
    return total_combinations
    


          

