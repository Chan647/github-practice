import random

num = int(input("원하는 횟수 입력 : "))

for i in range(num) :
    lotto = random.sample(list(range(1,46)),6)
    lotto.sort()
    print(lotto)
