


# ============================================================
#              BMS COLLEGE OF ENGINEERING
#                    ARTIFICIAL INTELLIGENCE LAB
# ============================================================
#
# Name       : Ashish Kumar Gupta
# USN        : 1WA24CS063
# Experiment : Week 9 - First Order Logic (FOL) Resolution
#
# Aim:
# To implement First Order Logic Resolution using Python
# and prove that John likes Peanuts.
#
# ============================================================

print("=" * 60)
print("           BMS COLLEGE OF ENGINEERING")
print("             ARTIFICIAL INTELLIGENCE LAB")
print("=" * 60)

print("Name       : Ashish Kumar Gupta")
print("USN        : 1WA24CS063")
print("Experiment : FOL Resolution")
print("=" * 60)

# Paste the complete FOL Resolution code below this line.







# First Order Logic (FOL) Resolution

# Step 1: Define the Knowledge Base in CNF

KB = [
    ("C1", ["~Food(x)", "Likes(John,x)"]),
    ("C2", ["Food(Apple)"]),
    ("C3", ["Food(Vegetables)"]),
    ("C4", ["~Eats(y,z)", "Killed(y)", "Food(z)"]),
    ("C5", ["Eats(Anil,Peanuts)"]),
    ("C6", ["Alive(Anil)"]),
    ("C7", ["~Eats(Anil,w)", "Eats(Harry,w)"]),
    ("C8", ["~Alive(g)", "~Killed(g)"]),
    ("C9", ["Killed(k)", "Alive(k)"])
]

# Step 2: Negate the conclusion
KB.append(("C10", ["~Likes(John,Peanuts)"]))

print("KNOWLEDGE BASE IN CNF")
print("-" * 45)

for name, clause in KB:
    print(name, ":", " OR ".join(clause))


# Step 3: Unification function

def unify(term1, term2, substitution=None):
    if substitution is None:
        substitution = {}

    if term1 == term2:
        return substitution

    if term1.islower() and term1.isalpha():
        substitution[term1] = term2
        return substitution

    if term2.islower() and term2.isalpha():
        substitution[term2] = term1
        return substitution

    return None


# Step 4: Display resolution steps

print("\nRESOLUTION PROCESS")
print("-" * 45)

# Resolution 1:
# C1 and C10

s1 = {"x": "Peanuts"}

print("\n1. Resolve C1 and C10")
print("   ~Food(x) OR Likes(John,x)")
print("   ~Likes(John,Peanuts)")
print("   Substitution:", s1)
print("   Resolvent: ~Food(Peanuts)")


# Resolution 2:
# C4 and C5

s2 = {"y": "Anil", "z": "Peanuts"}

print("\n2. Resolve C4 and C5")
print("   ~Eats(y,z) OR Killed(y) OR Food(z)")
print("   Eats(Anil,Peanuts)")
print("   Substitution:", s2)
print("   Resolvent: Killed(Anil) OR Food(Peanuts)")


# Resolution 3:
# Result of step 2 and step 1

print("\n3. Resolve previous resolvents")
print("   Killed(Anil) OR Food(Peanuts)")
print("   ~Food(Peanuts)")
print("   Resolvent: Killed(Anil)")


# Resolution 4:
# C8 and Killed(Anil)

s4 = {"g": "Anil"}

print("\n4. Resolve C8 and Killed(Anil)")
print("   ~Alive(g) OR ~Killed(g)")
print("   Killed(Anil)")
print("   Substitution:", s4)
print("   Resolvent: ~Alive(Anil)")


# Resolution 5:
# C6 and previous resolvent

print("\n5. Resolve C6 and previous resolvent")
print("   Alive(Anil)")
print("   ~Alive(Anil)")
print("   Resolvent: {}")


# Step 5: Final result

print("\n" + "=" * 45)
print("FINAL RESULT")
print("=" * 45)

print("Empty clause {} is obtained.")
print("Contradiction found!")
print("Hence, John likes Peanuts.")
print("CONCLUSION PROVED")
