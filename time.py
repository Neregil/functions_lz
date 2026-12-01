def SecInHMS(H:int,M:int,S:int):
    Sec=H*3600+M*60+S
    return Sec
def main():
    H,M,S=input("Введите часы минуты и секунды через пробел: ").split('-')
    Sec=SecInHMS(int(H),int(M),int(S))
    print(f"Секунд: {Sec}")
main()