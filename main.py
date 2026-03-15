def square_root_bisection(number, tolerance = 0.01, max_itr =10):
    if number < 0:
        raise ValueError("Square root of negative number is not defined in real numbers")
    elif number == 1 or number == 0:
        print (f'The square root of {number} is {number}')
        return number
    else:
        if number < 1:
            upper = 1
        else:
            upper = number
        lower = 0
        mid = (upper + lower)/2
        for i in range(max_itr):
            mid = (upper + lower)/2
            root = mid * mid 
            if root == number or abs(root - number) <= 2 * mid * tolerance:
                print (f'The square root of {number} is approximately {mid}')
                return mid
            elif root > number:
                upper = mid
            else:
                lower = mid
        print (f'Failed to converge within {max_itr} iterations')
        return None
print (square_root_bisection(0.001, 1e-7, 50))
print (square_root_bisection(81, 1e-3, 50))