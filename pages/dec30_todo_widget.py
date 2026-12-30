"""Best to-do list widget apps for iPhone. EN. 3 Tasks a Day: To Do List (Saga Ltd.) is the last entry:
the list is ordered by number of ratings and it has only 10.

Search term: "to do list widget" (App Store search hints, US, 30 Dec 2026: "to do list widget free",
"to do list widget", "daily to do list widget"). Apps taken from the US App Store search results for the same term.
Checked 2026-12-30: iTunes lookup/search (US) for the six apps (name, seller, price, rating, version, date,
minimum iOS and description). What each app does comes only from each listing's own text.
"""

DAY = "2026-12-30"


def src(cc="us"):
    return [
        ("To Do List MinimaList & Widget (App Store)", f"https://apps.apple.com/{cc}/app/id993066159"),
        ("Do! - Simple To Do List (App Store)", f"https://apps.apple.com/{cc}/app/id421819675"),
        ("To Do List Widget, TAPUNIVERSE (App Store)", f"https://apps.apple.com/{cc}/app/id1532165568"),
        ("Smart Tasks: Weekly To Do List (App Store)", f"https://apps.apple.com/{cc}/app/id1498145730"),
        ("To Do List Widget - Simple (App Store)", f"https://apps.apple.com/{cc}/app/id1585508533"),
        ("3 Tasks a Day: To Do List (App Store)", f"https://apps.apple.com/{cc}/app/id1553693943"),
    ]


EN = {
    "group": "todo-widget", "lang": "en", "store": "us", "cover": None,
    "path": "best-to-do-list-widget-apps-iphone/",
    "ct": "rl-todo-widget",
    "category": "Productivity",
    "published": DAY, "updated": DAY, "checked": DAY,
    "title": "Best To-Do List Widget Apps for iPhone (2026)",
    "h1": "Best to-do list widget apps for iPhone (2026)",
    "description": "Six iPhone to-do list apps compared by what their widget does: Home Screen and Lock Screen widgets, ticking tasks off from the widget, themes, Apple Watch and price. Checked on the App Store on 30 December 2026.",
    "llms": "Compares six iPhone to-do list widget apps (MinimaList, Do!, To Do List Widget by TAPUNIVERSE, Smart Tasks, To Do List Widget - Simple and 3 Tasks a Day) by what each listing says its widget does (Home Screen and Lock Screen, checking off tasks, themes, Apple Watch), price, rating and version. Checked on the US App Store on 30 December 2026.",
    "answer": [
        "To Do List MinimaList & Widget is the most-rated to-do app with a widget for iPhone, with about 50,300 ratings at 4.8, and its listing says it has Home Screen and Lock Screen widgets and a Today Widget where you create and complete tasks. Do! lists widgets where you check off finished tasks without opening the app, and To Do List Widget - Simple lists interactive, Lock Screen, StandBy and Control Center widgets.",
        "If you want a widget that shows only three tasks, 3 Tasks a Day lists a Home Screen widget with your three tasks. Every figure below is from each app's own US App Store listing on 30 December 2026.",
    ],
    "columns": ["App", "What the widget does (per listing)", "Price (US)", "Rating (US)", "Best for"],
    "table_note": "Price and rating are from the US App Store as of Dec 30, 2026. \"$0 to download\" means the app costs nothing to install; paid plans are described only as far as each listing's text states them. What each widget does comes from each app's own description, and we did not test the apps. Ratings are rounded to one decimal.",
    "apps": [
        {
            "name": "To Do List MinimaList & Widget", "id": 993066159, "anchor": "minimalist",
            "developer": "Inner Grow Limited",
            "row": ["Home Screen and Lock Screen widgets, plus a Today Widget to create and complete tasks", "$0 to download; plan prices not in the listing", "4.8 (50,311 ratings)", "Widgets that also add and finish tasks"],
            "best_for": "a full to-do list whose widgets can add and complete tasks.",
            "facts": [
                "The listing calls it a to-do list, reminder, checklist, schedule planner and task manager for iPhone, iPad and Mac.",
                "It lists Home Screen and Lock Screen widgets and a Today Widget where you can create and complete tasks.",
                "It also lists repeated time-based and location-based reminders, sub-tasks, a focus timer (Pomodoro, count down and count up), shared lists, themes, Siri, Face ID or Touch ID, and iCloud sync across iPhone, iPad and Mac.",
                "Version 2.27.11 (15 Dec 2026), iOS 15.0 or later.",
            ],
            "limits": "it packs many features beyond the widget, and the listing does not state plan prices.",
        },
        {
            "name": "Do! - Simple To Do List", "id": 421819675, "anchor": "do",
            "developer": "SIMPLERION Co., Ltd",
            "row": ["Home screen widgets where you check off finished tasks without opening the app", "$0 to download; includes ads, an in-app purchase removes them", "4.7 (26,210 ratings)", "Ticking tasks off from the Home Screen"],
            "best_for": "checking tasks off straight from the Home Screen.",
            "facts": [
                "The listing says home screen widgets keep your to-dos close and let you check off finished tasks right there, with no need to open the app.",
                "You add a task and double-tap when it is done. It lists themes and fonts, groups for work, study and shopping, multi-color marks, pinned tasks, repeating tasks (daily to yearly) and reminders.",
                "It lists a passcode or Face ID lock, sync across devices with an account, and backups through Dropbox or email.",
                "It says the app includes ads and that an in-app purchase removes them. Version 7.11.6 (22 Dec 2026), iOS 17.0 or later, rated 12+.",
            ],
            "limits": "the app includes ads until you remove them with an in-app purchase, and it is rated 12+.",
        },
        {
            "name": "To Do List Widget", "id": 1532165568, "anchor": "tapuniverse",
            "developer": "TAPUNIVERSE LLC",
            "row": ["Unlimited lists on the Home Screen that you open and edit directly, in your choice of size, colors and layouts", "$0 to download; a subscription unlocks all features, price not in the listing", "4.7 (13,977 ratings)", "A widget-first list you style yourself"],
            "best_for": "putting a styled list on the Home Screen and editing it there.",
            "facts": [
                "The listing says you create a list in the app, add a widget in your preferred size and long press to configure it.",
                "It lists unlimited to-do lists, adding and editing lists directly from the Home Screen, color and font-size changes, 3 color styles and 2 layouts.",
                "It says a subscription (To Do List+) unlocks all features and unlimited notes, and that it renews automatically unless cancelled 24 hours before the period ends. The price is not in the listing.",
                "Version 3.1.14 (15 Dec 2026), iOS 17.0 or later.",
            ],
            "limits": "the listing is short on features beyond the widget, and the subscription price is not stated.",
        },
        {
            "name": "Smart Tasks: Weekly To Do List", "id": 1498145730, "anchor": "smart-tasks",
            "developer": "Francesco Prospato",
            "row": ["Widgets listed among the Apple-specific features, next to a weekly task view", "$0 to download; Premium is a subscription, price not in the listing", "4.7 (4,558 ratings)", "A week laid out at a glance"],
            "best_for": "seeing the whole week as a list with widgets alongside.",
            "facts": [
                "The listing says you see your whole week in a minimalistic, interactive design, with drag and drop to add, reorder, delete and import tasks.",
                "Under Apple-specific features it lists widgets, Siri, dark mode, Control Center and Action Button controls, Apple Calendar events, Apple Reminders import and App Shortcuts. It gives no detail on what the widget shows.",
                "It says Premium adds iCloud sync, reminders in tasks, routines, notes in tasks and week layout, as a subscription.",
                "Version 3.8.2 (24 Dec 2026), iOS 17.0 or later.",
            ],
            "limits": "the listing does not say what the widget shows, and sync and reminders sit in Premium.",
        },
        {
            "name": "To Do List Widget - Simple", "id": 1585508533, "anchor": "widget-simple",
            "developer": "Amit Verma",
            "row": ["Interactive, transparent, Lock Screen, StandBy and Control Center widgets, plus Live Activity", "$0 to download; $19.99 a year, per the listing", "4.5 (1,543 ratings)", "The widest range of widget types"],
            "best_for": "the most widget types, including Lock Screen, StandBy and Control Center.",
            "facts": [
                "The listing calls it an interactive widget for unlimited to-do lists on the Home Screen and Apple Watch, with themes, layouts and fonts.",
                "It lists Lock Screen widgets, Dynamic Island and Live Activity with interactive options, a transparent interactive widget, a Control Center widget, StandBy widgets and app icons, and all widget sizes.",
                "It lists a color picker, gradient backgrounds, your own photos, light and dark modes, iCloud sync and an Apple Watch app where you tap an item to check it off. It says no ads.",
                "It lists an auto-renewing subscription at $19.99 a year for US customers. Version 2.84 (14 Dec 2026), iOS 15.6 or later.",
            ],
            "limits": "it has the lowest rating among the larger apps here (4.5), and the listing states a $19.99 yearly subscription.",
        },
        {
            "name": "3 Tasks a Day: To Do List", "id": 1553693943, "anchor": "3-tasks", "ours": True,
            "developer": "Saga Ltd.",
            "row": ["A Home Screen widget with your three tasks of the day", "$0 to download; Pro is a one-time purchase with no subscription", "5.0 (10 ratings)", "A widget that shows only three tasks"],
            "best_for": "a widget that shows just the three things that matter today.",
            "facts": [
                "The listing says each day you write down three tasks and do them one at a time, with a Pomodoro-style start/pause timer on each.",
                "It lists a Home Screen widget with your three tasks, Repeat Daily, dark mode and no ads or account.",
                "It says the three tasks, the timer, the widget and dark mode stay free. Pro is a one-time purchase with no subscription: history, streaks, CSV export and four extra color themes.",
                "Version 1.4.6 (5 Nov 2026), iOS 18.0 or later.",
            ],
            "limits": "it has only 10 ratings, a limit of three tasks a day, and no reminders or calendar.",
        },
    ],
    "who": [
        "<strong>You want widgets that add and finish tasks:</strong> MinimaList.",
        "<strong>You want to tick tasks off from the Home Screen:</strong> Do!.",
        "<strong>You want a styled list on the Home Screen:</strong> To Do List Widget (TAPUNIVERSE).",
        "<strong>You want your week as a list:</strong> Smart Tasks.",
        "<strong>You want Lock Screen, StandBy and Control Center widgets:</strong> To Do List Widget - Simple.",
        "<strong>You want only three tasks on the Home Screen:</strong> 3 Tasks a Day.",
    ],
    "cases": [
        "Ticking tasks off without opening the app (Do!, MinimaList, To Do List Widget - Simple).",
        "Seeing tasks on the Lock Screen (MinimaList, To Do List Widget - Simple).",
        "Styling the list with colors, fonts and layouts (To Do List Widget, To Do List Widget - Simple, MinimaList).",
        "Keeping the list on your wrist (To Do List Widget - Simple, which lists an Apple Watch app).",
        "Keeping the list short (3 Tasks a Day).",
    ],
    "method": [
        "On 30 December 2026 we searched the US App Store for \"to do list widget\", a phrase the App Store suggests, kept apps whose own listing describes a to-do list with a widget and a large enough number of ratings, and read six with Apple's lookup data (name, seller, price, rating, version, date, minimum iOS and description).",
        "We did not install or test the apps. What each widget does is what its listing says. Apps are ordered by number of ratings, highest first.",
        "Prices are only what a listing's text states. Content and availability change by country and can change after the checked date.",
    ],
    "faq": [
        ("What is the best to-do list widget app for iPhone?",
         "It depends on what you want the widget to do. MinimaList has the most ratings, about 50,300 at 4.8, and lists Home Screen and Lock Screen widgets plus a Today Widget to create and complete tasks. Do! (4.7, about 26,200 ratings) lists checking off tasks from the Home Screen, and To Do List Widget (4.7, about 14,000) lists an editable Home Screen list."),
        ("Can I check off tasks from the widget?",
         "Two listings say so: Do! says you can check off finished tasks from its home screen widgets without opening the app, and MinimaList says its Today Widget lets you create and complete tasks. To Do List Widget - Simple calls its widget interactive and lists an Apple Watch app where you tap an item to check it off."),
        ("Which to-do list apps have a Lock Screen widget?",
         "MinimaList lists Lock Screen widgets, and To Do List Widget - Simple lists Lock Screen widgets with Dynamic Island, Live Activity, StandBy and a Control Center widget. The other listings here do not mention the Lock Screen."),
        ("Is there a to-do list widget without a subscription?",
         "3 Tasks a Day lists a one-time Pro purchase with no subscription and says its three tasks, timer and widget stay free. To Do List Widget (TAPUNIVERSE), Smart Tasks and To Do List Widget - Simple list subscriptions, and Do! lists ads removed by an in-app purchase."),
        ("Do to-do list widget apps cost money?",
         "All six cost $0 to download. Only To Do List Widget - Simple states a price in its listing ($19.99 a year), so check the payment sheet in each app."),
    ],
    "sources": src("us"),
}

PAGES = [EN]
