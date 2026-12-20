# Assignment 2

## 1. Self-Rating

A = Can code independently  
B = Can code under supervision  
C = Little or no understanding

| Area | Rating | Basis |
|---|---|---|
| LLM | B | I have built an LLM app (EduMentor) that routes between Gemini models and keeps chat memory in a database, and I am currently learning agentic AI. I have not trained or fine-tuned a model. |
| AI (Agents, RAG) | B | I can wire up retrieval and tool-calling flows with an SDK. I am still learning evaluation and guardrails. |
| Machine Learning | B | I know the vocabulary and have trained and evaluated basic models myself, such as the TF-IDF and Logistic Regression intent classifier in EduMentor. I have not built large or deep models. |
| Deep Learning | C | I understand transformers conceptually, but I have not implemented one. |

## 2. Key Architectural Components of an LLM-Based Chatbot

![LLM Chatbot Architecture](LLM_Chatbot_Architecture.png)

### 1. User Interface (Frontend)
Allows users to enter questions and view the chatbot's responses. It can be built with React or other frontend technologies.
 
### 2. Backend / API Layer
Connects the frontend with the LLM. It receives user messages, handles authentication, processes requests, and sends the generated response back to the frontend.
 
### 3. Conversation Memory
The chatbot stores previous conversations in a database so that it can remember what the user discussed earlier. Recent messages are stored directly.

### 4. Retrieval (RAG)
RAG helps the chatbot find relevant information from stored documents. Documents are divided into smaller parts, converted into numerical representations called embeddings, and stored in a vector database. When a user asks a question, the system searches for related information and retrieves the most relevant parts to help the LLM generate an answer.

### 5. Prompt Builder
The prompt builder combines the chatbot's instructions, previous conversation, retrieved information, and the user's current question. This information is sent together to the LLM.

### 6. LLM Model
The LLM is the main component that understands the user's question and generates a suitable response. The generated response is sent back through the backend and displayed to the user through the frontend.

### 7. Logging and Evaluation
This component monitors the chatbot's performance by tracking response time, API usage, errors, and user feedback. It helps identify issues and improve the quality of responses.

### High-Level Working Approach

1. **User Input:** The user enters a question through the chatbot interface.
2. **Request Processing:** The backend receives the question and processes the request.
3. **Context Retrieval:** The system collects previous conversation history and, if required, retrieves relevant information from stored documents.
4. **Prompt Preparation:** The user's question and collected information are combined into a prompt.
5. **LLM Processing:** The prompt is sent to an LLM such as Gemini, GPT, or Llama, which understands the input and generates a response.
6. **Response Delivery:** The backend receives the generated response and displays it to the user.
7. **Data Storage:** The conversation can be stored in a database for future reference.

## 3. Vector Databases

### What is a Vector Database?

A vector database is a type of database that stores information in the form of numerical values called vectors or embeddings.

These embeddings represent the meaning of text, images, or documents. A vector database helps find information based on meaning rather than only matching exact words.

Unlike traditional databases that rely on exact keyword matching, vector databases perform similarity searches to retrieve information based on meaning.

### Hypothetical Application: AI-Powered Customer Support Chatbot

**Problem Statement:**

Consider an e-commerce application where customers frequently ask questions about:

- Order tracking and delivery.
- Product details and availability.
- Return and refund policies.
- Cancellation policies.

Instead of manually answering every query, we can develop an AI-powered customer support chatbot using an LLM and a vector database.

### Which Vector Database Would I Choose?

I will choose ChromaDB because of the following reasons:

1. It is open-source and cost-effective.
2. It is easy to integrate with Python-based applications.
3. It supports semantic similarity search.
4. It integrates with LLM frameworks such as LangChain.
5. It is suitable for small-to-medium-scale chatbot applications.

### Example Scenario

Suppose a customer asks:

"Can I return a product after 10 days?"

The system will:

1. Convert the customer query into an embedding.
2. Search ChromaDB for semantically similar information.
3. Retrieve the company's return policy.
4. Pass the retrieved policy and customer query to the LLM.
5. Generate a response based on the company's actual return policy.

For example, if the policy allows returns within 15 days, the chatbot can inform the customer that the product is eligible for return, subject to the policy conditions.

### How Does a Vector Database Work?

1. **Data Ingestion:** Collect data from sources such as PDFs, documents, websites, and text files.
2. **Chunking:** Divide large documents into smaller sections to make retrieval more effective.
3. **Embedding:** Convert each document chunk into a numerical vector.
4. **Vector Storage:** Store the generated embeddings along with their original text and metadata in a vector database.
5. **Similarity Search:** Convert the user's query into an embedding and compare it with stored vectors using similarity measures such as cosine similarity.
6. **Information Retrieval:** The database finds and returns the most relevant parts of the stored documents.
7. **Response Generation:** Pass the retrieved information to the LLM as context to generate a relevant response.
