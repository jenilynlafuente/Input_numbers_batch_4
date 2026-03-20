numbers = []

while True:
    try:
        num = int(input("Enter a number: "))
        numbers.append(num)
    except:
        break

if numbers:
    max_count = 0
    max_number = numbers[0]
    for num in numbers:
        if numbers.count(num) > max_count:
            max_count = numbers.count(num)
            max_number = num
    print(max_number)