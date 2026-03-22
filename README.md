```markdown
# Gemini MCQ Quiz Generator

A command-line quiz application that generates multiple-choice questions using Google's Gemini AI. You pick the topic, grade level, and difficulty, and it creates a custom quiz for you.

## Features

- Generate quizzes on any topic you choose
- Adjust for grade level (e.g., 5th grade, college)
- Three difficulty options: Easy, Medium, Hard
- Interactive quiz with immediate feedback
- Explanations for each answer
- Final score summary
- Works offline with fallback questions if the API fails

## What It Does Not Do

- No web interface – this runs in the terminal/command prompt
- No saving quiz results
- No user accounts or progress tracking

## Prerequisites

- Python 3.7 or higher
- A Google Gemini API key (free tier available at [Google AI Studio](https://makersuite.google.com/app/apikey))

## Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/gemini-mcq-generator.git
   cd gemini-mcq-generator
   ```

2. **Create a virtual environment (optional but recommended)**
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**
   - Windows:
     ```bash
     venv\Scripts\activate
     ```
   - Mac/Linux:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Add your Gemini API key**
   Create a file named `.env` inside the `src` folder:
   ```
   GEMINI_API_KEY=your_api_key_here
   ```

## Running the Quiz

```bash
cd src
python main.py
```

You'll be prompted to enter:
- Topic (e.g., "World War II", "Python programming")
- Grade level (e.g., "8th grade", "College")
- Difficulty (Easy/Medium/Hard)
- Number of questions

Then the quiz starts. Type A, B, C, or D for each question.

After finishing, you'll see:
- Your total score
- Which answers were correct/incorrect
- Explanations for each question
- Option to retry with the same settings

## Project Structure

```
gemini-mcq-generator/
├── src/
│   ├── main.py           # Main application
│   ├── gemini_client.py  # Gemini API connection
│   ├── prompts.py        # Question generation prompts
│   ├── quiz_engine.py    # Quiz logic
│   └── utils.py          # JSON repair & fallback questions
├── requirements.txt      # Python packages needed
└── README.md            # This file
```

## Troubleshooting

**"No module named 'dotenv'"**
```bash
pip install python-dotenv
```

**"GEMINI_API_KEY not found"**
Make sure your `.env` file is in the `src` folder and contains your actual key.

**Gemini generates too many/few questions**
The app tries to fix this automatically. If it's off by 1-2 questions, it will show a warning and use what it received.

**API is slow or fails**
The app will retry up to 3 times with increasing delays. If it still fails, it will use the built-in fallback questions so you can still take a quiz.

## Built With

- Python
- Google Gemini API (`google-genai` package)
- python-dotenv for API key management
