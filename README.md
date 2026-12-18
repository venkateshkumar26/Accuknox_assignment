# AccuKnox – AI Security Engineer Trainee Assignment

## Problem Statement 1

### 1.1, 1.2 and 1.3 – Programming Assignments

[GitHub repository](https://github.com/venkateshkumar26/Accuknox_assignment)

### 1.4 – Most Complex Python Code

[Multithreaded Log Analyzer](https://github.com/venkateshkumar26/MultithreadedLogAnalyzer)

### 1.5 – Most Complex Database Code

[Document Intelligence RAG System – Vector Store](https://github.com/venkateshkumar26/Document-Intelligence-RAG-System/blob/main/app/vector_store.py)

---

## Problem Statement 2

### 2.1 – Self-Assessment

I would rate myself as A which i can code independently in LLM, AI, ML. As i have strong fundamental knowledge of AIML and programming, I can code independently. At the same time, It would be nice to get ideas and opinions from seniors before implementing anything since i am a fresher.

### 2.2 – Key Architectural Components to Create a Chatbot

To create a custom chatbot for a business we need the document which has the information about the business or about the main purpose the chatbot is built, to inject to LLM. Second, we need to extract the contents from the document and preprocess while minimizing error and loss of data. Third, the extracted content can be split into chunks with overlapping contents so that the context will not be missed and converted to vector embeddings using deep learning models and stored in vector database like pinecone, chroma db. Access LLMs through apis provided by chatgpt, claude, gemini. When the user ask a query, it will be converted to embeddings and similar embeddings will be retreived from the vector database using vector similarity search. Relevant text chunks will be retreived. System prompt + user query + retreived content will be given to LLM and it will respond accordingly.

- **Frontend:** The interface through which user interact with chatbot.
- **Backend:** Handles request and coordinates retreival and LLM calls.

### 2.3 – Vector Database

Vector database is used to store vectors unlike relational databases which store text and numbers. It is mostly used in AI engineering to store words as embeddings and perform similarity search. It is useful to retreive most related chunk of data so that the entire data wont be considered in searching.

For a problem which requires embedding storage and similarity search, we can use pinecone which seperate each document content using index and perform similarity search.

---

## Problem Statement 3

### 3.1 – Project Showcase

[Document Intelligence RAG System](https://github.com/venkateshkumar26/Document-Intelligence-RAG-System)

### 3.2 – Why the Project Was Challenging

This is one of the projects i have built to gain some hands on knowledge of LLM and vector database connections and builting chatbot. Knowing AI concepts theoretically and implementing it practically was felt little complex for me because since i am a fresher using prompt chaining, processing document data and converting into embeddings was new to me. But after completing it with the help of AI (only to guide me not to copy paste) to guide throughout the project, It gave the idea of complete architecture and how the personal chatbot is build professionally.

Also I had to split the content from one doc to another so that the content will be mixed, for that i created id for each one and used that for its namespace. I can add local cache to get response faster and history to improve engagement.
