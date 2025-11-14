phrase1 = input().split()
phrase2 = input().split()

set1 = set(phrase1)
set2 = set(phrase2)

inter = sorted(set1.intersection(set2))

print(" ".join(inter))
