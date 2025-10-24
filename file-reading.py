# --- Method 1: Using read() ---
print("Method 1: Using read()")
file = open("example.txt", "r")
content = file.read()
print(content)
file.close()
print("-" * 50)

# --- Method 2: Using readline() ---
print("Method 2: Using readline()")
file = open("example.txt", "r")
line1 = file.readline()
line2 = file.readline()
print("Line 1:", line1.strip())
print("Line 2:", line2.strip())
file.close()
print("-" * 50)

# --- Method 3: Using readlines() ---
print("Method 3: Using readlines()")
file = open("example.txt", "r")
lines = file.readlines()
for line in lines:
    print(line.strip())
file.close()
print("-" * 50)

# --- Method 4: Using with open() (recommended way) ---
print("Method 4: Using with open()")
with open("example.txt", "r") as file:
    for line in file:
        print(line.strip())

print("-" * 50)
print("All file reading methods completed successfully.")