score = 0

print("Welcome to the General Knowledge Quiz!")
print("--------------------------------------")

# Question 1
answer = input("1. What is the capital of Nigeria? ")

if answer.lower() == "abuja":
    print("Correct!\n")
    score += 1
else:
    print("Wrong! The correct answer is Abuja.\n")

# Question 2
answer = input("2. How many continents are there in the world? ")

if answer == "7":
    print("Correct!\n")
    score += 1
else:
    print("Wrong! The correct answer is 7.\n")

# Question 3
answer = input("3. What did the Greeks call themselves in ancient times? ")

if answer.lower() == "hellenes":
    print("Correct!\n")
    score += 1
else:
    print("Wrong! The correct answer is hellenes.\n")

# Final Score
print("--------------------------------------")
print("Quiz Completed!")
print("Your final score is:", score, "/3")