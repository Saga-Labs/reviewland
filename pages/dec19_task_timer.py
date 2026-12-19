"""Best task timer apps for iPhone. EN. 3 Tasks a Day: To Do List (ours, Saga Ltd.) is the last entry:
the list is ordered by number of ratings and it has only 9.

Search term: "task timer" (App Store search hints, US, 19 Dec 2026: "task timer & to-do list", "daily task timer").
Checked 2026-12-19 (UTC): iTunes lookup (US) for the six apps (name, seller, price, rating, version, date,
minimum iOS and description). What each app does comes only from each listing's own text.
"""

DAY = "2026-12-19"


def src(cc="us"):
    return [
        ("Forest: Focus for Productivity (App Store)", f"https://apps.apple.com/{cc}/app/id866450515"),
        ("Focus Keeper - Pomodoro Timer (App Store)", f"https://apps.apple.com/{cc}/app/id867374917"),
        ("Focus To-Do: Focus Timer&Tasks (App Store)", f"https://apps.apple.com/{cc}/app/id966057213"),
        ("Pomodoro - Focus Timer (App Store)", f"https://apps.apple.com/{cc}/app/id1265128036"),
        ("FocusPomo · Pomodoro Timer (App Store)", f"https://apps.apple.com/{cc}/app/id1528322796"),
        ("3 Tasks a Day: To Do List (App Store)", f"https://apps.apple.com/{cc}/app/id1553693943"),
    ]


EN = {
    "group": "task-timer", "lang": "en", "store": "us", "cover": None,
    "path": "best-task-timer-apps-iphone/",
    "ct": "rl-task-timer",
    "category": "Productivity",
    "published": DAY, "updated": DAY, "checked": DAY,
    "title": "Best Task Timer Apps for iPhone (2026)",
    "h1": "Best task timer apps for iPhone (2026)",
    "description": "Six iPhone apps that put a timer on your tasks: what each listing says about Pomodoro sessions, to-do lists, statistics, Apple Watch and price. Checked on the App Store on 19 December 2026.",
    "llms": "Compares six iPhone task timer apps (Forest, Focus Keeper, Focus To-Do, Pomodoro - Focus Timer, FocusPomo and 3 Tasks a Day) by what each listing says about timers, tasks, statistics, Apple Watch, price, rating and version. Checked on the US App Store on 19 December 2026.",
    "answer": [
        "Focus To-Do (4.8, about 14,800 ratings) is the task timer for iPhone whose listing joins a Pomodoro timer to a full task manager with projects, reminders and reports. Forest (4.8, about 49,700 ratings) and Focus Keeper (4.8, about 31,800) are the two biggest focus timers, and FocusPomo and Pomodoro - Focus Timer add Apple Watch and widgets.",
        "If you want a very short to-do list where each of three tasks has its own timer, 3 Tasks a Day lists a start/pause timer on every task and a widget with your three tasks. Every figure below is from each app's own US App Store listing on 19 December 2026.",
    ],
    "columns": ["App", "How the timer works", "Price (US)", "Rating (US)", "Best for"],
    "table_note": "Price and rating are from the US App Store as of Dec 19, 2026. \"Free\" means free to download; plan prices are shown only where the listing text states them. What each app offers comes from each app's own description. Ratings are rounded to one decimal.",
    "apps": [
        {
            "name": "Forest: Focus for Productivity", "id": 866450515, "anchor": "forest",
            "developer": "SEEKRTECH CO., LTD.",
            "row": ["A focus timer that grows a virtual tree while you stay off your phone", "Free; Forest Plus with a free trial, price not in the listing", "4.8 (49,659 ratings)", "Staying off your phone"],
            "best_for": "a game-like timer that rewards you for leaving the phone alone.",
            "facts": [
                "The listing says a tree grows while you stay off your phone and withers if you leave early.",
                "It lists Allow Lists that block distracting apps during focus sessions (iOS 16 or above), Time Guard phone-free windows, custom tags and statistics, and syncing focused time with Apple Health.",
                "It says you can co-plant trees with friends in shared sessions and that the community has planted over 2 million real trees through a partnership with Trees for the Future.",
                "Forest Plus adds 3x coin rewards, exclusive tree species and early access to seasonal ones. Version 5.38.0 (15 Dec 2026), iOS 16.0 or later.",
            ],
            "limits": "it is a focus timer with tags, not a to-do list with due dates or projects.",
        },
        {
            "name": "Focus Keeper - Pomodoro Timer", "id": 867374917, "anchor": "focus-keeper",
            "developer": "PIXO Incorporation",
            "row": ["25-minute Pomodoro sessions, short and long breaks, you choose a task first", "Free; plan prices not in the listing", "4.8 (31,820 ratings)", "A classic Pomodoro timer and study tracker"],
            "best_for": "the original 25-minute Pomodoro method with a study and time tracker.",
            "facts": [
                "The listing says you choose a task, set the clock for 25 minutes, work until it rings, take a 5-minute break, and take a longer break of 20-30 minutes after 4 sessions.",
                "It lists customizable session, short-break and long-break lengths, an exam and study timer, a time tracker with charts and a design for people with ADHD.",
                "It says the app automatically starts the next session.",
                "Version 4.2.26 (14 Dec 2026), iOS 16.0 or later.",
            ],
            "limits": "the listing describes timer sessions and statistics, and does not mention a task list with due dates or reminders.",
        },
        {
            "name": "Focus To-Do: Focus Timer&Tasks", "id": 966057213, "anchor": "focus-to-do",
            "developer": "Shenzhen Tomato Software Technology Co., Ltd.",
            "row": ["A Pomodoro timer inside a task manager: tasks, projects, reminders and reports", "Free; plan prices not in the listing", "4.8 (14,800 ratings)", "One app for the to-do list and the timer"],
            "best_for": "a full task manager with a Pomodoro timer built in.",
            "facts": [
                "The listing says it combines a Pomodoro timer with task management: you pick a task, set a timer for 25 minutes, then take a 5-minute break.",
                "It lists tasks and projects, recurring tasks, reminders, sub-tasks, color-coded priority, an estimated Pomodoro number per task and notes.",
                "It lists reports with total focus time, a Gantt chart of focus time and a calendar view of tracked time, and syncing between iPhone, Mac, iPad and Apple Watch.",
                "Version 9.0 (17 Dec 2026), iOS 15.0 or later.",
            ],
            "limits": "it has many features at once, which is more than you need for a short daily list, and the listing does not state plan prices.",
        },
        {
            "name": "Pomodoro - Focus Timer", "id": 1265128036, "anchor": "pomodoro-focus-timer",
            "developer": "DelightApps Corp.",
            "row": ["A timer list with working and break intervals, white noise and a task list", "Free; plan prices not in the listing", "4.7 (10,870 ratings)", "A timer that works offline, with widgets and Apple Watch"],
            "best_for": "a simple Pomodoro timer with widgets, Apple Watch and background sounds.",
            "facts": [
                "The listing lists a timer list, customizable working and break intervals, white noise played with the timer and a relaxing sound player.",
                "It lists iOS 14 widgets, Apple Watch complications, offline mode, dark mode and a customizable timer style and background image.",
                "It says you can manage your tasks using the Pomodoro technique and track your progress.",
                "Version 8.21.12 (27 Aug 2026), iOS 15.0 or later.",
            ],
            "limits": "the listing is a short list of features, and it does not describe projects or reminders.",
        },
        {
            "name": "FocusPomo · Pomodoro Timer", "id": 1528322796, "anchor": "focuspomo",
            "developer": "FocusPomo Apps Co., Ltd.",
            "row": ["A minimal Pomodoro timer with focus tasks and a tomato for each finished session", "Free; plan prices not in the listing", "4.8 (8,232 ratings)", "A calm timer across iPhone, Mac and Apple Watch"],
            "best_for": "a minimal timer that syncs through iCloud and has an independent Apple Watch app.",
            "facts": [
                "The listing says each completed Pomodoro gives you a small tomato and that it avoids addictive game-like rewards.",
                "It lists syncing through iCloud across Mac, iPhone, iPad and Apple Watch, focus statistics across different tasks and time ranges, and a calendar timeline of your focus time.",
                "It says the Apple Watch app works independently, so you can start a timer and create or edit focus tasks without the iPhone, and that the Mac app shows the timer in the menu bar.",
                "Version 5.4.2 (29 Nov 2026), iOS 15.0 or later.",
            ],
            "limits": "it is built around the Pomodoro method, and the listing does not state plan prices.",
        },
        {
            "name": "3 Tasks a Day: To Do List", "id": 1553693943, "anchor": "3-tasks", "ours": True,
            "developer": "Saga Ltd.",
            "row": ["Three tasks a day, each with a start/pause timer that keeps counting in the background", "Free; Pro is a one-time purchase", "5.0 (9 ratings)", "A short daily list where each task has its own timer"],
            "best_for": "choosing only three tasks a day and timing each one.",
            "facts": [
                "The listing says you write down three tasks each day and do them one at a time, with a Pomodoro-style start/pause timer on every task.",
                "It says the timer keeps counting in the background with the screen locked or the app closed.",
                "It lists Repeat Daily for tasks that come back each morning with their time at zero, a Home Screen widget with your three tasks, dark mode and a gentle tick sound or silence.",
                "Pro is a one-time purchase with no subscription: history with the time each task took, streaks, CSV export and four extra color themes. The three tasks, the timer, the widget and dark mode stay free. Version 1.4.6 (5 Nov 2026), iOS 18.0 or later.",
            ],
            "limits": "it has only 9 ratings, a limit of three tasks a day and no projects or reminders, and it needs iOS 18.0.",
        },
    ],
    "who": [
        "<strong>You want a game that rewards you for leaving your phone alone:</strong> Forest.",
        "<strong>You want the original 25-minute Pomodoro method and a study tracker:</strong> Focus Keeper.",
        "<strong>You want a full task manager with a timer built in:</strong> Focus To-Do.",
        "<strong>You want a simple timer with widgets and Apple Watch complications:</strong> Pomodoro - Focus Timer.",
        "<strong>You want a minimal timer that syncs across iPhone, Mac and Apple Watch:</strong> FocusPomo.",
        "<strong>You want only three tasks a day, each with its own timer:</strong> 3 Tasks a Day.",
    ],
    "cases": [
        "Studying for an exam in timed sessions (Focus Keeper, Focus To-Do).",
        "Keeping a to-do list and tracking the time each task takes (Focus To-Do, 3 Tasks a Day).",
        "Staying off the phone while you work (Forest).",
        "Starting a timer from your wrist (FocusPomo, Pomodoro - Focus Timer, Focus To-Do).",
    ],
    "method": [
        "On 19 December 2026 we searched the US App Store for the phrase the App Store suggests for \"task timer\" and for Pomodoro to-do apps, kept apps whose own description says they time work sessions or tasks, and looked up six with Apple's lookup data (name, seller, price, rating, version, date, minimum iOS and description).",
        "We did not install or test the apps. What each one does is what its listing says. Apps are ordered by number of ratings, highest first.",
        "Prices are only what a listing's text states. Content and availability change by country and can change after the checked date.",
    ],
    "faq": [
        ("What is the best task timer app for iPhone?",
         "It depends on what you want to time. Forest has the most ratings, about 49,700 at 4.8, and turns staying off your phone into a growing tree. Focus To-Do (4.8 over about 14,800 ratings) joins a Pomodoro timer to tasks, projects and reminders, and Focus Keeper (4.8 over about 31,800) sticks to the original 25-minute method."),
        ("What is the Pomodoro technique?",
         "Focus Keeper's listing describes it as choosing a task, setting the clock for 25 minutes, working until it rings and taking a 5-minute break, then a longer break of 20 to 30 minutes after 4 sessions. Focus To-Do's listing gives the same 25 and 5 minute rhythm."),
        ("Which task timer apps work on Apple Watch?",
         "FocusPomo lists an Apple Watch app that works independently of the iPhone, Focus To-Do lists syncing with Apple Watch, and Pomodoro - Focus Timer lists Apple Watch complications."),
        ("Is there a to-do list where every task has its own timer?",
         "3 Tasks a Day lists three tasks a day with a start/pause timer on each one that keeps counting in the background. Focus To-Do also ties a Pomodoro timer to each task and lists an estimated Pomodoro number per task."),
        ("Are task timer apps free?",
         "All six are free to download. 3 Tasks a Day keeps its three tasks, timer and widget free, with Pro as a one-time purchase, and Forest Plus is an optional upgrade with a free trial. The other listings do not state plan prices, so check the payment sheet in each app."),
    ],
    "sources": src("us"),
}

PAGES = [EN]
