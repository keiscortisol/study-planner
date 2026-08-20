"""
your personal study planner - track your daily study schedule with us ⋆.𐙚 ̊ !
"""

import json
import os
from datetime import datetime, timedelta

class StudyPlanner:
    """main class for managing study plans. ⊹ ࣪ ˖"""
    
    def __init__(self, filename="study_data.json"):
        self.filename = filename
        self.tasks = []
        self.load_data()
    
    def load_data(self):
        """load saved tasks from file."""
        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'r') as f:
                    self.tasks = json.load(f)
                print("data are loaded successfully! ⊹ ࣪ ˖ ໒꒱")
            except:
                self.tasks = []
                print("no previous data found. starting fresh! ୨ৎ ⋆｡°✩")
        else:
            self.tasks = []
            print("no saved data found. starting fresh! ୨ৎ ⋆｡°✩")
    
    def save_data(self):
        """save tasks to file."""
        with open(self.filename, 'w') as f:
            json.dump(self.tasks, f, indent=2)
        print("💾 data saved! ⊹ ࣪ ˖ ")
    
    def add_task(self):
        """add a new study task with priority."""
        print("\n📝 add new study task ⊹ ࣪ ˖ ໒꒱")
        print("-" * 30)
        
        subject = input("📚 subject: ").strip()
        topic = input("📖 topic: ").strip()
        duration = input("⏱️ duration (in minutes): ").strip()
        date = input("📅 date (yyyy-mm-dd): ").strip()
        
        # pilih prioritas
        print("\n⭐ priority: ⋆｡°✩")
        print("  1. 🔴 high")
        print("  2. 🟡 medium")
        print("  3. 🟢 low")
        priority_choice = input("choose priority ⊹ ࣪ ˖ (1-3): ").strip()
        
        priority_map = {"1": "high", "2": "medium", "3": "low"}
        priority = priority_map.get(priority_choice, "medium")
        
        # validate input
        if not subject or not topic or not duration or not date:
            print("❌ all fields are required! ໒꒱")
            return
        
        try:
            duration = int(duration)
            datetime.strptime(date, "%Y-%m-%d")
        except ValueError:
            print("❌ invalid date format! please use yyyy-mm-dd <3")
            return
        
        task = {
            "id": len(self.tasks) + 1,
            "subject": subject,
            "topic": topic,
            "duration": duration,
            "date": date,
            "priority": priority,
            "completed": False,
            "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        
        self.tasks.append(task)
        self.save_data()
        
        priority_emoji = {"high": "🔴", "medium": "🟡", "low": "🟢"}
        print(f"✅ task added! {priority_emoji[priority]} {priority} priority: '{topic}' for {duration} minutes on {date} ⊹ ࣪ ˖")
    
    def view_tasks(self):
        """view all tasks with priority."""
        if not self.tasks:
            print("\n📭 no tasks found! add some study tasks first ⊹ ࣪ ˖ ")
            return
        
        print("\n📋 all study tasks ⋆｡°✩")
        print("=" * 60)
        
        # sort by date, then by priority
        priority_order = {"high": 0, "medium": 1, "low": 2}
        sorted_tasks = sorted(self.tasks, key=lambda x: (x['date'], priority_order.get(x.get('priority', 'medium'), 1)))
        
        for task in sorted_tasks:
            status = "✅ done" if task['completed'] else "⏳ pending"
            priority_emoji = {"high": "🔴", "medium": "🟡", "low": "🟢"}
            prio = priority_emoji.get(task.get('priority', 'medium'), '🟡')
            print(f"id: {task['id']} {prio}")
            print(f"  📚 {task['subject']} - {task['topic']}")
            print(f"  ⏱️ {task['duration']} min | 📅 {task['date']}")
            print(f"  ⭐ priority: {task.get('priority', 'medium')} | 📌 status: {status}")
            print("-" * 40)
    
    def view_today(self):
        """view today's tasks."""
        today = datetime.now().strftime("%Y-%m-%d")
        
        today_tasks = [t for t in self.tasks if t['date'] == today]
        
        if not today_tasks:
            print(f"\n📭 no tasks scheduled for today ({today}) ໒꒱")
            print("🎉 time to relax or plan ahead! ⊹ ࣪ ˖")
            return
        
        print(f"\n📅 today's tasks ({today}) ⋆｡°✩")
        print("=" * 50)
        
        total_minutes = 0
        priority_emoji = {"high": "🔴", "medium": "🟡", "low": "🟢"}
        
        # sort by priority
        priority_order = {"high": 0, "medium": 1, "low": 2}
        sorted_tasks = sorted(today_tasks, key=lambda x: priority_order.get(x.get('priority', 'medium'), 1))
        
        for task in sorted_tasks:
            status = "✅" if task['completed'] else "⏳"
            prio = priority_emoji.get(task.get('priority', 'medium'), '🟡')
            print(f"{status} {prio} {task['subject']} - {task['topic']} ({task['duration']} min)")
            total_minutes += task['duration']
        
        print("-" * 50)
        print(f"📊 ⊹ ࣪ ˖ total study time today: {total_minutes} minutes ({total_minutes/60:.1f} hours)")
        
        # motivational message
        if total_minutes >= 120:
            print("you're truly a study machine! :D ⋆｡°✩")
        elif total_minutes >= 60:
            print("great job! keep it up! <3")
        else:
            print("every minute counts! let's study more! :D")
    
    def view_weekly_plan(self):
        """view tasks for the next 7 days."""
        today = datetime.now().date()
        
        print("\n📅 weekly study plan ⊹ ࣪ ˖ ໒꒱")
        print("=" * 60)
        print(f"🗓️ week of {today.strftime('%B %d, %Y')}")
        print("-" * 60)
        
        priority_emoji = {"high": "🔴", "medium": "🟡", "low": "🟢"}
        
        for i in range(7):
            date = today + timedelta(days=i)
            date_str = date.strftime("%Y-%m-%d")
            day_name = date.strftime("%A")
            
            day_tasks = [t for t in self.tasks if t['date'] == date_str]
            completed_tasks = [t for t in day_tasks if t['completed']]
            pending_tasks = [t for t in day_tasks if not t['completed']]
            
            # cek apakah hari ini
            is_today = " (today)" if i == 0 else ""
            
            print(f"\n📌 {day_name}{is_today} - {date_str}")
            
            if not day_tasks:
                print("   📭 no tasks planned")
                continue
            
            # tampilkan high priority tasks first
            high_priority = [t for t in pending_tasks if t.get('priority') == 'high']
            medium_priority = [t for t in pending_tasks if t.get('priority') == 'medium']
            low_priority = [t for t in pending_tasks if t.get('priority') == 'low']
            completed = [t for t in day_tasks if t['completed']]
            
            for task in high_priority + medium_priority + low_priority:
                prio = priority_emoji.get(task.get('priority', 'medium'), '🟡')
                print(f"   {prio} {task['topic']} ({task['duration']} min)")
            
            if completed:
                print(f"   ✅ completed: {len(completed)} task(s)")
            
            # summary for the day
            total_minutes = sum(t['duration'] for t in day_tasks)
            completed_minutes = sum(t['duration'] for t in completed)
            print(f"   📊 total: {total_minutes} min | done: {completed_minutes} min")
        
        print("\n" + "=" * 60)
    
    def view_overdue_report(self):
        """view overdue tasks report."""
        today = datetime.now().date()
        today_str = today.strftime("%Y-%m-%d")
        
        # find overdue tasks (date < today and not completed)
        overdue_tasks = []
        for task in self.tasks:
            task_date = datetime.strptime(task['date'], "%Y-%m-%d").date()
            if task_date < today and not task['completed']:
                overdue_tasks.append(task)
        
        if not overdue_tasks:
            print("\n🎉 no overdue tasks! ⋆｡°✩")
            print("📊 all tasks are up to date! great job! 💪")
            return
        
        print("\n⚠️ overdue tasks report ໒꒱")
        print("=" * 60)
        print(f"📅 today: {today_str}")
        print(f"⚠️ you have {len(overdue_tasks)} overdue task(s)!")
        print("-" * 60)
        
        priority_emoji = {"high": "🔴", "medium": "🟡", "low": "🟢"}
        total_minutes = 0
        
        # sort by priority (high first)
        priority_order = {"high": 0, "medium": 1, "low": 2}
        sorted_tasks = sorted(overdue_tasks, key=lambda x: priority_order.get(x.get('priority', 'medium'), 1))
        
        for task in sorted_tasks:
            prio = priority_emoji.get(task.get('priority', 'medium'), '🟡')
            task_date = datetime.strptime(task['date'], "%Y-%m-%d").date()
            days_late = (today - task_date).days
            
            print(f"\n{prio} id: {task['id']}")
            print(f"   📚 subject: {task['subject']}")
            print(f"   📖 topic: {task['topic']}")
            print(f"   ⏱️ duration: {task['duration']} minutes")
            print(f"   📅 due: {task['date']} (⚠️ {days_late} days late)")
            print(f"   ⭐ priority: {task.get('priority', 'medium')}")
            total_minutes += task['duration']
        
        print("\n" + "-" * 60)
        print(f"📊 total overdue study time: {total_minutes} minutes ({total_minutes/60:.1f} hours)")
        print("\n💡 tip: tackle high-priority overdue tasks first! ⊹ ࣪ ˖")
    
    def complete_task(self):
        """mark a task as completed."""
        self.view_tasks()
        
        if not self.tasks:
            return
        
        try:
            task_id = int(input("\n🔢 enter task id to mark as complete: "))
            for task in self.tasks:
                if task['id'] == task_id:
                    if task['completed']:
                        print("⚠️ this task is already completed!")
                        return
                    task['completed'] = True
                    self.save_data()
                    print(f"✅ '{task['topic']}' marked as complete! 🎉 ⋆｡°✩")
                    return
            print(f"❌ task id {task_id} not found!")
        except ValueError:
            print("❌ please enter a valid number!")
    
    def view_stats(self):
        """view study statistics."""
        if not self.tasks:
            print("\n📭 no data yet. start adding tasks!")
            return
        
        total_tasks = len(self.tasks)
        completed = sum(1 for t in self.tasks if t['completed'])
        pending = total_tasks - completed
        total_minutes = sum(t['duration'] for t in self.tasks)
        total_hours = total_minutes / 60
        
        # count priority breakdown
        high_priority = sum(1 for t in self.tasks if t.get('priority') == 'high')
        medium_priority = sum(1 for t in self.tasks if t.get('priority') == 'medium')
        low_priority = sum(1 for t in self.tasks if t.get('priority') == 'low')
        
        print("\n📊 study statistics ⊹ ࣪ ˖ ໒꒱")
        print("=" * 50)
        print(f"📚 total tasks:   {total_tasks}")
        print(f"✅ completed:     {completed}")
        print(f"⏳ pending:       {pending}")
        print(f"⏱️ total time:    {total_minutes} minutes ({total_hours:.1f} hours)")
        print(f"🎯 completion rate: {completed/total_tasks*100:.1f}%")
        
        print("\n⭐ priority breakdown: ⋆｡°✩")
        print(f"   🔴 high:   {high_priority}")
        print(f"   🟡 medium: {medium_priority}")
        print(f"   🟢 low:    {low_priority}")
        
        # subject breakdown
        subjects = {}
        for task in self.tasks:
            subjects[task['subject']] = subjects.get(task['subject'], 0) + task['duration']
        
        print("\n📊 time per subject: ⊹ ࣪ ˖")
        for subject, minutes in sorted(subjects.items(), key=lambda x: -x[1]):
            hours = minutes / 60
            print(f"  {subject}: {minutes} min ({hours:.1f} hours)")
    
    def delete_task(self):
        """delete a task."""
        self.view_tasks()
        
        if not self.tasks:
            return
        
        try:
            task_id = int(input("\n🗑️ enter task id to delete: "))
            for i, task in enumerate(self.tasks):
                if task['id'] == task_id:
                    confirm = input(f"delete '{task['topic']}'? (y/n): ").lower()
                    if confirm == 'y':
                        self.tasks.pop(i)
                        self.save_data()
                        print("✅ task deleted! ໒꒱")
                    else:
                        print("❌ deletion cancelled!")
                    return
            print(f"❌ task id {task_id} not found!")
        except ValueError:
            print("❌ please enter a valid number!")


def main():
    """main menu function."""
    planner = StudyPlanner()
    
    print("=" * 50)
    print("📚 study planner ⋆.𐙚 ̊")
    print("=" * 50)
    
    while True:
        print("\n📌 ⊹ ࣪ ˖ menu:")
        print("  1. add study task")
        print("  2. view all tasks")
        print("  3. view today's tasks")
        print("  4. weekly plan")
        print("  5. overdue report")
        print("  6. mark task as complete")
        print("  7. view statistics")
        print("  8. delete task")
        print("  9. exit")
        
        choice = input("\n👉 choose option (1-9): ").strip()
        
        if choice == '1':
            planner.add_task()
        elif choice == '2':
            planner.view_tasks()
        elif choice == '3':
            planner.view_today()
        elif choice == '4':
            planner.view_weekly_plan()
        elif choice == '5':
            planner.view_overdue_report()
        elif choice == '6':
            planner.complete_task()
        elif choice == '7':
            planner.view_stats()
        elif choice == '8':
            planner.delete_task()
        elif choice == '9':
            print("\ngoodbye! keep studying and stay awesome! ⊹ ࣪ ˖ 🚀")
            break
        else:
            print("❌ invalid choice! please enter 1-9")


if __name__ == "__main__":
    main()