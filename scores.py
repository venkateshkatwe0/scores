# scores.py
# Program to process an array of scores and calculate the sum and average

import sys

def calculate_sum_and_average(scores):
    """Return the total sum and average of the scores."""
    total = sum(scores)
    average = total / len(scores)
    return total, average

if __name__ == "__main__":
    print("=== Scores Processor (Sum & Average) ===")
    try:
        if len(sys.argv) > 1:
            # Case 1: Scores passed as command-line arguments (CLI/Jenkins)
            scores = [float(x) for x in sys.argv[1:]]
        else:
            # Case 2: No arguments — use default scores
            scores = [85, 90, 78, 92]

        print("\n=== Program Parameter ===")
        print("Input Scores:", scores)

        # Validate that at least one score is provided
        if len(scores) == 0:
            print("\nError: Please provide at least one score!")
            sys.exit(1)

        # Calculate sum and average
        total, avg = calculate_sum_and_average(scores)

        print(f"\nTotal Score: {total}")
        print(f"Average Score: {avg:.2f}")

    except ValueError:
        print("Error: All inputs must be valid numbers.")
    except Exception as e:
        print("An error occurred:", e)