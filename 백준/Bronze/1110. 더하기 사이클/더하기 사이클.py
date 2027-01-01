def cycle_length(n):
    original = n
    count = 0

    while True:
      
        if n < 10:
            n = n * 10 + n
        else:
            
            sum_digits = (n // 10) + (n % 10)
         
            n = (n % 10) * 10 + (sum_digits % 10)

        count += 1
       
        if n == original:
            break

    return count


N = int(input())


result = cycle_length(N)

print(result)
