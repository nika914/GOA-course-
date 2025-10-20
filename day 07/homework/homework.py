# Python-ში ციკლები გამოიყენება იმისათვის, რომ გარკვეული მოქმედება განმეორდეს რამდენჯერმე.

# ორი ძირითადი ციკლის ტიპია: for და while

# --- for loop ---
# for ციკლი გამოიყენება მაშინ, როცა ზუსტად ვიცით რამდენჯერ უნდა შესრულდეს მოქმედება.
# მაგალითად, თუ გვინდა სიის თითოეული ელემენტი გამოვიტანოთ ეკრანზე:
numbers = [1, 2, 3, 4, 5]

for num in numbers:
    print(num)  # ეს კოდი შესრულდება იმდენჯერ, რამდენი ელემენტიც არის სიაში

# ანუ for loop გადადის ელემენტებზე ან რიცხვთა დიაპაზონზე (range) წინასწარ განსაზღვრული რაოდენობით.


# --- while loop ---
# while ციკლი გამოიყენება მაშინ, როცა ზუსტად არ ვიცით რამდენჯერ უნდა განმეორდეს მოქმედება.
# ის იმუშავებს მანამ, სანამ პირობა (condition) ჭეშმარიტია (True).

count = 0

while count < 5:        # სანამ count ნაკლებია 5-ზე
    print(count)
    count += 1          # ყოველ ჯერზე count იზრდება 1-ით

# როცა პირობა აღარ არის ჭეშმარიტი (count == 5), while ციკლი წყდება.

# --- შეჯამება ---
# for → გამოიყენება განსაზღვრული რაოდენობის გამეორებისთვის (მაგ. სიაზე, range-ზე).
# while → გამოიყენება მანამ, სანამ პირობა მართალია (შეიძლება გაუთავებლადაც იმუშაოს, თუ პირობა არასდროს გახდება False).


x = 1

while x != 100:
    x *= 2
    print(x)

i = 0

while i < 10:
    print(i)
    i += 1


for i in range(1, 11):
    if i == 7:
        break
    print(i)


    for i in range(1, 51):
     if i % 4 == 0:
        print(i)



        name = input("Enter your name: ")
lastname = input("Enter your lastname: ")
age = input("Enter your age: ")
country = input("Enter your country: ")

print(f"You are {name}")
print(f"Your lastname is {lastname}")
print(f"You are {age} years old")
print(f"You live in {country}")


i = 0
sum_even = 0

while i <= 100:
    if i % 2 == 0:
        sum_even += i
    i += 1

print("ლუწი რიცხვების ჯამი არის:", sum_even)




num = int(input("შეიყვანეთ რიცხვი: "))

factorial = 1
i = 1

while i <= num:
    factorial *= i
    i += 1

print(f"{num}-ის ფაქტორიალი არის {factorial}")


my_number = 7
user_number = int(input("შეიყვანეთ რიცხვი: "))

while user_number != my_number:
    if user_number > my_number:
        print("The number is too high, try again!")
    else:
        print("The number is too low, try again!")
    user_number = int(input("ცადეთ კიდევ ერთხელ: "))

print("You have guessed the number!")