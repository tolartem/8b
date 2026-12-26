# Погодуй єнота
# Автор: учитель
# Допомагав: ШІ-помічник

color("lightyellow")
picture("🦝")
title("Погодуй єнота Боба")

name = input("Як тебе звати?")
print("Привіт,", name)
print("Боб дуже голодний. Погодуй його тричі!")

food = 0

for i in range(3):
    answer = ask("Що дати Бобу?", "Піца", "Яблуко", "Шкарпетка")
    if answer == "Піца":
        picture("🍕")
        print("Ням! Боб щасливий.")
        food = food + 2
    elif answer == "Яблуко":
        picture("🍎")
        print("Хрум! Корисно, але мало.")
        food = food + 1
    else:
        picture("🧦")
        print("Фу! Боб таке не їсть.")
        food = fod - 1

print("Ситість Боба:", food)

if food >= 5:
    picture("🥳")
    print("Боб наївся і танцює!")
else:
    picture("😿")
    print("Боб ще голодний. Спробуй ще раз!")
