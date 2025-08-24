# Step 1: Create input.txt with at least 5 lines of text
with open("input.txt", "w") as f:
    f.write("Python is a powerful programming language.\n")
    f.write("It is widely used for web development, data science,\n")
    f.write("automation, artificial intelligence, and more.\n")
    f.write("The syntax of Python is simple and easy to learn.\n")
    f.write("Many beginners choose Python as their first language.\n")

# Step 2: Read the contents of input.txt
with open("input.txt", "r") as f:
    content = f.read()

# Step 3: Count the number of words
word_count = len(content.split())

# Step 4: Convert all text to uppercase
processed_text = content.upper()

# Step 5: Write processed text and word count to output.txt
with open("output.txt", "w") as f:
    f.write("=== PROCESSED TEXT ===\n")
    f.write(processed_text + "\n")
    f.write(f"\nWord Count: {word_count}\n")

# Step 6: Print success message
print("✅ File 'output.txt' has been created successfully!")