def IsPrime(A:int):
    if A<=1: return "Не простое"
    if A==2 or A==3: return "Простое"
    if A%2==0 or A%3==0: return "Не простое"
    for i in range (5,int(A**0.5),2):
        if A%i==0: return "Не простое"
    return "Простое"
def main():
    A=int(input("Введите натуральное число: "))
    print(IsPrime(A))
main()
