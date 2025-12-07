import re

# Step 1: Read text from input.txt
with open("input.txt", "r") as file:
    data = file.read()

# Step 2: Pattern to extract emails
pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"

emails = re.findall(pattern, data)

# Step 3: Print on terminal
print("Extracted Emails:")
for email in emails:
    print(email)

# Step 4: Save into output.txt
with open("output.txt", "w") as out:
    for email in emails:
        out.write(email + "\n")