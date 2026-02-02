def curse(weapon_damage):
    lesser_cursed_damage = weapon_damage * 0.9
    greater_cursed_damage = weapon_damage * 0.75
    return lesser_cursed_damage, greater_cursed_damage

def test(weapon_damage):
    print("Базовый урон оружия:", float(weapon_damage))
    print("Накладываем проклятие...")
    lesser_cursed, greater_cursed = curse(weapon_damage)
    print("С малым проклятием урон:", float(lesser_cursed), "ед.")
    print("С большим проклятием урон:", float(greater_cursed), "ед.")
    print("=====================================")


def main():
    test(100)
    test(500)
    test(1000)


main()