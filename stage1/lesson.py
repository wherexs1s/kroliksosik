import random
result = False

var = input('Введите "орел" или "решка":')
var = 1 if var == 'орел'  else 0
cast = random.randint(0,1)
if var == cast:
    result = True
    print("Победа!")
else:
    result = False
    print("Поражение!")
