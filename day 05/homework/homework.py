# for loop არის ერთ-ერთი ყველაზე გამოყენებადი ლუპი, რომელიც გვაძლევს საშუალებას
# მისი გამოყენება სასარგებლოა მაშინ, როცა ჩვენ ვიცით, რომ უნდა გავაკეთოთ რაღაც






for i in range(16): #range(16) გვაძლევს რიცხვებს 0 დან 15 მდე ჯამში გამოდის 16 

    print("nika khachidze")




for i in range(1, 11): #range(1, 11)  
    print(i) 






# AND მხოლოდ მაშინ იქნება შედეგი True, თუ ორივე არის True
print(True and True)   #True რადგან ორივე არის True
print(True and False)  #False რადგან მეორე არის False
print(False and True)  #False რადგან პირველი არის False
print(False and False) #False რადგან ორივე არის False

# OR მხოლოდ მაშინ იქნება შედეგი False, თუ ორივე არის False
print(True or True)    #True რადგან ორივე არის True
print(True or False)   #True რადგან პირველი  არის True
print(False or True)   #True რადგან მეორე არის True
print(False or False)  #False რადგან ორივე არის False

# AND და OR ერთად აქ, AND ოპერატორი პირველად მოქმედებს, რადგან ის უფრო მაღლა დგას პრიორიტეტით
print(True and False or False or True)  # True, რადგან:
#"True and False" იქნება False
#შემდეგ "False or False" იქნება False
#საბოლოოდ "False or True" იქნება True ამიტომ საბოლოო შედეგია True 
