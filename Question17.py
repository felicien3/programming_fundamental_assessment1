grades = {"John": 65, "Mary": 45, "Peter": 80, "Lucy": 55}

print("Students who scored above 50:")
for name, score in grades.items():
    if score > 50:
        print(name)
