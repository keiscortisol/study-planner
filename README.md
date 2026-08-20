⊹ ࣪ ˖ ໒꒱ study planner ໒꒱ ˖ ࣪ ⊹

a simple command-line study planner to help you organize, track, and prioritize your daily study tasks.

---

⊹ ࣪ ˖ ໒꒱ problem statement ໒꒱ ˖ ࣪ ⊹

students and self-learners often struggle to:
- track what they need to study
- manage deadlines effectively
- prioritize tasks based on importance
- build an effective tracking system of their study sessions
- struggle with time management

this application solves these problems by providing a simple, organized way to manage study tasks.

---

⊹ ࣪ ˖ ໒꒱ features ໒꒱ ˖ ࣪ ⊹

- add study task      → create tasks with subject, topic, duration, date, and priority
- view all tasks      → see all tasks sorted by date and priority
- today's tasks       → view tasks scheduled for today
- weekly plan         → see all tasks for the next 7 days
- overdue report      → see tasks that are past their deadline
- mark as complete    → track your progress by marking tasks done
- view statistics     → view your study time and completion rate
- delete task         → remove unwanted tasks

---

⊹ ࣪ ˖ ໒꒱ technologies used ໒꒱ ˖ ࣪ ⊹

- python 3            → main programming language
- json                → data storage
- datetime            → date and time operations
- os module           → file system operations

---

⊹ ࣪ ˖ ໒꒱ installation ໒꒱ ˖ ࣪ ⊹

prerequisites
- python 3.6 or higher installed on your computer

steps
1. clone or download the project
2. navigate to the project folder
   cd study_planner
3. no additional installation required — uses only python standard library

---

⊹ ࣪ ˖ ໒꒱ how to run ໒꒱ ˖ ࣪ ⊹

run the application:
python3 study_planner.py

main menu:
  1. add study task
  2. view all tasks
  3. view today's tasks
  4. weekly plan
  5. overdue report
  6. mark task as complete
  7. view statistics
  8. delete task
  9. exit

---

⊹ ࣪ ˖ ໒꒱ usage examples ໒꒱ ˖ ࣪ ⊹

adding a task

  📝 add new study task
  ------------------------------
  subject: python
  topic: functions and loops
  duration (in minutes): 60
  date (yyyy-mm-dd): 2026-08-20

  priority:
    1. high
    2. medium
    3. low
  choose priority (1-3): 1

  ✓ task added! high priority: 'functions and loops' for 60 minutes on 2026-08-20

viewing today's tasks

  📅 today's tasks (2026-08-20)
  ==================================================
  ⏳ high   python - functions and loops (60 min)
  --------------------------------------------------
  total study time today: 60 minutes (1.0 hours)
  great job! keep it up!

overdue report

  ⚠ overdue tasks report
  ============================================================
  today: 2026-08-20
  you have 2 overdue task(s)!
  ------------------------------------------------------------

  high   id: 1
     subject: python
     topic: oop basics
     duration: 45 minutes
     due: 2026-08-18 (2 days late)
     priority: high

---

⊹ ࣪ ˖ ໒꒱ project structure ໒꒱ ˖ ࣪ ⊹

study_planner/
│
├── study_planner.py    # main application code
├── study_data.json     # data storage file (auto-generated)
└── readme.md           # documentation

---

⊹ ࣪ ˖ ໒꒱ test cases ໒꒱ ˖ ࣪ ⊹

- add normal task               → ✓ task added
- add task with empty subject   → ✗ all fields required
- add task with invalid date    → ✗ invalid date format
- view all tasks                → shows all tasks
- complete task                 → ✓ task marked complete
- complete task wrong id        → ✗ task not found
- delete task                   → ✓ task deleted
- delete task wrong id          → ✗ task not found

---

⊹ ࣪ ˖ ໒꒱ future improvements ໒꒱ ˖ ࣪ ⊹

- gui version using tkinter or pyqt
- cloud synchronization
- visual charts for statistics
- email reminders for overdue tasks
- pomodoro timer integration
- mobile app version

---

⊹ ࣪ ˖ ໒꒱ limitations ໒꒱ ˖ ࣪ ⊹

- data is stored locally only
- no multiple user support
- no cloud backup
- no notification system

---

⊹ ࣪ ˖ ໒꒱ author ໒꒱ ˖ ࣪ ⊹

kei

---

⊹ ࣪ ˖ ໒꒱ license ໒꒱ ˖ ࣪ ⊹

this project is for educational purposes, built as a part of internship for learning depth.

