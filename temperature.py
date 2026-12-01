def CelToFar(C:int):
    F=C*1.8+32
    return F

def main():
    C=int(input("Введите градус в цельсиях: "))
    print(f"Градус в фаренгейтах равен: {CelToFar(C)}")
main()