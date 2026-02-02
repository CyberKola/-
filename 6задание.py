# def cast_iceblast(wizard_level, start_mana):
#     damage = wizard_level * 2
#     new_mana = start_mana - 10
#     return damage, new_mana  # возвращаем два значения

def become_warrior(full_name, power):
    title = full_name + " the Warrior"
    return title, power 


def main():
    test("Frodo Baggins", 5)
    test("Bilbo Baggins", 10)
    test("Gandalf The Grey", 9000)


def test(input1, input2):
    result1, result2 = become_warrior(input1, input2)
    print(result1, "имеет уровень силы:", result2)


main()