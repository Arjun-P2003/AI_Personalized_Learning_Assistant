
# 🎓 AI Personalized Learning Assistant

### An Intelligent AI-Powered Learning Platform

An interactive, document-based learning application built using **Python, Streamlit, and Machine Learning**.

The AI Personalized Learning Assistant helps students study more effectively by allowing them to upload PDF study materials, ask questions, generate quizzes, evaluate written answers, track learning progress, and receive personalized study recommendations.

---

## 🌐 Live Application

🚀 **[Launch AI Personalized Learning Assistant](https://ai-personalized-learning-arjun.streamlit.app/)**

**Live Demo:** https://ai-personalized-learning-arjun.streamlit.app/

Experience the application directly in your browser without installing Python or downloading the project.

---

## 🚀 Features

### 📚 1. Study Material Management

- Upload PDF study materials.
- Extract and process text from uploaded documents.
- Organize learning content into manageable sections.
- Select topics for focused learning.

### 🤖 2. AI Tutor

- Ask questions related to uploaded PDF documents.
- Retrieve relevant information from study materials.
- Generate answers using document-based retrieval.
- View supporting document passages.

### 📝 3. Quiz Generator

- Generate multiple-choice questions from uploaded materials.
- Practice questions based on selected topics.
- Receive scores and answer explanations.
- Save quiz results for progress tracking.

### ✍️ 4. Answer Evaluator

- Submit written answers for evaluation.
- Compare answers with reference content.
- Receive performance scores and feedback.
- Identify areas for improvement.

### 📊 5. Learning Dashboard

- Track completed quizzes.
- Monitor average quiz scores.
- Review topic-wise performance.
- Visualize learning progress.

### 🎯 6. Personalized Study Recommendations

- Identify weaker learning topics.
- Analyze quiz and written-answer performance.
- Recommend suitable practice activities.
- Generate topic-based study plans.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Application development |
| Streamlit | Interactive web interface |
| scikit-learn | TF-IDF and cosine similarity |
| Pandas | Data processing |
| PyMuPDF | PDF text extraction |
| SQLite | Learning history storage |
| Altair | Dashboard visualization |

---

## 📁 Project Structure

```text
AI_Personalized_Learning_Assistant/
│
├── assets/
├── data/
├── database/
│   ├── __init__.py
│   └── database.py
│
├── modules/
│   ├── __init__.py
│   ├── ai_tutor.py
│   ├── answer_evaluator.py
│   ├── dashboard.py
│   ├── document_retriever.py
│   ├── learning_recommender.py
│   ├── pdf_processor.py
│   ├── progress_tracker.py
│   ├── quiz_generator.py
│   ├── style.py
│   └── text_chunker.py
│
├── tests/
│   ├── __init__.py
│   ├── test_learning_recommender.py
│   ├── test_pdf_processor.py
│   ├── test_quiz_generator.py
│   └── test_text_chunker.py
│
├── app.py
├── dashboard_test.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/Arjun-P2003/AI_Personalized_Learning_Assistant.git
cd AI_Personalized_Learning_Assistant
```

### 2. Create a Virtual Environment

Python 3.12 is recommended.

```bash
python -m venv venv
```

### 3. Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**macOS/Linux:**

```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Run the Application

```bash
streamlit run app.py
```

The application will usually open at:

http://localhost:8501

---

## 📖 How to Use

1. Launch the Streamlit application.
2. Upload a PDF using the Study Materials section.
3. Ask document-related questions using AI Tutor.
4. Generate and complete topic-based quizzes.
5. Submit written answers for evaluation.
6. Review performance in the Learning Dashboard.
7. Follow personalized study recommendations.

---

## 🧠 How It Works

### Document Processing

The application extracts text from PDF documents and divides the content into manageable chunks.

### AI-Based Document Retrieval

TF-IDF vectorization and cosine similarity help identify relevant document passages for answering questions.

### Quiz Generation

The quiz generator creates multiple-choice questions from document content and provides scores and explanations.

### Written Answer Evaluation

The answer evaluator compares student responses with reference answers using text similarity and concept coverage.

### Learning Analytics

Quiz scores and written-answer results are stored in SQLite and analyzed to generate progress insights.

### Personalized Recommendations

The recommendation system identifies weaker topics and suggests suitable practice activities and study plans.

---

## ☁️ Deployment

The application is deployed using **Streamlit Community Cloud**.

**Live Application:**

https://ai-personalized-learning-arjun.streamlit.app/

**GitHub Repository:**

https://github.com/Arjun-P2003/AI_Personalized_Learning_Assistant

The deployed demonstration uses local SQLite storage. Learning history may reset after application restarts or redeployments, and the current version does not provide separate user accounts.

---

## 🔮 Future Enhancements

- Integration with large language models for more advanced tutoring.
- User authentication and individual student profiles.
- Adaptive quiz difficulty.
- Flashcard generation.
- Multilingual learning support.
- Cloud-based learning history synchronization.
- More advanced learning analytics.

---

## 👨‍💻 Developer

**Arjun P**

B.E. in Artificial Intelligence and Machine Learning

**GitHub:** https://github.com/Arjun-P2003

---

## 📄 License

No license has been selected yet. All rights are reserved unless a license is added.

---

⭐ If you find this project useful, consider starring the repository.

**[🚀 Launch Live Application](https://ai-personalized-learning-arjun.streamlit.app/)**
