# Persona-Adaptive Customer Support Agent

## Overview

This project is an AI-powered customer support agent that adapts responses based on the customer's persona. The system identifies the user's persona, retrieves relevant information from a support knowledge base, generates an appropriate response, and supports escalation to human agents when required.

## Features

* Persona Detection

  * Technical Expert
  * Frustrated User
  * Business Executive

* Knowledge Base Retrieval

  * Loads support documents from a local knowledge base
  * Searches documents based on user queries
  * Returns the most relevant support information

* Adaptive Responses

  * Technical responses for Technical Experts
  * Empathetic responses for Frustrated Users
  * Concise business-focused responses for Business Executives

* Escalation Support

  * Identifies unresolved or sensitive issues
  * Supports escalation to human agents

## Project Structure

```text
Adsparkx AI Assignment/
│
├── data/
│   ├── password_reset.txt
│   ├── login_issues.txt
│   ├── billing_faq.txt
│   └── ...
│
├── src/
│   ├── persona_detector.py
│   ├── knowledge_base.py
│   ├── response_generator.py
│   └── escalation.py
│
├── app.py
├── requirements.txt
└── README.md
```

## Technologies Used

* Python 3.11+
* File-based Knowledge Base
* Rule-based Persona Detection
* Retrieval Logic using Document Scoring

## How It Works

User Query
→ Persona Detection
→ Knowledge Base Retrieval
→ Response Generation
→ Escalation Check

## Example Queries

* Can you provide API authentication logs?
* I have tried everything and nothing works.
* How does this issue impact business operations?
* How do I reset my password?
* My account is locked.

## Future Improvements

* Vector Database Integration
* Embedding-based Retrieval
* LangChain Integration
* Streamlit User Interface
* Multi-turn Conversation Memory

## Author

Jayendra Dakarapu
