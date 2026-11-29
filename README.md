# Momentum – Personal Habit & Daily Streak Tracker

**Momentum** is a Python-based habit tracking application designed to help users build consistency, record daily progress, monitor streaks, and understand their habit completion patterns.

The application provides an interactive **Streamlit dashboard** and a **Command-Line Interface (CLI)**, supported by JSON-based local data persistence.

Built as part of the CodeNova Python Programming Internship.

---

## Features

### 1. Habit Management
- Create new habits.
- View all existing habits.
- Edit habit names and frequencies.
- Delete habits.
- Choose between daily, weekdays, and weekly frequencies.

### 2. Check-in Management
- Record habit completions for selected dates.
- Store the actual timestamp of each check-in.
- Prevent duplicate check-ins.
- Validate scheduled days and reject future dates.
- Maintain a structured historical check-in log.

### 3. Progress & Statistics
- Calculate current consecutive streaks.
- Calculate longest historical streaks.
- Calculate monthly completion rates.
- Track total check-ins.
- Monitor habit consistency and progress.

### 4. Interactive Streamlit Dashboard
- Dashboard with habit overview and progress indicators.
- Individual habit management.
- Selected-date check-ins.
- Weekly activity visualization.
- Monthly calendar view.
- Historical check-in records.
- CSV export functionality.
- Interactive progress visualizations.

### 5. Data Persistence
- Store habit information locally using JSON.
- Preserve habit records and check-in history across application restarts.
- Maintain structured records for reliable progress tracking.

---

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development and core logic |
| Streamlit | Interactive web dashboard |
| JSON | Local data persistence |
| CSV | Data export |
| Datetime & Calendar | Date handling and scheduling |
| Unittest | Automated testing |

---

## Project Demonstration

The following video demonstrates the working application, its main features, and the interactive dashboard.

**Demo Video:** `Habit-Tracker.mp4`

[▶ Watch Momentum – Habit Tracker Demo]
[Momentum](https://drive.google.com/file/d/1nTJr6zqOLgkw1r4QaExt7TbI_7kFdnSS/view?usp=sharing)

---

## Project Structure

```text
Habit_Tracker/
│
├── app.py
├── cli.py
├── habit_manager.py
├── streak_calculator.py
├── storage.py
│
├── sample_habits.json
├── demo_habits.json
│
├── requirements.txt
├── README.md
├── .gitignore
│
├── screenshots/
│   ├── dashboard.png
│   ├── weekly-activity.png
│   ├── habit-management.png
│   ├── check-in.png
│   ├── calendar-top.png
│   ├── calendar-bottom.png
│   └── check-in-history.png
│
├── test_habit_manager.py
├── test_storage.py
└── test_streak_calculator.py
```

**Note:** `habits.json` is generated locally when the application stores user data. It is not included in the public repository.

---

## Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/Sushmitha-ND/Habit-Tracker.git
```

### 2. Navigate into the project folder

```bash
cd Habit-Tracker
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the environment

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
python -m pip install -r requirements.txt
```

---

## Running the Application

### Streamlit Dashboard

```bash
python -m streamlit run app.py
```

The dashboard will open in your web browser.

### Command-Line Interface

```bash
python cli.py
```

Follow the interactive menu to manage habits and record check-ins.

---

## Streak Calculation Logic

The application calculates streaks according to each habit's selected frequency.

### Daily Habits
- Scheduled every calendar day.
- A current streak represents consecutive scheduled days with completed check-ins.
- The current day may remain pending without immediately breaking an otherwise active streak.

### Weekday Habits
- Scheduled Monday through Friday.
- Weekends are excluded from scheduled completion dates.
- Missing a weekend does not break a weekday streak.

### Weekly Habits
- Tracked using ISO calendar weeks.
- A week counts as completed when the habit has at least one valid check-in during that week.

### Longest Streak

The longest streak represents the maximum number of consecutive scheduled periods completed historically.

### Monthly Completion Rate

```text
Monthly Completion Rate =
(Completed Scheduled Periods / Total Scheduled Periods) × 100
```

The denominator depends on the habit frequency and the selected month.

---

## Running Automated Tests

The project includes automated unit tests for streak calculations, habit management, and JSON storage.

Run individual test modules:

```bash
python -m unittest test_streak_calculator -v
```

```bash
python -m unittest test_habit_manager -v
```

```bash
python -m unittest test_storage -v
```

To run the complete test suite:

```bash
python -m unittest discover -v
```

---

## Data Storage

Habit information and historical check-ins are stored locally in `habits.json`.

Each check-in maintains:
- Completion date.
- Actual recorded timestamp.

The application uses local JSON storage, so no external database or paid service is required.

---

## Future Improvements

- Habit reminders and notifications.
- Enhanced progress insights.
- Additional data visualizations.
- More export options.

---

## Author

**Sushmitha N D**  
Computer Science Undergraduate

Interested in Technology, FinTech, Data Analytics, AI and Innovation.

---

## Application Screenshots

### 1. Dashboard

![Momentum Dashboard](screenshots/dashboard.png)

### 2. Weekly Activity

![Weekly Activity](screenshots/weekly-activity.png)

### 3. Habit Management

![Habit Management](screenshots/habit-management.png)

### 4. Habit Check-in

![Habit Check-in](screenshots/check-in.png)

### 5. Monthly Calendar

![Calendar Overview](screenshots/calendar-top.png)

![Calendar Details](screenshots/calendar-bottom.png)

### 6. Check-in History

![Check-in History](screenshots/check-in-history.png)

---

*Developed as part of the CodeNova Python Programming Internship.*