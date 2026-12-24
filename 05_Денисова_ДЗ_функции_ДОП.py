#1. Определите подпрограмму, которая предлагает пользователю ввести число и сохраняет его в переменной `num`. Определите другую подпрограмму, которая использует значение `num` и проводит отсчет от 1 до этого числа.
def get_number():
    num = int(input("Введите число: "))
    return num

def count_to(num):
    for i in range(1, num + 1):
        print(i)

number = get_number()
count_to(number)
