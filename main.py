boys = ['Peter', 'Alex', 'John', 'Arthur', 'Richard'] # boys = ['Peter', 'Alex', 'John', 'Arthur', 'Richard', 'Michael']
girls = ['Kate', 'Liza', 'Kira', 'Emma', 'Trisha']

if len(boys) != len(girls):
    print("Предупреждение! Кто-то может остаться без пары!")
else:
    boys.sort()
    girls.sort()
    ideal_couples = dict(zip(boys, girls))
    print("Идеальные пары:")
    for boy, girl in ideal_couples.items():
        print(f"{boy} и {girl}")
