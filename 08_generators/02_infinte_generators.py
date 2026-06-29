def infinite_gen():
    count = 1
    while True:
        yield f"Refill #{count}"
        count += 1


refill = infinite_gen()
user2 = infinite_gen()

for _ in range(5):
    print(next(refill))
for _ in range(6):
    print("user2", next(user2))


print("user2vc", next(user2))
