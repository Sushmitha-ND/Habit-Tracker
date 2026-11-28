# Personal Habit & Daily Streak Tracker

A Python-based habit tracking application designed to help users create habits, record daily progress, monitor consistency and understand their completion patterns.

The application includes an interactive Streamlit dashboard and a command-line interface (CLI), with JSON-based local data persistence.

## Features

### Habit Management
- Create new habits.
- View all existing habits.
- Edit habit names and frequencies.
- Delete habits.
- Choose between daily, weekdays and weekly frequencies.

### Check-in Management
- Record habit completions for selected dates.
- Store the actual timestamp of each check-in.
- Prevent duplicate check-ins.
- Validate scheduled days and reject future dates.
- Maintain a structured historical check-in log.

### Progress & Statistics
- Calculate current consecutive streaks.
- Calculate longest historical streaks.
- Calculate monthly completion rates.
- View total check-ins.
- Monitor progress through the dashboard.

### Interactive Dashboard
- Dashboard with habit overview and progress indicators.
- Individual habit management.
- Selected-date check-ins.
- Monthly calendar view.
- Historical check-in records.
- CSV export functionality.
- Progress visualizations.

### Data Persistence
- Store habit information locally using JSON.
- Preserve habit records and check-in history across application restarts.

## Technology Stack

- Python
- Streamlit
- JSON
- CSV
- Python datetime and calendar modules
- Unittest

## Project Structure

```text
Habit_Tracker/
│
├── app.py
├── cli.py
├── habit_manager.py
├── streak_calculator.py
├── storage.py
├── habits.json
├── requirements.txt
├── README.md
│
├── test_streak_calculator.py
├── test_habit_manager.py
└── test_storage.py
```

## Installation & Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate into the project folder

```bash
cd Habit_Tracker
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
python -m pip install -r requirements.txt
```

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

## Streak Calculation Logic

The application calculates streaks according to each habit's selected frequency.

### Daily Habits
A daily habit is scheduled every calendar day.

A current streak represents consecutive scheduled days with completed check-ins. The current day may remain pending without immediately breaking an otherwise active streak.

### Weekday Habits
Weekday habits are scheduled Monday through Friday.

Weekends are excluded from the scheduled completion dates and do not break a weekday streak.

### Weekly Habits
Weekly habits are tracked using ISO calendar weeks.

A week counts as completed when the habit has at least one valid check-in during that week.

### Longest Streak
The longest streak is the maximum number of consecutive scheduled days or weeks completed historically.

### Monthly Completion Rate

The monthly completion rate is calculated as:

```text
Monthly Completion Rate =
(Completed Scheduled Periods / Total Scheduled Periods) × 100
```

The denominator depends on the habit frequency and the selected month.

## Running Automated Tests

Run the following commands from the project directory:

```bash
python -m unittest test_streak_calculator -v
```

```bash
python -m unittest test_habit_manager -v
```

```bash
python -m unittest test_storage -v
```

## Data Storage

Habit information and historical check-ins are stored locally in `habits.json`.

Each check-in contains:
- Completion date
- Actual recorded timestamp

The application uses local JSON storage, so no external database or paid service is required.

## Future Improvements

- Additional data visualization.
- Habit reminders and notifications.
- Enhanced progress insights.
- More export options.

## Author

Sushmitha N D

Computer Science Undergraduate

Interested in Technology, FinTech, Data Analytics, AI and Innovation.

---

*Built as part of the CodeNova Python Programming Internship.*