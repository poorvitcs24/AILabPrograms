
# Resolution in First Order Logic
# Prove: John likes peanuts

def resolve(c1, c2):
    """Resolve two clauses containing complementary literals."""

    for literal in c1:
        complement = literal[1:] if literal.startswith("~") else "~" + literal

        if complement in c2:
            resolvent = [x for x in c1 if x != literal]
            resolvent += [x for x in c2 if x != complement]

            # Remove duplicate literals
            resolvent = list(dict.fromkeys(resolvent))
            return resolvent

    return None


# Knowledge Base (Ground instances of FOL clauses)

C1 = ["~Food(Peanuts)", "Likes(John,Peanuts)"]

C2 = ["~Eats(Anil,Peanuts)",
      "Killed(Anil)",
      "Food(Peanuts)"]

C3 = ["~Alive(Anil)", "~Killed(Anil)"]

C4 = ["Eats(Anil,Peanuts)"]

C5 = ["Alive(Anil)"]

# Negation of the query
C6 = ["~Likes(John,Peanuts)"]

print("RESOLUTION PROOF")
print("-----------------------------")

# Step 1: Resolve C2 and C4
R1 = resolve(C2, C4)
print("Step 1: C2 + C4 =", R1)

# Step 2: Resolve C3 and C5
R2 = resolve(C3, C5)
print("Step 2: C3 + C5 =", R2)

# Step 3: Resolve R1 and R2
R3 = resolve(R1, R2)
print("Step 3: R1 + R2 =", R3)

# Step 4: Resolve C1 and R3
R4 = resolve(C1, R3)
print("Step 4: C1 + R3 =", R4)

# Step 5: Resolve R4 and negated query C6
R5 = resolve(R4, C6)
print("Step 5: R4 + C6 =", R5)

print("-----------------------------")

if R5 == []:
    print("Empty clause obtained!")
    print("Query proved: John likes peanuts.")
else:
    print("Resolution failed.")
