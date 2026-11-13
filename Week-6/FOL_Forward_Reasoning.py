
import re

print("======================================")
print("           BMSCE - AI LAB")
print("======================================")
print("Name : ASHISH KUMAR GUPTA")
print("USN  : 1WA24CS063")
print("Experiment: Forward Chaining")
print("======================================")

# ---------------- INPUT PROBLEM ----------------

print("\nEnter the problem statement")
print("(Type END to finish):\n")

lines = []

while True:
    line = input()
    if line.strip().upper() == "END":
        break
    lines.append(line)

statement = " ".join(lines)

# ---------------- EXTRACT INFORMATION ----------------

seller_match = re.search(
    r"sold\s+to\s+it\s+by\s+([A-Za-z]+)",
    statement, re.I
)

country_match = re.search(
    r"Country\s+([A-Za-z]+)",
    statement, re.I
)

seller = seller_match.group(1).capitalize() if seller_match else None
country = country_match.group(1).upper() if country_match else None

# ---------------- GENERATE FACTS ----------------

facts = []

if seller and re.search(r"American citizen", statement, re.I):
    facts.append(("American", seller))

if re.search(r"missile", statement, re.I):
    facts.append(("Missile", "T1"))

if country and re.search(r"enemy of America", statement, re.I):
    facts.append(("Enemy", country, "America"))

if country and re.search(r"has some missiles|owns.*missiles", statement, re.I):
    facts.append(("Owns", country, "T1"))

print("\n========== GENERATED FOL ==========")

print("\nFacts:")
for fact in facts:
    print(fact)

# ---------------- RULES ----------------

rules = [
    "Missile(x) -> Weapon(x)",
    "Enemy(x, America) -> Hostile(x)",
    f"Missile(x) AND Owns({country}, x) -> Sells({seller}, x, {country})",
    "American(p) AND Weapon(q) AND Sells(p,q,r) AND Hostile(r) -> Criminal(p)"
]

print("\nRules:")
for rule in rules:
    print(rule)

# ---------------- FORWARD CHAINING ----------------

print("\n========== EXECUTION ==========")

changed = True

while changed:

    changed = False

    # Rule 1 and Rule 2

    for fact in facts.copy():

        if fact[0] == "Missile":
            new = ("Weapon", fact[1])

            if new not in facts:
                facts.append(new)
                print("Derived:", new)
                changed = True

        if fact[0] == "Enemy":
            new = ("Hostile", fact[1])

            if new not in facts:
                facts.append(new)
                print("Derived:", new)
                changed = True

    # Rule 3

    for f1 in facts.copy():
        for f2 in facts.copy():

            if (f1[0] == "Missile" and
                f2[0] == "Owns" and
                f2[1] == country and
                f1[1] == f2[2]):

                new = ("Sells", seller, f1[1], country)

                if new not in facts:
                    facts.append(new)
                    print("Derived:", new)
                    changed = True

    # Rule 4

    for f1 in facts.copy():
        for f2 in facts.copy():
            for f3 in facts.copy():

                if (f1[0] == "American" and
                    f2[0] == "Weapon" and
                    f3[0] == "Sells"):

                    for f4 in facts.copy():

                        if (f4[0] == "Hostile" and
                            f1[1] == f3[1] and
                            f2[1] == f3[2] and
                            f4[1] == f3[3]):

                            new = ("Criminal", f1[1])

                            if new not in facts:
                                facts.append(new)
                                print("Derived:", new)
                                changed = True

# ---------------- FINAL RESULT ----------------

print("\n========== FINAL RESULT ==========")

goal = input(
    "\nEnter goal (e.g. Criminal(Robert)): "
).strip()

goal_match = re.fullmatch(
    r"([A-Za-z]+)\s*\(\s*([A-Za-z]+)\s*\)",
    goal
)

if goal_match:

    goal_fact = (
        goal_match.group(1),
        goal_match.group(2)
    )

    if goal_fact in facts:
        print("\nGoal is proved from the given statement.")
    else:
        print("\nGoal cannot be proved from the given statement.")

else:
    print("\nInvalid goal format.")

print("======================================")
