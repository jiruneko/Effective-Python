no_snack = ()

snack_calories = {
    "chips": 140,
    "popcorn": 80,
    "nuts": 190
}
items = list(snack_calories.items())
print(items)

item = ("Peanut butter", "Jelly")
first_item = item[0]
first_half = item[:1]
print(first_item)
print(first_half)

def bubble_sort(a):
    for _ in range(len(a)):
        for i in range(1, len(a)):
            if a[i] < a[i - 1]:
                temp = a[i]
                a[i] = a[i - 1]
                a[i - 1] = temp

names = ["pretzels", "carrots", "arugula", "bacon"]
bubble_sort(names)
print(names)

snacks = [("bacon", 350), ("donut", 240), ("muffin", 190)]
# for i in range(len(snacks)):
#     item = snacks[i]
#     name = item[0]
#     calories = item[1]
#     print(f"{i+1}: {name} has {calories} calories")
for rank, (name, calories) in enumerate(snacks, 1):
    print(f"{rank}: {name} has {calories} calories")