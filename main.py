if len(boys) != len(girls):
    print("Предупреждение! Кто-то может остаться без пары!")
else:
    boys.sort()
    girls.sort()
    ideal_couples = dict(zip(boys, girls))
    print("Идеальные пары:")
    for boy, girl in new_couples.items():
        print(f"{boy} и {girl}")
