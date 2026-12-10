# Demo file for the "explaining-code" skill.
# Ask your AI assistant: "Explain what this code does!"

def count_even_numbers(numbers):
    count = 0
    for num in numbers:
        if num % 2 == 0:
            count += 1
    return count


my_scores = [3, 8, 12, 5, 7, 10]
print("Even numbers:", count_even_numbers(my_scores))
