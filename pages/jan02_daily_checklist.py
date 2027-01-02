"""Best daily checklist apps for iPhone. EN. 3 Tasks a Day: To Do List (Saga Ltd.) is the last entry:
the list is ordered by number of ratings and it has only 11.

Search term: "daily checklist" (App Store search hints, US, 2 Jan 2027: "daily checklist free", "daily checklist widget",
"daily checklist", "daily checklist reset"). Apps taken from the US App Store search results for the same term.
Angle: a list you check off every day versus a habit tracker or a full planner.
Checked 2027-01-02: iTunes lookup (US) for the six apps (name, seller, price, rating, version, date,
minimum iOS, age rating and description). What each app does comes only from each listing's own text.
"""

DAY = "2027-01-02"


def src(cc="us"):
    return [
        ("Microsoft To Do (App Store)", f"https://apps.apple.com/{cc}/app/id1212616790"),
        ("Structured: Daily Planner Todo (App Store)", f"https://apps.apple.com/{cc}/app/id1499198946"),
        ("To Do List MinimaList & Widget (App Store)", f"https://apps.apple.com/{cc}/app/id993066159"),
        ("Routine Planner, Habit Tracker (App Store)", f"https://apps.apple.com/{cc}/app/id1450486923"),
        ("Daily Checklist: CheckYourList (App Store)", f"https://apps.apple.com/{cc}/app/id1571623264"),
        ("3 Tasks a Day: To Do List (App Store)", f"https://apps.apple.com/{cc}/app/id1553693943"),
    ]


EN = {
    "group": "daily-checklist", "lang": "en", "store": "us", "cover": None,
    "path": "best-daily-checklist-apps-iphone/",
    "ct": "rl-daily-checklist",
    "category": "Productivity",
    "published": DAY, "updated": DAY, "checked": DAY,
    "title": "Best Daily Checklist Apps for iPhone (2027)",
    "h1": "Best daily checklist apps for iPhone (2027)",
    "description": "Six iPhone apps compared for a daily checklist: repeatable lists, a daily planner view, routines with timers, widgets and price. Checked on the App Store on 2 January 2027.",
    "llms": "Compares six iPhone apps for a daily checklist (Microsoft To Do, Structured, MinimaList, Routinery, CheckYourList and 3 Tasks a Day) by what each listing says about repeating lists, daily planning, widgets, timers, price, rating and version. Checked on the US App Store on 2 January 2027.",
    "answer": [
        "Microsoft To Do is the most-rated daily checklist app for iPhone, with about 272,500 ratings at 4.7, and its listing describes a My Day planner with suggested tasks. If what you want is one list that you check off and reset, Daily Checklist: CheckYourList (4.7, about 294 ratings) is built for repeatable lists.",
        "Structured adds a visual timeline, MinimaList a simple list with widgets, and Routinery runs routines step by step with timers. Every figure below is from each app's own US App Store listing on 2 January 2027.",
    ],
    "columns": ["App", "What the listing says it does for a daily list", "Price (US)", "Rating (US)", "Best for"],
    "table_note": "Price and rating are from the US App Store as of Jan 2, 2027. \"Free\" means free to download; plan prices are shown only where the listing text states them. What each app does comes from its own description, and we did not test the apps. Ratings are rounded to one decimal.",
    "apps": [
        {
            "name": "Microsoft To Do", "id": 1212616790, "anchor": "microsoft-todo",
            "developer": "Microsoft Corporation",
            "row": ["Task lists with a My Day planner and suggested tasks, reminders, recurring due dates and shared lists", "Free", "4.7 (272,485 ratings)", "A free list that syncs with Outlook and Microsoft 365"],
            "best_for": "a free list app with a daily My Day view, if you already use Microsoft 365.",
            "facts": [
                "The listing describes My Day, a personalized daily planner with suggested tasks, and lists you can share and sync across devices.",
                "It lists one-time or recurring due dates and reminders, steps inside a task, notes, attachments of up to 25 MB and colorful themes with dark mode.",
                "It says tasks sync with Microsoft 365 and Outlook, and that To Do is free.",
                "Version 2.185 (23 Dec 2026), iOS 17.6 or later, rated 4+.",
            ],
            "limits": "it is a general task manager rather than a list you reset each day, and it is built around Microsoft accounts.",
        },
        {
            "name": "Structured: Daily Planner Todo", "id": 1499198946, "anchor": "structured",
            "developer": "unorderly GmbH",
            "row": ["A visual day planner with a drag-and-drop timeline, inbox, sub-tasks, Pomodoro timer and widgets", "Free; Pro is monthly, annual or lifetime, prices not in the listing", "4.8 (170,710 ratings)", "Planning the day on a timeline"],
            "best_for": "seeing the day as a timeline instead of a list.",
            "facts": [
                "The listing says you map tasks and calendar onto a visual timeline and lists a free drag-and-drop day planner with an inbox, sub-tasks with notes, a Pomodoro focus timer, Live Activities and interactive widgets.",
                "It says it syncs across iPhone, iPad, Apple Watch and Mac, and lists VoiceOver, Voice Control and a dyslexia-friendly font.",
                "Pro lists calendar and Reminders connections, recurring tasks and routines, AI-powered day planning and automatic rescheduling of missed tasks, available monthly, annually or as a lifetime purchase. Prices are not in the listing.",
                "Version 5.0.3 (23 Dec 2026), iOS 18.0 or later, rated 4+.",
            ],
            "limits": "recurring tasks and routines are listed under Pro, and it is a planner rather than a simple checklist.",
        },
        {
            "name": "To Do List MinimaList & Widget", "id": 993066159, "anchor": "minimalist",
            "developer": "Inner Grow Limited",
            "row": ["A simple list with colored lists, Home Screen and Lock Screen widgets, repeating and location reminders, sub-tasks and a focus timer", "Free; Premium $0.99 a month or $5.99 a year", "4.8 (50,388 ratings)", "A simple list with widgets and reminders"],
            "best_for": "a plain colorful list with widgets and repeating reminders.",
            "facts": [
                "The listing calls it a to-do list, a reminder, a checklist and a task manager, with colored lists, customizable themes and shared lists.",
                "It lists Home Screen and Lock Screen widgets, a Today widget to create and complete tasks, repeated time-based and location-based reminders, sub-tasks, Siri and Apple Calendar syncing.",
                "It lists a focus timer with Pomodoro, count down and count up, and Face ID or Touch ID protection.",
                "It says MinimaList is free and Premium costs $0.99 a month or $5.99 a year. Version 2.27.12 (1 Jan 2027), iOS 15.0 or later, rated 4+.",
            ],
            "limits": "it is a general list app, and its long feature list is more than a three-item daily list needs.",
        },
        {
            "name": "Routine Planner, Habit Tracker", "id": 1450486923, "anchor": "routinery",
            "developer": "Routinery Corp.",
            "row": ["Routines broken into 1 to 5 minute steps, each with a timer and a voice that calls the next step, plus reminders, widgets and streaks", "Free; paid plan, price not in the listing", "4.7 (18,367 ratings)", "Morning and evening routines that run themselves"],
            "best_for": "routines you want to run step by step with a timer and a voice.",
            "facts": [
                "The listing describes a habit tracker, routine tracker and day planner where you stack small habits into a routine and each step runs on its own timer while a voice says what comes next.",
                "It lists reminders on chosen weekdays, a home screen widget with today's list, Pomodoro that announces the next task, sharing a routine with family or a friend, and a plant that grows for each day of a streak.",
                "It says you can ask ChatGPT or Claude to build a routine through its MCP server, included in the free plan.",
                "Version 3.30.11 (15 Dec 2026), iOS 15.5 or later, rated 17+.",
            ],
            "limits": "it is a routine runner rather than a quick checklist, and it is rated 17+.",
        },
        {
            "name": "Daily Checklist: CheckYourList", "id": 1571623264, "anchor": "checkyourlist",
            "developer": "Brighten Labs, LLC",
            "row": ["Repeatable checklists you check off and then uncheck all at once, for packing lists, daily routines and cleaning lists, synced with iCloud and Shortcuts", "Free to download", "4.7 (294 ratings)", "A list you reset and reuse"],
            "best_for": "a list you check off and reset so it is ready for the next time.",
            "facts": [
                "The listing says it lets you make repeatable checklists, check items off, and uncheck the entire list when it is complete so it is ready to go again.",
                "It names packing lists, daily routines, cleaning lists and things you take with you, and says it is built to help with ADHD, with the developer's own story.",
                "It says lists sync across iOS and watchOS with iCloud and that it integrates with Apple Shortcuts.",
                "Version 1.7 (23 Jul 2026), iOS 17.0 or later, rated 4+.",
            ],
            "limits": "it has few ratings and was last updated in July 2026.",
        },
        {
            "name": "3 Tasks a Day: To Do List", "id": 1553693943, "anchor": "3-tasks", "ours": True,
            "developer": "Saga Ltd.",
            "row": ["Three tasks per day, each with a start and pause timer, Repeat Daily, a home screen widget and dark mode", "Free; 3 Tasks Pro is a one-time purchase, price not in the listing", "5.0 (11 ratings)", "Choosing only three things each day"],
            "best_for": "picking three priorities for the day and doing them one at a time with a timer.",
            "facts": [
                "The listing says each day you write down three tasks and get them done one at a time, with a timer on each, and that the free version includes the three tasks, the timer, the widget and dark mode.",
                "It lists a start and pause timer that keeps counting in the background, Repeat Daily, which brings a task back each morning with its time at zero, a small celebration when you finish a task and a home screen widget with your three tasks.",
                "It says 3 Tasks Pro is a one-time purchase with no subscription and adds history, streak, CSV export and four extra color themes.",
                "Version 1.4.6 (5 Nov 2026), iOS 18.0 or later, rated 4+.",
            ],
            "limits": "it holds only three tasks a day, so it does not replace a long list, and it has 11 ratings.",
        },
    ],
    "who": [
        "<strong>You want a free list with a My Day view:</strong> Microsoft To Do.",
        "<strong>You want your day on a visual timeline:</strong> Structured.",
        "<strong>You want a simple list with widgets and repeating reminders:</strong> MinimaList.",
        "<strong>You want routines that run step by step with timers:</strong> Routinery.",
        "<strong>You want one list you check off and reset:</strong> Daily Checklist: CheckYourList.",
        "<strong>You want only three tasks a day, each with a timer:</strong> 3 Tasks a Day.",
    ],
    "cases": [
        "A list you reset and reuse, such as packing or cleaning (CheckYourList).",
        "A daily planner view with suggested tasks (Microsoft To Do, Structured).",
        "Home Screen or Lock Screen widgets for today's list (MinimaList, Routinery, 3 Tasks a Day, Structured).",
        "Morning and evening routines with steps and timers (Routinery, Structured).",
        "Limiting the day to three priorities (3 Tasks a Day).",
    ],
    "method": [
        "On 2 January 2027 we searched the US App Store for \"daily checklist\", a phrase the App Store suggests, kept apps whose own listing describes a daily list, a repeatable checklist or daily planning, and read six with Apple's lookup data (name, seller, price, rating, version, date, minimum iOS, age rating and description).",
        "We did not install or test the apps. What each one does is what its listing says, and where a listing is silent we say so. Apps are ordered by number of ratings, highest first.",
        "Prices are only what a listing's text states. Content and availability change by country and can change after the checked date.",
    ],
    "faq": [
        ("What is the best daily checklist app for iPhone?",
         "It depends on the kind of list. Microsoft To Do has the most ratings, about 272,500 at 4.7, and lists a My Day planner. Structured (4.8, about 170,700 ratings) lists a visual timeline, and Daily Checklist: CheckYourList (4.7, about 294 ratings) lists repeatable checklists you can uncheck and reuse."),
        ("How do I reuse a checklist every day on iPhone?",
         "Use an app that resets the list. CheckYourList says you can uncheck the entire list so it is ready to go again, and 3 Tasks a Day says Repeat Daily brings a task back each morning with its time at zero. MinimaList and Microsoft To Do list repeating reminders and recurring due dates."),
        ("Is there a free daily checklist app for iPhone?",
         "All six are free to download. Microsoft To Do says it is free, MinimaList says Premium costs $0.99 a month or $5.99 a year, and 3 Tasks a Day says the three tasks, timer, widget and dark mode stay free with Pro as a one-time purchase. Check the payment sheet before you subscribe."),
        ("Which daily checklist apps have a widget?",
         "MinimaList lists Home Screen and Lock Screen widgets, Structured lists interactive widgets, Routinery lists a home screen widget with today's list, and 3 Tasks a Day lists a home screen widget with your three tasks."),
        ("Is a habit tracker the same as a daily checklist?",
         "Not quite. A checklist is a list of things to do or bring that you tick off and reset, while a habit tracker focuses on streaks and stats. Routinery and CheckYourList sit closest to each side, and the CheckYourList listing says apps that focus on repeatable lists are often about streaks and habits."),
    ],
    "sources": src("us"),
}

PAGES = [EN]
