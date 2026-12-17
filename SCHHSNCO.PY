import array as arr

snack_box1 = {"popcorn", "mango juice", "granola bar", "popcorn", "grapes"}
snack_box2 = {"granola bar", "crackers", "mango juice", "crackers", "yogurt"}

print("--- Step 1: Initial Snack Boxes ---")
print("Box 1:", snack_box1)
print("Box 2:", snack_box2)
print()

snack_box1.add("banana")
print("--- Step 2: After Adding Banana to Box 1 ---")
print("Updated Box 1:", snack_box1)
print()

common_snacks = snack_box1.intersection(snack_box2)
all_unique_snacks = snack_box1.union(snack_box2)
print("--- Step 3: Shared & Combined Snacks ---")
print("Snacks in both boxes:", common_snacks)
print("All unique snacks combined:", all_unique_snacks)
print()

snack_counts = arr.array('i', [5, 8, 4, 8])
print("--- Step 4: Initial Snack Counts ---")
print("Counts array:", snack_counts)
print()

snack_counts.insert(0, 3)
snack_counts.append(9)
print("--- Step 5: After Adding Counts (Start & End) ---")
print("Updated counts array:", snack_counts)
print()

count_of_8 = snack_counts.count(8)
snack_counts.reverse()
print("--- Step 6: Count & Reverse Array ---")
print("Number of times 8 appears:", count_of_8)
print("Reversed counts array:", snack_counts)
print()

print("=========================================")
print("    FINAL SCHOOL SNACK COUNTER SUMMARY   ")
print("=========================================")
print("Snack Box 1:", snack_box1)
print("Snack Box 2:", snack_box2)
print("Shared Snacks:", common_snacks)
print("Total Unique Snack Types:", len(all_unique_snacks))
print("Final Counts (Reversed):", snack_counts)
print("Total Snacks Overall:", sum(snack_counts))
print("=========================================")