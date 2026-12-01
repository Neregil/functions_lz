import math

def RSizLen_circle(R:int):
    L=math.pi*R*2
    S=math.pi*R*R
    return L,S

def main():
    R=int(input("Введите радиус числа: "))
    L,S=RSizLen_circle(R)
    print(f"Длинна окружности: {L}")
    print(f"Площадь окружности: {S}")
main()