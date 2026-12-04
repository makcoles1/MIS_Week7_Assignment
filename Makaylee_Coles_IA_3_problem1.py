#Problem 1

numbers = []
val = float(input("Enter value (or 0 to end): "))

while val != 0:
    numbers.append(val)
    val = float(input("Enter value (or 0 to end): "))

    print(numbers)

    if len(numbers) > 0:
      highest = numbers[0]
      lowest = numbers[0]

      for num in numbers:
          if num > highest:
            highest = num
          if num < lowest:
             lowest = num

      num_range = highest - lowest
      print("Range=", num_range)