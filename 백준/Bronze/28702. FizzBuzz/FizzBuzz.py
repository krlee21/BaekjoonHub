arr = []
res = 0

for i in range(3):
    k = input()
    try:
        k = int(k)
        res = k + (3-i)
    except:
        k = str(k)

    arr.append(k)
    
if res != 0:
    if res%5 ==0:
        if res%3 == 0:
            print("FizzBuzz")
        else:
            print("Buzz")
    elif res%3 == 0:
        print("Fizz")
    else:
        print(res)
else:
    print("Fizz")