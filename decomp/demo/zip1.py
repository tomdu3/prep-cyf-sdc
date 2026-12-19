names = ["Alice", "Bob", "Charlie"]
scores = [95, 88]

for name, score in zip(names, scores, strict=True):
    print(f"{name}: {score}")
