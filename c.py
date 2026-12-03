import random


count = 0
count1 = 0
stop = ""
stop1 = ''
name = input("напишите ваше имя 1 ")
name1 = input('напишите ваше имя ')
loser = ""
loser1 = ""
while count <= 22 and "stop" not in stop:
    
    first = random.randint(6,13)
    print(f"Ваше число: {first}")
    count += first
    stop = input("Хотите ли вы продолжить игру? Если нет напишите: stop ")
    if count >= 21:
        print("вы прогиграли")
        loser = "1"
        break
    
while count <= 22 and "stop" not in stop1 and loser != "1":
    second = random.randint(6,13)
    print(f"Ваше число: {first}")
    count1 += first
    stop1 = input("Хотите ли вы продолжить игру? Если нет напишите: stop ")
    if count1 >= 21:
        print("вы прогиграли")
        loser1 = '1'
        break
    
if count >= count1 and loser != "1":
    print(f"победил {name}")
elif count1 >= count and loser1 != "1":
    print(f"победил {name1}")

