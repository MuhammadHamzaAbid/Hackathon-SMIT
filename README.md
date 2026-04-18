# 🧠 Smart Quiz Performance Analyzer (PyQt5 GUI)

A modern, desktop-based graphical Python application that conducts MCQ quizzes, tracks complex performance analytics, identifies user strengths and weaknesses, and visualizes progress over time. 

Powered by **PyQt5** for the user interface and **Matplotlib** for integrated analytical charts, this application transitions from a simple console script into a feature-rich, standalone dashboard.

## 🚀 How to Run

```bash
# Ensure you have the required dependencies
pip install PyQt5 matplotlib

# Run the GUI application
python smart_quiz_gui.py
```

---

## 🌟 Key Features

### 1. Modern Dashboard Navigation
- **Sidebar-based Routing:** Navigate seamlessly between Home, Start Quiz, Performance Analysis, History, Leaderboard, and Settings using a unified `QStackedWidget` interface.
- **Dynamic Quick Stats:** The Home tab displays Total Quizzes, Average Score, Best Score, and an overall Player Level via polished UI cards.
- **Recent Activity:** Quick-view table tracking the 5 most recent attempts.

### 2. Robust Quiz Engine & Configuration
- **Total Customization:** Before starting a quiz, adjust settings natively through radial buttons and a `QSpinBox`.
- **Difficulty Selection:** Choose between Easy, Medium, Hard, or Mixed.
- **Speed Constraints:** Toggle pre-question timer settings (None, 15s, 30s, or 60s).
- **Penalty Toggles:** Enable or disable negative marking natively before starting.
- **Smart Validations:** The configuration panel prevents users from requesting more questions than organically exist dynamically in the scoped category.

### 3. Integrated Visual Analytics
- **Matplotlib Canvas:** Native Matplotlib integration graphs data directly inside the PyQT frames.
- **Trend Line:** A graphical Line Chart plots accuracy percentage longitudinally across multiple attempts.
- **Distribution Chart:** A Bar Chart details Correct vs Incorrect vs Skipped distributions across a user's total history.

### 4. Categorized Strengths & Weaknesses
- Data is processed across 5 embedded topics (Python Basics, Data Structures, Control Flow, Functions, OOP).
- The Performance Screen automatically flags topics `>= 75%` as Strengths, and topics `<= 50%` as Areas for Improvement.
- An AI Recommendation string automatically constructs actionable feedback rules based on these metrics.

### 5. Multi-User Support & Data Persistence
- **Profile Logging:** Play under specific profile names.
- **Switch User:** Log in and out without closing out the underlying application process.
- **JSON Database (`quiz_data.json`):** Scores, History, and the Global Leaderboard automatically save and persist into a local JSON database at the end of each quiz. Opening the app auto-loads the history so nothing is ever lost.

---

## 🎯 Scoring System

| Difficulty | Correct | Wrong (Penalty) |
|------------|---------|-----------------|
| Easy       | +1      | -0.25           |
| Medium     | +2      | -0.50           |
| Hard       | +3      | -1.00           |

## 📊 Performance Classification

Each completed attempt evaluates into a dedicated tier for historical tracking:
| Percentage | Level |
|------------|-------|
| 85%+       | 🏆 Expert |
| 70–84%     | 🥈 Advanced |
| 55–69%     | 🥉 Intermediate |
| Under 55%  | 📚 Beginner |

---

## 🛠 Project Architecture
- `smart_quiz_gui.py`: The Main UI runtime, layout configurations, and quiz logic.
- `questions.json`: The externalized question bank (automatically shuffled upon start).
- `styles.py`: Extracted Qt StyleSheets (CSS).
- `quiz_data.json`: The generated database actively tracking historical attempts.
- `smart_quiz.py`: The legacy terminal-based console version.
