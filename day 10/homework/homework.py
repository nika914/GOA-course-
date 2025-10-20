numbers = [10, 20, 30, 40, 50, 60]
sliced_numbers = numbers[2:5]
print(sliced_numbers)

numbers = [10, 30, 50, 20,]
sliced_numbers = numbers[0:3]
print(sliced_numbers)


numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
every_second = numbers[::2]
print(every_second)

letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g']
letters[0:3] = ['x', 'y', 'z']
print(letters)

values = [10, 20, 30, 40, 50, 60, 70]
last_three = values[-3:]
print(last_three)


word = input("goa course")
reversed_every_second = word[::-2]
print(reversed_every_second)




name = "book"
reversed_name = name[::-1]
if name == reversed_name:
 print('The given name is palindrome')   
else:
 print('The give name is not palindrome')
