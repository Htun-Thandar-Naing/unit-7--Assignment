# Step 1: Create a list of feedback messages
feedback_list = [
    "The presenter was great and informative.",
    "The workshop was useful and interesting.",
    "The room was cold but the presentation was great."
]

# Step 2: Write feedback messages to a file
with open("feedback.txt", "w") as file:
    for feedback in feedback_list:
        file.write(feedback + "\n")

print("Feedback messages saved successfully.")

# Step 3: Read all feedback messages
print("\nOriginal Feedback:")

with open("feedback.txt", "r") as file:
    for line in file:
        print(line.strip())

# Step 4: Append one more feedback message
new_feedback = "The presenter explained everything clearly."

with open("feedback.txt", "a") as file:
    file.write(new_feedback + "\n")

# Step 5: Read the updated feedback list
print("\nUpdated Feedback:")

with open("feedback.txt", "r") as file:
    for line in file:
        print(line.strip())