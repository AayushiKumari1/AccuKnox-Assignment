# Assignment 1

## 1. Most Complex Python Code

[chatbot_service.py](https://github.com/AayushiKumari1/AI-Powered-DSA-Learning-Platform/blob/main/app/utils/chatbot_service.py)

It routes each request to a Gemini Flash or Pro model and gives hints in levels: pattern, approach, pseudocode, then code.

Related: [intent_model.py](https://github.com/AayushiKumari1/AI-Powered-DSA-Learning-Platform/blob/main/app/utils/intent_model.py)

A local TF-IDF and logistic regression classifier that decides which mentor mode a message needs.

## 2. Most Complex Database Code

Finova’s Razorpay webhook handling:

[razorpay.webhook.controller.tsx](https://github.com/AayushiKumari1/AI-Finance-SaaS-App/blob/main/backend/src/controllers/razorpay.webhook.controller.tsx)

[webhook-event.model.tsx](https://github.com/AayushiKumari1/AI-Finance-SaaS-App/blob/main/backend/src/models/webhook-event.model.tsx)

The webhook verifies the signature, then stores each event ID under a unique index so retried events are processed once. A failed event is removed so Razorpay’s retry can succeed, and a TTL index deletes old events after 30 days.

MongoDB aggregation pipelines for analytics are in [analytics.service.tsx](https://github.com/AayushiKumari1/AI-Finance-SaaS-App/blob/main/backend/src/services/analytics.service.tsx).