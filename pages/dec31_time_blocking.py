"""Best time blocking apps for iPhone. EN. 3 Tasks a Day: To Do List (Saga Ltd.) is the last entry:
the list is ordered by number of ratings and it has only 10.

Search term: "time blocking" (App Store search hints, US, 31 Dec 2026: "time blocking for productivity",
"time blocking", "time blocking free"). Apps taken from the US App Store search results for the same term.
Checked 2026-12-31: iTunes lookup (US) for the five apps (name, seller, price, rating, version, date,
minimum iOS, age rating and description). What each app does comes only from each listing's own text.
"""

DAY = "2026-12-31"


def src(cc="us"):
    return [
        ("Structured: Daily Planner Todo (App Store)", f"https://apps.apple.com/{cc}/app/id1499198946"),
        ("TimeBloc - Daily Planner (App Store)", f"https://apps.apple.com/{cc}/app/id1476033780"),
        ("TimeFinder: Schedule Planner (App Store)", f"https://apps.apple.com/{cc}/app/id1347447233"),
        ("Time Blocking for ADHD: Align (App Store)", f"https://apps.apple.com/{cc}/app/id6740183716"),
        ("3 Tasks a Day: To Do List (App Store)", f"https://apps.apple.com/{cc}/app/id1553693943"),
    ]


EN = {
    "group": "time-blocking", "lang": "en", "store": "us", "cover": None,
    "path": "best-time-blocking-apps-iphone/",
    "ct": "rl-time-blocking",
    "category": "Productivity",
    "published": DAY, "updated": DAY, "checked": DAY,
    "title": "Best Time Blocking Apps for iPhone (2026)",
    "h1": "Best time blocking apps for iPhone (2026)",
    "description": "Five iPhone apps compared for time blocking: visual timelines, drag and drop, calendar sync, widgets, focus timers and price. Checked on the App Store on 31 December 2026.",
    "llms": "Compares five iPhone apps for time blocking (Structured, TimeBloc, TimeFinder, Align and 3 Tasks a Day) by what each listing says about timelines, drag and drop, calendar sync, widgets and focus timers, plus price, rating and version. Checked on the US App Store on 31 December 2026.",
    "answer": [
        "Structured is the most-rated time blocking planner for iPhone, with about 170,600 ratings at 4.8, and its listing describes a visual timeline you drag tasks onto. TimeFinder, TimeBloc and Align also lay your day out as blocks, with different strengths in calendar sync, routines and ADHD-friendly design.",
        "If you only want a short list with a timer on each task and no timeline, 3 Tasks a Day does that. Every figure below is from each app's own US App Store listing on 31 December 2026.",
    ],
    "columns": ["App", "How it blocks your day (per listing)", "Price (US)", "Rating (US)", "Best for"],
    "table_note": "Price and rating are from the US App Store as of Dec 31, 2026. \"$0 to download\" means the app costs nothing to install; paid plans are described only as far as each listing's text states them. What each app does comes from its own description, and we did not test the apps. Ratings are rounded to one decimal.",
    "apps": [
        {
            "name": "Structured: Daily Planner Todo", "id": 1499198946, "anchor": "structured",
            "developer": "unorderly GmbH",
            "row": ["A visual drag-and-drop timeline of tasks, events and routines", "$0 to download; Pro monthly, annual or lifetime, prices not in the listing", "4.8 (170,635 ratings)", "A timeline that also holds routines"],
            "best_for": "seeing the whole day on one timeline, with tasks and routines in order.",
            "facts": [
                "The listing says you map tasks and calendar onto a visual timeline and \"block your time\". Free features include a drag-and-drop timeline, an inbox, sub-tasks with notes and a Pomodoro focus timer.",
                "It lists sync across iPhone, iPad, Apple Watch and Mac, Live Activities and interactive widgets, and accessibility features such as VoiceOver and a dyslexia-friendly font.",
                "It says Structured Pro adds calendar and Reminders connections, recurring tasks and routines, AI day planning and an automatic replan of missed tasks. Pro is sold monthly, annually or as a lifetime purchase; the prices are not in the listing.",
                "Version 5.0.3 (23 Dec 2026), iOS 18.0 or later, rated 4+.",
            ],
            "limits": "calendar sync, routines and replanning sit in Pro, and it needs iOS 18.0 or later.",
        },
        {
            "name": "TimeBloc - Daily Planner", "id": 1476033780, "anchor": "timebloc",
            "developer": "Kodeon, Inc.",
            "row": ["Colour-coded blocks with icons, tags and live countdowns on a timeline", "$0 to download; Premium is a subscription after a free trial, price not in the listing", "4.3 (7,407 ratings)", "A colourful day with Home and Lock Screen widgets"],
            "best_for": "planning a routine once and seeing the day as colour-coded blocks.",
            "facts": [
                "The listing says it turns your day into visual, colour-coded blocks with icons, tags and live countdowns, which you can drag and drop to reschedule.",
                "It lists Routines you plan once, calendar integration, Home Screen and Lock Screen widgets, notifications for every event and statistics over time.",
                "It says Premium adds unlimited routines, unlimited calendars, advanced notifications and statistics, as a subscription that renews automatically after a free trial.",
                "Version 3.1.0 (30 Dec 2026), iOS 16.0 or later, rated 4+.",
            ],
            "limits": "it has the lowest rating among the larger apps here (4.3), and routines, calendars and statistics are Premium.",
        },
        {
            "name": "TimeFinder: Schedule Planner", "id": 1347447233, "anchor": "timefinder",
            "developer": "TimeFinder, LLC",
            "row": ["Drag tasks from lists into flexible 5 to 60 minute blocks, with day and week views", "$0 to download; some features need a subscription, price not in the listing", "4.6 (1,958 ratings)", "Plans that bend when the day changes"],
            "best_for": "a day plan you can shift with one tap when you run late.",
            "facts": [
                "The listing describes dragging tasks from your lists into a schedule, in blocks of 5, 10, 15, 30 or 60 minutes, with colour coding and day, week, month and agenda views.",
                "When the day changes it lists Schedule Shift (move tasks earlier or later in one tap), Task Rollover and a Task Bucket for tasks committed to a date but not a time. Some of these are marked as subscription features.",
                "It lists a Focus Mode timer, Apple Watch, Home Screen and Lock Screen widgets, Live Activities, calendar sync with Apple, Google and Outlook, and two-way sync with Apple Reminders. It says the plan works offline.",
                "Version 10.0.42 (17 Dec 2026), iOS 15.0 or later, rated 4+.",
            ],
            "limits": "several features are marked as subscription-only, and the price is not in the listing.",
        },
        {
            "name": "Time Blocking for ADHD: Align", "id": 6740183716, "anchor": "align",
            "developer": "Oscar Vicente Gonzalez Greco",
            "row": ["Unlimited time blocks on a daily timeline that syncs with your calendars", "$0 to download; Align Plus is a subscription with a free trial or a one-time lifetime purchase, prices not in the listing", "4.6 (64 ratings)", "A free timeline with widgets that check off blocks"],
            "best_for": "a free, unlimited timeline with widgets you can tick off from the Lock Screen.",
            "facts": [
                "The listing says the free version has unlimited time blocks, drag and drop, resizing by dragging, icons and colours, recurring blocks and custom alerts.",
                "It says events from the calendars you choose appear as time blocks, and new blocks are saved back to them. Home Screen and Lock Screen widgets show what is next, check off blocks and add one.",
                "It says Align Plus adds a Focus timer with history, Insights and streaks. It also lists an iPad version.",
                "Made by an independent developer, per the listing. Version 2.4.1 (23 Dec 2026), iOS 18.6 or later, rated 4+.",
            ],
            "limits": "it has only 64 ratings, and it needs iOS 18.6 or later.",
        },
        {
            "name": "3 Tasks a Day: To Do List", "id": 1553693943, "anchor": "3-tasks", "ours": True,
            "developer": "Saga Ltd.",
            "row": ["No timeline: three tasks a day, each with a start and pause timer", "$0 to download; Pro is a one-time purchase with no subscription", "5.0 (10 ratings)", "A very short plan with a timer on each task"],
            "best_for": "a plan of only three tasks, each timed one at a time.",
            "facts": [
                "The listing says each day you write down three tasks and do them one at a time, with a Pomodoro-style start and pause timer on each.",
                "It lists a timer that keeps counting with the screen locked, Repeat Daily, a Home Screen widget with your three tasks, dark mode, and no ads or account.",
                "It says the three tasks, the timer, the widget and dark mode stay free. Pro is a one-time purchase with no subscription: history, streaks, CSV export and four extra colour themes.",
                "Version 1.4.6 (5 Nov 2026), iOS 18.0 or later, rated 4+.",
            ],
            "limits": "it has no timeline, calendar or time slots, only 10 ratings, and a limit of three tasks a day.",
        },
    ],
    "who": [
        "<strong>You want the whole day on one timeline:</strong> Structured.",
        "<strong>You want colour-coded blocks and routines:</strong> TimeBloc.",
        "<strong>You want to shift the plan when you run late:</strong> TimeFinder.",
        "<strong>You want a free, unlimited timeline:</strong> Align.",
        "<strong>You want only three timed tasks, no timeline:</strong> 3 Tasks a Day.",
    ],
    "cases": [
        "Dragging tasks onto a timeline (Structured, TimeBloc, TimeFinder, Align).",
        "Seeing your calendar events as blocks (Structured, TimeBloc, TimeFinder, Align).",
        "Moving the plan when the day changes (TimeFinder, Align, Structured's replan in Pro).",
        "Checking blocks off from the Lock Screen (Align).",
        "Timing one task at a time with no schedule (3 Tasks a Day, or the focus timers in Structured, TimeFinder and Align).",
    ],
    "method": [
        "On 31 December 2026 we searched the US App Store for \"time blocking\", a phrase the App Store suggests, kept apps whose own listing describes planning the day in blocks or a timeline (plus one short-list planner with a timer), and read five with Apple's lookup data (name, seller, price, rating, version, date, minimum iOS, age rating and description).",
        "We did not install or test the apps. What each app does is what its listing says. Apps are ordered by number of ratings, highest first.",
        "Prices are only what a listing's text states. Content and availability change by country and can change after the checked date.",
    ],
    "faq": [
        ("What is the best time blocking app for iPhone?",
         "It depends on how you plan. Structured has the most ratings by far, about 170,600 at 4.8, and lists a drag-and-drop timeline with a Pomodoro timer in its free features. TimeFinder (4.6, about 2,000 ratings) lists blocks of 5 to 60 minutes with a one-tap Schedule Shift, and TimeBloc (4.3, about 7,400) lists colour-coded blocks with routines."),
        ("Is there a free time blocking app for iPhone?",
         "All five cost $0 to download. Align says its free version has unlimited time blocks, calendar sync and widgets, and Structured lists a free timeline. TimeBloc, TimeFinder and Structured keep some features, such as routines or calendar sync, in paid plans, so check the payment sheet in each app."),
        ("Can a time blocking app sync with my calendar?",
         "Four of the five say so. Structured connects calendars and Reminders in Pro, TimeBloc lists calendar integration, TimeFinder lists sync with Apple, Google and Outlook calendars, and Align shows events from the calendars you choose as time blocks."),
        ("Which time blocking apps are made for ADHD?",
         "Align has ADHD in its name and lists a daily timeline for people whose to-do list never fits the day. Structured and TimeFinder also say in their listings that they are built for ADHD minds, and TimeFinder says it started as its developer's answer to his own ADHD."),
        ("Is 3 Tasks a Day a time blocking app?",
         "No. It has no timeline or calendar: you pick three tasks for the day and run a start and pause timer on each one. It suits you if a short list works better than a schedule."),
    ],
    "sources": src("us"),
}

PAGES = [EN]
