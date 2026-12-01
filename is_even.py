def Chet(A:int):
    if A%2==0: B=0
    else: B=1
    return B
def main():
    A=int(input("Введите целое число: "))
    chet=Chet(A)
    if(chet==0): print("Число чётное")
    else: print("Число нечётное")
main()