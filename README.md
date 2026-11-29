
# 🎓 AI Personalized Learning Assistant

An intelligent, document-based learning application built using Python, Streamlit, and Machine Learning.

The AI Personalized Learning Assistant helps students study more effectively by allowing them to upload PDF study materials, ask questions, generate quizzes, evaluate written answers, track learning progress, and receive personalized study recommendations.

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

## 📁 Project Structure

```text
AI_Personalized_Learning_Assistant/
│
├── assets/
├── data/
├── database/
├── modules/
├── tests/
│
├── app.py
├── dashboard_test.py
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/Arjun-P2003/AI_Personalized_Learning_Assistant.git
cd AI_Personalized_Learning_Assistant
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Virtual Environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

macOS/Linux:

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

The application will open in your browser, usually at:

http://localhost:8501

## 📖 How to Use

1. Launch the Streamlit application.
2. Upload a PDF using the Study Materials section.
3. Ask document-related questions using AI Tutor.
4. Generate and complete topic-based quizzes.
5. Submit written answers for evaluation.
6. Review performance in the Learning Dashboard.
7. Follow personalized study recommendations.

## 🧠 How It Works

The application extracts text from PDF documents and divides the content into manageable chunks.

TF-IDF vectorization and cosine similarity help identify relevant document passages for answering questions.

The quiz generator creates document-based questions, while the answer evaluator compares student responses with reference answers.

Quiz scores and written-answer results are stored in SQLite and analyzed to generate progress insights and personalized study recommendations.

## 🔮 Future Enhancements

- Integration with large language models for more advanced tutoring.
- User authentication and individual student profiles.
- Adaptive quiz difficulty.
- Flashcard generation.
- Multilingual learning support.
- Cloud-based learning history synchronization.

## 👨‍💻 Developer

**Arjun P**

B.E. in Artificial Intelligence and Machine Learning

GitHub: https://github.com/Arjun-P2003

## 📄 License

No license has been selected yet. All rights are reserved unless a license is added.
