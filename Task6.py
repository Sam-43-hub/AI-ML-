list = [12, 14, 15, 53, 32, 9 , 18]
i = 0
Lar = list[0]
for i in range(len(list)):
    if list[i]> Lar:
        Lar = list[i]
    i = i + 1

SecLar = list[0]
for i in range(len(list)):
    if list[i]> SecLar and list[i] < Lar:
        SecLar = list[i]
    
    i = i + 1
print("second largest number is: ", SecLar)