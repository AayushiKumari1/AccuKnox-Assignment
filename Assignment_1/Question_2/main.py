"""
Problem 2: Data processing and visualization.
Fetch student data from an API, calculate the average test score and draw a bar chart.

Assumptions:
- Since no specific API for student test scores was provided, I have considered two possible cases:
    1.If a scores API URL is provided, student names and scores are fetched directly from that API.
    2.If no scores API URL is provided, student details are fetched from the public JSONPlaceholder /users API. 
- Since this API does not provide test scores, sample scores are assigned to the students for demonstration purposes.
- Records with a missing student name or an invalid/non-numeric score are skipped.

The bar chart is saved as student_scores.png and is also displayed on the screen.
"""

import requests
import matplotlib.pyplot as plt

SCORES_API_URL = ""  
USERS_API_URL = "https://jsonplaceholder.typicode.com/users"

DEMO_SCORES = [85, 90, 75, 95, 80, 88, 78, 92, 84, 89]

def get_json(url):

    response = requests.get(url, timeout=15)
    response.raise_for_status()
    data = response.json()

    if not isinstance(data, list):
        raise ValueError("Unexpected API response (expected a JSON list)")
    return data

def fetch_students():

    try:
        if SCORES_API_URL:

            rows = get_json(SCORES_API_URL)
            students = []

            for row in rows:
                name, score = row.get("name"), row.get("score")

                if name and isinstance(score, (int, float)):
                    students.append({"name": name, "score": score})

            return students

        users = get_json(USERS_API_URL)

        return [
            {"name": user.get("name", "Unknown"), "score": score}
            for user, score in zip(users, DEMO_SCORES)
        ]
    
    except (requests.RequestException, ValueError) as error:
        print("API Error:", error)
        return []


def calculate_average(students):
    return sum(s["score"] for s in students) / len(students)


def display_scores(students):

    print("\nSTUDENT TEST SCORES")
    print("-" * 45)
    
    for s in students:
        print(f"Name: {s['name']:<25}Score: {s['score']}")


def generate_chart(students, average):

    names = [s["name"] for s in students]
    scores = [s["score"] for s in students]

    plt.figure(figsize=(12, 6))
    bars = plt.bar(names, scores, color="#3b7ddd")
    plt.axhline(y=average, color="red", linestyle="--", label=f"Average: {average:.2f}")

    for bar, score in zip(bars, scores):
        plt.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 1,
                 str(score), ha="center")

    plt.xlabel("Students")
    plt.ylabel("Test Scores")
    plt.title("Student Test Score Analysis")
    plt.ylim(0, max(100, max(scores) + 10))
    plt.xticks(rotation=30, ha="right")
    plt.legend()
    plt.tight_layout()

    plt.savefig("student_scores.png", dpi=150)
    print("\nChart saved as student_scores.png")
    plt.show()


def main():

    students = fetch_students()

    if not students:
        print("No student data available.")
        return

    display_scores(students)
    average = calculate_average(students)
    print("\nAverage Test Score:", round(average, 2))
    generate_chart(students, average)


if __name__ == "__main__":
    main()