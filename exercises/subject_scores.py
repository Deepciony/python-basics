subjects = []
while True:
    name = input(f"Subject# {len(subjects) + 1} Name ('end' to stop): ").strip()
    if name == "end":
        break
    subjects.append(name)

print(f"มีทั้งหมด {len(subjects)} วิชา {subjects}")
print("-" * 40)

scores = {name: float(input(f"คะแนนของวิชา {name} :")) for name in subjects}
for name, score in scores.items():
    print(f"{name}: {score}")
if scores:
    print(f"คะแนนเฉลี่ย: {sum(scores.values()) / len(scores):.2f}")
