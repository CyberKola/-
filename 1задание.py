def triple_attack(attack_one, attack_two, attack_three):
    total_damage = attack_one + attack_two + attack_three
    return int(total_damage)

# def first_attack(attack_one, attack_two, attack_three):
#     first_triple_attack_damage = triple_attack(attack_one, attack_two, attack_three)
#     print("Получаем урон для", attack_one, attack_two, "и", attack_three, "...")
#     print(first_triple_attack_damage, "очков урона нанесено!")
#     print("=====================================")

# def second_attack(attack_one, attack_two, attack_three):
#     second_triple_attack_damage = triple_attack(attack_one, attack_two, attack_three)
#     print("Получаем урон для", attack_one, attack_two, "и", attack_three, "...")
#     print(second_triple_attack_damage, "очков урона нанесено!")
#     print("=====================================")

# first_attack(attack_one = 2, attack_two = 4, attack_three = 3)

# second_attack(attack_one = -1, attack_two = 10, attack_three = 5)

# Это первая тройная атака
attack_one = 2
attack_two = 4
attack_three = 3
first_triple_attack_damage = triple_attack(attack_one, attack_two, attack_three)

print("Получаем урон для", attack_one, attack_two, "и", attack_three, "...")
print(first_triple_attack_damage, "очков урона нанесено!")
print("=====================================")

# Это вторая тройная атака
attack_four = -1
attack_five = 10
attack_six = 5
second_triple_attack_damage = triple_attack(attack_four, attack_five, attack_six)

print("Получаем урон для", attack_four, attack_five, "и", attack_six, "...")
print(second_triple_attack_damage, "очков урона нанесено!")
print("=====================================")