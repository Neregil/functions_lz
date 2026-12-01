def Chet(A:int):
    if A%2==0: return "Число чётное"
    else: return "Число нечётное"

def main():
    A=int(input("Введите целое число: "))
    print(Chet(A))
    
main()