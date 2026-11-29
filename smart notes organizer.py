
# ================================
# SMART NOTES ORGANIZER
# ================================

# ---------- SETUP (given to you) ----------
sample_notes = [
    "IMPORTANT: Complete Python homework\n",
    "TODO: Revise file handling concepts\n",
    "NOTE: read(n) previews characters\n",
    "IMPORTANT: Submit assignment today\n",
    "SKIP: This line is not needed\n",
    "NOTE: readlines() stores lines in a list\n",
    "TODO: Practise loops with files\n",
]

file = open("class-notes.txt", "w")
file.writelines(sample_notes)
file.close()
print("Sample file 'class-notes.txt' created.")


# ---------- PART 1: read(40) ----------
print("\nPART 1: Preview with read(40)")

file = open("class-notes.txt", "r")
print(file.read(40))
file.close()


# ---------- PART 2: readlines() ----------
print("\nPART 2: readlines()")

file = open("class-notes.txt", "r")
lines = file.readlines()
file.close()

print("Total lines:", len(lines))

for i, line in enumerate(lines, start=1):
    print(i, "->", line.strip())


# ---------- PART 3: loop line by line ----------
print("\nPART 3: Loop line by line")

file = open("class-notes.txt", "r")

for line in file:
    print("Reading:", line.strip())

file.close()


# ---------- PART 4: filter with a condition ----------
print("\nPART 4: Filter with a condition")

kept = 0
skipped = 0

file = open("class-notes.txt", "r")

for line in file:
    if line.startswith("SKIP"):
        print("Skipped:", line.strip())
        skipped += 1
    else:
        print("Kept:", line.strip())
        kept += 1

file.close()

print("Total kept:", kept)
print("Total skipped:", skipped)


# ---------- PART 5: copy selected lines ----------
print("\nPART 5: Copy selected lines to a new file")

file = open("class-notes.txt", "r")
lines = file.readlines()
file.close()

new_file = open("organized-notes.txt", "w")

copied = 0

for line in lines:
    if line.startswith("IMPORTANT") or line.startswith("TODO"):
        new_file.write(line)
        copied += 1

new_file.close()

print("Lines copied:", copied)


# ---------- PART 6: show the result ----------
print("\nPART 6: Organized notes")

file = open("organized-notes.txt", "r")

for line in file:
    print(line.strip())

file.close()

print("\nSMART NOTES ORGANIZER COMPLETED!")
