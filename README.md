# AccuKnox AI Security Engineer Trainee: Assignment

**Candidate:** Aayushi Kumari
**Video walkthrough (4 min):** [add Google Drive link]

## Repository structure

| Folder | Contents |
| --- | --- |
| [`Assignment_1`](Assignment_1) | Python and SQLite scripts (Question_1, Question_2, Question_3) |
| [`Assignment_2`](Assignment_2) | LLM and AI fundamentals: self-rating, chatbot architecture, vector databases |
| [`Assignment_3`](Assignment_3) | Finova, the project I am proud of, and why it is hard |

## How to run Assignment 1

Python 3.8 or newer is needed. From the repo root:

```bash
pip install -r requirements.txt
cd Assignment_1/Question_1 && python main.py
cd ../Question_2 && python main.py
cd ../Question_3 && python main.py
```

| Question | Output |
| --- | --- |
| 1. API data retrieval and storage | `books.db`, and the books printed in the terminal |
| 2. Data processing and visualization | Average score in the terminal, and `student_scores.png` |
| 3. CSV data import to a database | `users.db`, inserted and skipped counts, and the table printed |

## Assumptions

**Assignment 1**
- **Question 1:** Open Library search API (public, no key). Query "python", first 10 results. A missing author is stored as "Unknown" and a missing year as NULL. Duplicates are ignored, so re-running is safe.
- **Question 2:** No scores API was specified, so student names come from the public JSONPlaceholder `/users` endpoint and demonstration scores are assigned in order. Any API returning `[{"name": "...", "score": 80}]` can be used by setting `SCORES_API_URL`.
- **Question 3:** `users.csv` has `name` and `email` columns. Emails are stored in lower case and must be unique. Invalid, incomplete and duplicate rows are skipped and reported by line number.

**Assignment 2:** The answers are high-level, and the vector database choice is for a hypothetical problem that I defined.

**Assignment 3:** Finova is my personal project.

## Most complex code (Assignment 1, questions 4 and 5)

**4. Most complex Python code**
[chatbot_service.py](https://github.com/AayushiKumari1/AI-Powered-DSA-Learning-Platform/blob/main/app/utils/chatbot_service.py) (EduMentor, a group project in which I built the AI part). It routes each request to a Gemini Flash or Pro model and gives hints in levels: pattern, approach, pseudocode, then code.

**5. Most complex database code**
Finova's Razorpay webhook handling (solo project): [razorpay.webhook.controller.tsx](https://github.com/AayushiKumari1/AI-Finance-SaaS-App/blob/main/backend/src/controllers/razorpay.webhook.controller.tsx) and [webhook-event.model.tsx](https://github.com/AayushiKumari1/AI-Finance-SaaS-App/blob/main/backend/src/models/webhook-event.model.tsx). The webhook verifies the signature, then stores each event ID under a unique index so retried events are processed once. A failed event is removed so Razorpay's retry can succeed, and a TTL index deletes old events after 30 days.
