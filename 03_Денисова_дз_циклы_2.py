#1
namber = int(input('введите число от 1 до 12: '))
a=1
for i in range(0,10):
    print(a, '*', namber, '=', a*namber)
    a+=1

#2
answer = input('в каком направление хотите вести счёт?(прямой/обратный): ').strip()
if answer.lower() == 'прямой':
    namber = int(input('введите число больше единицы: '))
    for i in range(1, namber+1):
        print(i)
elif answer.lower() == 'обратный':
    namber = int(input('введите число меньше 20: '))
    for i in range(20, namber-1, -1):
        print(i)
else:
    print("I don't understand")
#3
namber = int(input('введите число: '))
while namber<5:
    namber = int(input('введите число: '))
print('The last number you entered was a', namber)