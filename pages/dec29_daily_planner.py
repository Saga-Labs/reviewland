"""Best daily planner apps for iPhone. EN. 3 Tasks a Day: To Do List (Saga Ltd.) is the last entry:
the list is ordered by number of ratings and it has only 10.

Search term: "daily planner" (App Store search hints, US, 29 Dec 2026: "daily planner", "daily planner and to do list",
"daily planner: tasks & habits"). Apps taken from the US App Store search results for the same term.
Checked 2026-12-29: iTunes lookup (US) for the ten apps (name, seller, price, rating, version, date,
minimum iOS and description). What each app does comes only from each listing's own text.
"""

DAY = "2026-12-29"


def src(cc="us"):
    return [
        ("Structured: Daily Planner Todo (App Store)", f"https://apps.apple.com/{cc}/app/id1499198946"),
        ("Calendars: Schedule Planner (App Store)", f"https://apps.apple.com/{cc}/app/id608834326"),
        ("TickTick: To-Do List & Calendar (App Store)", f"https://apps.apple.com/{cc}/app/id626144601"),
        ("Routine Planner, Habit Tracker (App Store)", f"https://apps.apple.com/{cc}/app/id1450486923"),
        ("Weekly Planner - Diary, Notes (App Store)", f"https://apps.apple.com/{cc}/app/id1187285712"),
        ("Planner Pro - Daily Planner (App Store)", f"https://apps.apple.com/{cc}/app/id571588936"),
        ("Daily Planner, To-Do List (App Store)", f"https://apps.apple.com/{cc}/app/id6472804752"),
        ("TimeBloc - Daily Planner (App Store)", f"https://apps.apple.com/{cc}/app/id1476033780"),
        ("Daily Schedule Planner - MyDay (App Store)", f"https://apps.apple.com/{cc}/app/id1631348027"),
        ("3 Tasks a Day: To Do List (App Store)", f"https://apps.apple.com/{cc}/app/id1553693943"),
    ]


EN = {
    "group": "daily-planner", "lang": "en", "store": "us", "cover": None,
    "path": "best-daily-planner-apps-iphone/",
    "ct": "rl-daily-planner",
    "category": "Productivity",
    "published": DAY, "updated": DAY, "checked": DAY,
    "title": "Best Daily Planner Apps for iPhone (2026)",
    "h1": "Best daily planner apps for iPhone (2026)",
    "description": "Ten iPhone daily planner apps compared by how each listing says you plan the day: timeline blocks, calendars, routines, priorities and price. Checked on the App Store on 29 December 2026.",
    "llms": "Compares ten iPhone daily planner apps (Structured, Calendars, TickTick, Routinery, Weekly Planner, Planner Pro, PlanWiz, TimeBloc, MyDay and 3 Tasks a Day) by how each listing says you plan the day (timeline, calendar, routine or short priority list), price, rating and version. Checked on the US App Store on 29 December 2026.",
    "answer": [
        "Structured: Daily Planner Todo is the most-rated daily planner for iPhone, with about 170,500 ratings at 4.8, and its listing says it lays your tasks and calendar on a visual timeline you drag to block your time. Calendars by Readdle (4.7, about 123,500 ratings) suits a calendar-first day, TickTick (4.9, about 47,800) a task-first one, and Routinery (4.7, about 18,300) a day run as timed routine steps.",
        "If you want to plan less, not more, 3 Tasks a Day lists only three tasks a day with a timer on each. Every figure below is from each app's own US App Store listing on 29 December 2026.",
    ],
    "columns": ["App", "How you plan the day", "Price (US)", "Rating (US)", "Best for"],
    "table_note": "Price and rating are from the US App Store as of Dec 29, 2026. \"$0 to download\" means the app costs nothing to install; paid plans are described only as far as each listing's text states them, and most listings do not give a price. What each app offers comes from each app's own description, and we did not test the apps. Ratings are rounded to one decimal.",
    "apps": [
        {
            "name": "Structured: Daily Planner Todo", "id": 1499198946, "anchor": "structured",
            "developer": "unorderly GmbH",
            "row": ["A visual day timeline: tasks, calendar events and routines in order, with drag-and-drop time blocking", "$0 to download; Pro is monthly, yearly or lifetime, prices not in the listing", "4.8 (170,525 ratings)", "Time blocking on a timeline"],
            "best_for": "seeing the whole day as blocks on a timeline.",
            "facts": [
                "The listing says you map your tasks and calendar onto a visual timeline and block your time, and describes it as a planner for ADHD minds, busy professionals and students.",
                "It lists a drag-and-drop timeline, an inbox to capture ideas, sub-tasks with notes, a Pomodoro focus timer, Live Activities, interactive widgets, and sync across iPhone, iPad, Apple Watch and Mac.",
                "It says Pro connects calendars and Reminders, builds recurring tasks and routines, and adds AI day planning and a Replan feature that reschedules missed tasks. Pro is available monthly, annually or as a lifetime purchase.",
                "Version 5.0.3 (23 Dec 2026), iOS 18.0 or later.",
            ],
            "limits": "calendar and Reminders connection, recurring tasks and AI planning sit in Pro, and the listing does not state prices.",
        },
        {
            "name": "Calendars: Schedule Planner", "id": 608834326, "anchor": "calendars",
            "developer": "Readdle Technologies Limited",
            "row": ["A calendar with an agenda planner, a task list and habits, synced with Google Calendar and iCloud", "$0 to download; plan prices not in the listing", "4.7 (123,546 ratings)", "A calendar-first day"],
            "best_for": "planning the day around your calendar events.",
            "facts": [
                "The listing calls it an all-in-one calendar, task manager, daily planner and habit tracker for Mac, iPhone, iPad and Apple Watch.",
                "It lists daily, weekly and monthly views, a built-in agenda planner, adding events or to-dos in natural language, routines and habits, color coding and widgets.",
                "It lists syncing with Google Calendar, iCloud and more, joining Zoom, Google Meet or GoToMeeting calls from the calendar, and a guided productivity course.",
                "Version 5.41.7 (15 Dec 2026), iOS 18.2 or later.",
            ],
            "limits": "it is a full calendar app, which is more than you need for a short list, and the listing does not state plan prices.",
        },
        {
            "name": "TickTick: To-Do List & Calendar", "id": 626144601, "anchor": "ticktick",
            "developer": "Appest Limited",
            "row": ["A task manager with lists, reminders, priorities, calendar views and a Pomo timer", "$0 to download; Premium is a subscription, price not in the listing", "4.9 (47,773 ratings)", "A task-first day with reminders"],
            "best_for": "a full to-do system with calendar views and reminders.",
            "facts": [
                "The listing says TickTick is always free and that you can upgrade to a Premium account for the most advanced features.",
                "It lists multiple reminders, flexible calendar views and integrations, recurring tasks, checklists, four priority levels, shared lists, tags, attachments and location reminders.",
                "It lists a Pomo timer, habit goals, Siri task creation, voice task entry with AI and an AI Assistant for planning.",
                "Version 8.3.10 (23 Nov 2026), iOS 15.5 or later.",
            ],
            "limits": "the many options make it heavier than a one-screen planner, and Premium raises list, task and reminder limits.",
        },
        {
            "name": "Routine Planner, Habit Tracker", "id": 1450486923, "anchor": "routinery",
            "developer": "Routinery Corp.",
            "row": ["Routines broken into steps of 1 to 5 minutes, each on its own timer with a voice that calls the next step", "$0 to download; Premium is monthly, 6-month or yearly, prices not in the listing", "4.7 (18,343 ratings)", "A day run as a timed routine"],
            "best_for": "running morning, study or bedtime routines step by step.",
            "facts": [
                "The listing calls it a habit tracker, routine tracker and day planner in one, and says each step runs on its own timer while a voice reads out what comes next.",
                "It lists a home screen widget with today's list, Apple Watch, Siri Shortcuts, a pomodoro, undated tasks and weekly repeats, and viewing the day as a list, a calendar or a timeline.",
                "It says the free plan allows 2 routines and shows ads, that Premium lifts the routine cap and removes ads, and that there is no account to create. It lists connecting to ChatGPT, Claude and others over MCP in the free plan.",
                "Version 3.30.11 (15 Dec 2026), iOS 15.5 or later, rated 17+.",
            ],
            "limits": "the free plan is capped at 2 routines and shows ads, and the app is rated 17+.",
        },
        {
            "name": "Weekly Planner - Diary, Notes", "id": 1187285712, "anchor": "weekly-planner",
            "developer": "Digital Legal Tech, Societatea cu Raspundere Limitata",
            "row": ["A paper-style week view with appointments, to-do lists, tasks and notes", "$0 to download; PRO is $5.99 once, with a 7-day trial, per the listing", "4.7 (15,900 ratings)", "A paper-planner feel, a week at a time"],
            "best_for": "a simple weekly page instead of a timeline.",
            "facts": [
                "The listing says you plan your life a week at a time, adding appointments, to-do lists, tasks and recurring events, with a note page one tap away.",
                "It says you can start with the free version or a 7-day trial of PRO, and that PRO can be bought for $5.99 for a lifetime with no monthly or annual fees.",
                "It lists PRO features such as password lock, iCloud and Google Cloud sync, printable PDFs, recurring events, search and one-, two-, four-day or weekly views. Additional designs are in-app purchases.",
                "Version 2.4.1 (16 Dec 2026), iOS 18.0 or later.",
            ],
            "limits": "it plans by the week rather than the hour, and sync, search and recurring events need PRO.",
        },
        {
            "name": "Planner Pro - Daily Planner", "id": 571588936, "anchor": "planner-pro",
            "developer": "Hangzhou Beesoft Information Technology Co., Ltd.",
            "row": ["Day, week and month views for events, tasks and notes in one place, synced with iOS calendars", "$0 to download; the optional full version is a yearly subscription, price not in the listing", "4.5 (13,284 ratings)", "Events, tasks and notes in one view"],
            "best_for": "events, tasks and notes together in one planner.",
            "facts": [
                "The listing says it combines events, tasks and notes in one place, with events synced from iOS calendars.",
                "It lists tasks and projects with sub-tasks, recurring tasks, 25 priorities, a reminder per task, notes with sketches and audio, and a focus timer with white noise.",
                "It says the optional full version adds a week view for events, projects and recurring tasks, schedule export and no ads, and that the subscription auto-renews each year.",
                "Version 8.2.6 (17 Dec 2026), iOS 15.0 or later.",
            ],
            "limits": "it has the lowest rating among the large apps here (4.5), and the full version is a yearly subscription.",
        },
        {
            "name": "Daily Planner, To-Do List (PlanWiz)", "id": 6472804752, "anchor": "planwiz",
            "developer": "jinal alagiya",
            "row": ["A daily planner and to-do list with 2000+ templates, priorities and appointments", "$0 to download; PlanWiz Pro is a subscription, price not in the listing", "4.8 (12,820 ratings)", "Template-based planning for work and family"],
            "best_for": "starting from a ready-made planner template.",
            "facts": [
                "The listing calls PlanWiz a simple daily planner and to-do list and says you can plan appointments, set daily priorities and plan tomorrow before the day begins.",
                "It lists 2000+ customizable planner templates (daily, weekly, monthly, work, family and goal planners), colors, fonts, layouts, photos and stickers.",
                "It says PlanWiz Pro is a subscription that renews automatically unless turned off at least 24 hours before the period ends.",
                "Version 4.96 (14 Dec 2026), iOS 15.0 or later.",
            ],
            "limits": "the listing is mostly a list of templates, and the Pro price is not stated.",
        },
        {
            "name": "TimeBloc - Daily Planner", "id": 1476033780, "anchor": "timebloc",
            "developer": "Kodeon, Inc.",
            "row": ["Your day as colour-coded time blocks with live countdowns, routines and calendar import", "$0 to download; Premium after a free trial, price not in the listing", "4.3 (7,408 ratings)", "Time blocks and Lock Screen widgets"],
            "best_for": "feeling how much time you have left in the day.",
            "facts": [
                "The listing says TimeBloc turns your day into visual, colour-coded blocks with icons, tags and live countdowns.",
                "It lists timelines you can reschedule by dragging, routines you plan once, calendar integration, notifications, statistics, and Home Screen and Lock Screen widgets.",
                "It lists Premium as unlimited routines, unlimited calendars, advanced notifications and statistics, charged after a free trial.",
                "Version 3.0.7 (29 Sep 2026), iOS 16.0 or later.",
            ],
            "limits": "it has the lowest rating among the large apps here (4.3), and routines, calendars and statistics need Premium.",
        },
        {
            "name": "Daily Schedule Planner - MyDay", "id": 1631348027, "anchor": "myday",
            "developer": "Zipo Apps Ltd.",
            "row": ["An hourly planner with time blocks, routines, a checklist, a daily calendar and a visual timeline", "$0 to download; plan prices not in the listing", "4.6 (767 ratings)", "Hour-by-hour planning with a focus timer"],
            "best_for": "an hourly schedule with a timer for each task.",
            "facts": [
                "The listing says MyDay breaks your day into hours with time blocks and describes a daily planner, a routine planner and a checklist.",
                "It lists a daily calendar, a study calendar, a visual timeline, an inbox called Mindbox, advanced notifications and a focus timer for each task.",
                "It lists dark mode, color coding and customizable widgets.",
                "Version 1.7.5 (20 Aug 2026), iOS 16.0 or later.",
            ],
            "limits": "the listing does not state plan prices, and the last update was in August 2026.",
        },
        {
            "name": "3 Tasks a Day: To Do List", "id": 1553693943, "anchor": "3-tasks", "ours": True,
            "developer": "Saga Ltd.",
            "row": ["Three tasks a day, done one at a time, each with a start/pause timer", "$0 to download; Pro is a one-time purchase with no subscription", "5.0 (10 ratings)", "A day cut down to three priorities"],
            "best_for": "choosing only three priorities for the day and timing each one.",
            "facts": [
                "The listing says each day you write down three tasks, the ones that really matter, and do them one at a time with a Pomodoro-style start/pause timer on each.",
                "It says the timer keeps counting in the background with the screen locked or the app closed, and lists Repeat Daily for tasks that come back each morning with their time at zero, a Home Screen widget with your three tasks and dark mode.",
                "Pro is a one-time purchase with no subscription: history with the time each task took, streaks, CSV export and four extra color themes. The three tasks, the timer, the widget and dark mode are not part of Pro.",
                "Version 1.4.6 (5 Nov 2026), iOS 18.0 or later.",
            ],
            "limits": "it has only 10 ratings, a limit of three tasks a day, and no calendar, hourly blocks or reminders.",
        },
    ],
    "who": [
        "<strong>You want to block your day on a timeline:</strong> Structured or TimeBloc.",
        "<strong>You plan around calendar events:</strong> Calendars.",
        "<strong>You want a full task system with reminders and priorities:</strong> TickTick.",
        "<strong>You want your day run as timed routine steps:</strong> Routinery.",
        "<strong>You like a paper-style page and a one-time price:</strong> Weekly Planner.",
        "<strong>You want events, tasks and notes in one view:</strong> Planner Pro.",
        "<strong>You want ready-made planner templates:</strong> PlanWiz.",
        "<strong>You want an hourly schedule with a timer per task:</strong> MyDay.",
        "<strong>You want only three priorities a day:</strong> 3 Tasks a Day.",
    ],
    "cases": [
        "Blocking time for work and study on a timeline (Structured, TimeBloc, MyDay).",
        "Planning around meetings and calendar events (Calendars, Planner Pro, Structured in Pro).",
        "Running a morning or bedtime routine in order (Routinery, Structured, TimeBloc).",
        "Cutting the day down to the few things that matter (3 Tasks a Day).",
        "Seeing today's plan without opening the app (Structured, TimeBloc, Routinery, 3 Tasks a Day, Calendars and MyDay list widgets).",
    ],
    "method": [
        "On 29 December 2026 we searched the US App Store for \"daily planner\", a phrase the App Store suggests, kept apps whose own listing describes planning a day (timeline, calendar, routine, week page or short priority list), and looked up ten with Apple's lookup data (name, seller, price, rating, version, date, minimum iOS and description).",
        "We did not install or test the apps. What each one does is what its listing says. Apps are ordered by number of ratings, highest first.",
        "Prices are only what a listing's text states. Content and availability change by country and can change after the checked date.",
    ],
    "faq": [
        ("What is the best daily planner app for iPhone?",
         "It depends on how you plan. Structured has the most ratings, about 170,500 at 4.8, and plans the day on a visual timeline. Calendars (4.7, about 123,500 ratings) is calendar-first, TickTick (4.9, about 47,800) is task-first, and Routinery (4.7, about 18,300) runs the day as timed routine steps."),
        ("What is the difference between a daily planner and a to-do list?",
         "A to-do list holds tasks. A daily planner also puts them on today, with a time block, a calendar slot or a routine step. Structured, TimeBloc and MyDay list timelines or time blocks, while 3 Tasks a Day lists only three tasks a day with a timer on each."),
        ("Do daily planner apps have a Home Screen widget?",
         "Several listings say so: Structured lists interactive widgets, TimeBloc lists Home Screen and Lock Screen widgets, Routinery lists a widget with today's list, and 3 Tasks a Day lists a widget with your three tasks. Calendars and MyDay mention widgets without detail."),
        ("Is there a daily planner without a subscription?",
         "Weekly Planner lists a $5.99 PRO purchase for a lifetime with no monthly or annual fees, Structured lists a lifetime Pro option, and 3 Tasks a Day lists a one-time Pro purchase with no subscription. TickTick, PlanWiz, Planner Pro and TimeBloc list subscriptions for their paid plans."),
        ("Do daily planner apps cost money?",
         "All ten cost $0 to download. Most have paid plans, and only Weekly Planner states a price in its listing, so check the payment sheet in each app."),
    ],
    "sources": src("us"),
}

PAGES = [EN]
