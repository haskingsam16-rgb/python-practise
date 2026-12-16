#1
balance = 20000
fare = 3400
trips = ["home-university", "university-bazaar", "bazaar-gym", "gym-home"]

trips_taken = 0
spent = 0

for trip in trips:
    if balance >= fare:
        balance -= fare
        spent += fare
        trips_taken += 1
        print(f"{trip}: -{fare}, balance {balance}")
    else:
        print(f"Not enough balance for {trip}!")
        break

print(f"End of day. Trips: {trips_taken}, spent: {spent} so'm")

#2
scores = [78, 45, 92, 61, 38, 85, 70]
pass_mark = 60

passed = 0
failed = 0
highest = scores[0]
total = 0

for score in scores:
    if score >= pass_mark:
        passed += 1
    else:
        failed += 1

    if score > highest:
        highest = score

    total += score

average = round(total / len(scores), 1)

print(f"Passed: {passed}, Failed: {failed}")
print(f"Highest score: {highest}")
print(f"Average: {average}")

#3
products = ["tomatoes", "beef", "rice", "bread", "apples"]
prices = [12000, 95000, 18000, 4000, 15000]

total = 0
max_price = prices[0]
max_product = products[0]
cheap_items = []

for i in range(len(products)):
    item = products[i]
    price = prices[i]
    print(f"{item} - {price}")

    total += price

    if price > max_price:
        max_price = price
        max_product = item

    if price < 20000:
        cheap_items.append(item)

print(f"Total: {total} so'm")
print(f"Most expensive: {max_product}")
print(f"Under 20000: {', '.join(cheap_items)}")

#4
passwords = ["qwerty", "Tash2026!", "a1", "KattaQurgon99"]

for pwd in passwords:
    if len(pwd) < 8:
        print(f"{pwd} -> WEAK (shorter than 8)")
        continue

    has_digit = False
    has_upper = False

    for char in pwd:
        if char.isdigit():
            has_digit = True
        if char.isupper():
            has_upper = True

    if not has_digit:
        print(f"{pwd} -> WEAK (no digit)")
    elif not has_upper:
        print(f"{pwd} -> WEAK (no uppercase)")
    else:
        print(f"{pwd} -> STRONG")

#5
temps = [-2, 1, 4, 3, -1, 0, 5]

warmest_temp = temps[0]
warmest_day = 1
coldest_temp = temps[0]
coldest_day = 1

below_zero = 0
above_zero = []

for i in range(len(temps)):
    day = i + 1
    t = temps[i]

    if t > warmest_temp:
        warmest_temp = t
        warmest_day = day

    if t < coldest_temp:
        coldest_temp = t
        coldest_day = day

    if t < 0:
        below_zero += 1
    elif t > 0:
        above_zero.append(t)

print(f"Warmest: day {warmest_day} ({warmest_temp}°C), Coldest: day {coldest_day} ({coldest_temp}°C)")
print(f"Days below zero: {below_zero}")
print(f"Above zero: {above_zero}")

#6
contacts = {"Aziz": "+998901112233", "Malika": "+998935554411"}

def add_contact(name, number):
    contacts[name] = number
    print(f"Added: {name}")

def find_contact(name):
    if name in contacts:
        print(f"{name}: {contacts[name]}")
    else:
        print(f"{name}: Not found")

def show_all():
    print(f"--- All contacts ({len(contacts)}) ---")
    for name, number in contacts.items():
        print(f"{name}: {number}")

add_contact("Dilshod", "+998977778899")
find_contact("Malika")
find_contact("Javlon")
show_all()

#7
def convert(amount_usd, rate):
    return int(amount_usd * rate)

def convert_back(amount_uzs, rate):
    return round(amount_uzs / rate, 2)

customers = [("Umid", 100), ("Sevara", 250), ("Botir", 40)]
today_rate = 12650

for name, usd in customers:
    uzs = convert(usd, today_rate)
    print(f"{name}: {usd} USD = {uzs} so'm")

#8
words = {
    "olma": "apple",
    "kitob": "book",
    "quyosh": "sun",
    "daryo": "river"
}

answers = {
    "olma": "apple",
    "kitob": "notebook",
    "quyosh": "sun",
    "daryo": "sea"
}

score = 0

for uz, en in words.items():
    user_ans = answers.get(uz, "")
    if user_ans == en:
        print(f"{uz} -> {user_ans} ✓")
        score += 1
    else:
        print(f"{uz} -> {user_ans} ✗ (correct: {en})")

percent = int((score / len(words)) * 100)
print(f"Score: {score}/{len(words)} ({percent}%)")



#10
attendance = {
    "Aziza": [1, 1, 0, 1, 1],
    "Bekzod": [1, 0, 0, 1, 0],
    "Kamola": [1, 1, 1, 1, 1]
}

perfect_students = []

for student, days in attendance.items():
    present = 0
    for d in days:
        present += d

    percent = int((present / len(days)) * 100)
    flag = "WARNING" if percent < 80 else ""
    print(f"{student}: {percent}% {flag}".strip())

    if percent == 100:
        perfect_students.append(student)

print(f"Perfect attendance: {', '.join(perfect_students)}")

#11
def analyze(text):
    words = text.lower().split()
    longest = ""
    counts = {}

    for w in words:
        if len(w) > len(longest):
            longest = w
        counts[w] = counts.get(w, 0) + 1

    print(f"Words: {len(words)}")
    print(f"Longest word: {longest}")
    print(f"Counts: {counts}")


analyze("Bu yil qish sovuq keldi lekin bu yil qor kam")

#12
def fare(km, minutes, is_night):
    total = 5000 + (2000 * km) + (300 * minutes)
    if is_night:
        total *= 1.5
    return int(round(total, -2))

rides = [
    (7, 18, False),
    (12, 25, True),
    (3, 9, False)
]

for i, (km, mins, night) in enumerate(rides, start=1):
    time_label = "night" if night else "day"
    cost = fare(km, mins, night)
    print(f"Ride {i}: {km} km, {mins} min, {time_label} -> {cost} so'm")






#15
stock = {
    "cola": {"price": 10000, "qty": 24},
    "pepsi": {"price": 9500, "qty": 0},
    "suv": {"price": 2000, "qty": 150}
}

def sell(name, qty):
    if name not in stock:
        print(f"{name} is not in stock")
        return
    if stock[name]["qty"] >= qty:
        stock[name]["qty"] -= qty
        print(f"Sold {qty} {name}")
    else:
        print(f"Cannot sell {qty} {name} - only {stock[name]['qty']} left")

def restock(name, qty):
    if name in stock:
        stock[name]["qty"] += qty
        print(f"Restocked {name} +{qty}")

def report():
    print("--- INVENTORY ---")
    total_value = 0
    for name, info in stock.items():
        qty = info["qty"]
        price = info["price"]
        value = qty * price
        total_value += value
        status = " [OUT OF STOCK]" if qty == 0 else ""
        print(f"{name}: {qty} pcs x {price} = {value}{status}")
    print(f"Total value: {total_value} so'm")

sell("cola", 2)
sell("pepsi", 5)
restock("pepsi", 12)
report()
