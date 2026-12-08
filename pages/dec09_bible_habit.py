"""Best apps to build a daily Bible reading habit on iPhone. EN. Bible Videos (ours, on sale since 24 Nov 2026) is the
last entry: the list is ordered by rating and it has none yet.

Checked 2026-12-09 (UTC): iTunes lookup (US) for the six apps (name, seller, price, rating, version, date, minimum iOS,
in-app purchases and description). What each app does comes only from each listing's own text.
"""

DAY = "2026-12-09"
AS_OF = "Dec 9, 2026"


def src(cc="us"):
    return [
        ("Bible, by Life.Church (App Store)", f"https://apps.apple.com/{cc}/app/id282935706"),
        ("Glorify: Devotional & Prayer (App Store)", f"https://apps.apple.com/{cc}/app/id1490587079"),
        ("Bible Chat: Daily Devotional (App Store)", f"https://apps.apple.com/{cc}/app/id6448849666"),
        ("Dwell: Audio Bible (App Store)", f"https://apps.apple.com/{cc}/app/id1343917374"),
        ("Bible Loop (App Store)", f"https://apps.apple.com/{cc}/app/id6502916028"),
        ("Bible Videos: Audio & Prayer (App Store)", f"https://apps.apple.com/{cc}/app/id6833978906"),
    ]


EN = {
    "group": "bible-habit", "lang": "en", "store": "us", "cover": None,
    "path": "best-daily-bible-reading-habit-apps-iphone/",
    "ct": "rl-bible-habit",
    "category": "Reference",
    "published": DAY, "updated": DAY, "checked": DAY,
    "title": "Best Apps to Build a Daily Bible Reading Habit on iPhone (2026)",
    "h1": "Best apps to build a daily Bible reading habit on iPhone (2026)",
    "description": "Six iPhone apps that help you read the Bible every day, compared: reading plans, reminders, streaks, audio and prayer, what the subscription is for and the rating. Checked on the App Store on 9 December 2026.",
    "llms": "Compares six iPhone apps for a daily Bible reading habit (Bible by Life.Church, Glorify, Bible Chat, Dwell, Bible Loop and Bible Videos: Audio & Prayer) by reading plans, reminders, streaks, audio, subscription, rating and version. Checked on the App Store on Dec 9, 2026.",
    "answer": [
        "For a daily Bible reading habit, the Bible app by Life.Church (4.9) has the most reading plans: its listing says thousands, in 100+ languages, and it is free with no in-app purchases listed. Dwell (4.9) is for listening, with 75+ listening plans and daily reminders. Glorify (4.9) builds a daily quiet time of a quote, a passage and a devotional, Bible Chat (4.9) adds study plans and a prayer routine, and Bible Loop has streaks and a verse memory game. We checked six apps on Dec 9, 2026.",
        "All six are free to download. Glorify, Bible Chat and Dwell sell subscriptions. In Bible Videos: Audio & Prayer, which is new and has no ratings yet, the daily prayer and the whole Bible are free and the subscription is for videos and audio.",
    ],
    "columns": ["App", "How it builds the habit", "Price (US)", "Rating (US)", "Best for"],
    "table_note": "Price and rating are from the US App Store as of Dec 9, 2026. \"Free\" means free to download. How each app builds a habit and what the subscription unlocks come from each app's own description. Ratings are rounded to one decimal.",
    "apps": [
        {
            "name": "Bible", "id": 282935706, "anchor": "bible-life-church",
            "developer": "Life.Church",
            "row": ["Thousands of reading plans; prayer lists; friends", "Free; no in-app purchases listed", "4.9", "The widest choice of plans, free"],
            "best_for": "picking a reading plan in your own language and translation without paying.",
            "facts": [
                "The listing says there are thousands of reading plans in 100+ languages and 3,500+ Bible versions.",
                "It has prayer cards and prayer lists, and you can study with friends, per the listing.",
                "You can add your own highlights, bookmarks, notes and verse images, and download versions for offline use (select versions).",
                "Version 11.37.1 (7 Dec 2026), iOS 18.0 or later.",
            ],
            "limits": "the choice is large, so you have to pick a plan yourself, and audio Bibles are not downloadable, per the listing.",
        },
        {
            "name": "Glorify: Devotional & Prayer", "id": 1490587079, "anchor": "glorify",
            "developer": "TUPOE LTD",
            "row": ["A daily quiet time: quote, passage, devotional, prayer", "Free; Plus from $4.99 to $69.99", "4.9", "A set daily routine"],
            "best_for": "a fixed daily routine so you do not have to decide what to read.",
            "facts": [
                "The listing describes a quiet time that starts with a quote, then a Bible passage and a devotional.",
                "It ends with a Daily Walk with God, a virtual walk meditating on the Word, per the listing.",
                "It lists guided Christian meditation, courses, several Bible translations including the KJV, and a place to share prayer requests.",
                "Version 2.190.1 (7 Dec 2026), iOS 17.0 or later.",
            ],
            "limits": "it is a subscription app with many plan prices in the purchase list, so check the payment sheet before you subscribe.",
        },
        {
            "name": "Bible Chat: Daily Devotional", "id": 6448849666, "anchor": "bible-chat",
            "developer": "Book Vitals Inc.",
            "row": ["Bible study plans; prayer routine; Christian calendar reminders", "Free; purchases from $2.99 to $59.99", "4.9", "Study plans with a prayer routine"],
            "best_for": "structured study plans together with prayer and calendar reminders.",
            "facts": [
                "The listing says it has structured Bible study plans made for real life and spiritual prompts with Christian calendar reminders.",
                "It lists a Holy Calendar with important Christian days in a monthly view and a Bible verse widget for the Lock Screen or Home Screen.",
                "It describes a prayer habit supported by daily inspiration, and several Bible versions.",
                "Version 6.0.0 (1 Dec 2026), iOS 17.0 or later.",
            ],
            "limits": "the purchase list has weekly, monthly and yearly plans from $2.99 to $59.99 under several tier names, and the listing is broad rather than focused on reading.",
        },
        {
            "name": "Dwell: Audio Bible", "id": 1343917374, "anchor": "dwell",
            "developer": "Dwell App, LLC",
            "row": ["75+ listening plans, daily reminders, sleep mode", "Free; Dwell plans from $9.99 to $69.99", "4.9", "Hearing the Bible each day"],
            "best_for": "building the habit by listening, with a choice of narrators and translations.",
            "facts": [
                "The listing says there are 20+ voice recordings and 14 translations, including ESV, NIV, NLT, KJV, CSB, NKJV and NASB.",
                "Read Along scrolls the text in sync with the narrator, per the listing.",
                "It lists 75+ listening plans, daily reminders and sleep mode, and downloads for offline listening.",
                "Version 2026.11.2 (19 Nov 2026), iOS 17.0 or later.",
            ],
            "limits": "the purchase list shows plans from $9.99 a month to $69.99 a year, and it is built for listening more than for reading.",
        },
        {
            "name": "Bible Loop", "id": 6502916028, "anchor": "bible-loop",
            "developer": "Life.Church",
            "row": ["Streaks, verse of the day with a prayer, a memory game", "Free; no in-app purchases listed", "Few ratings", "Streaks and games"],
            "best_for": "a game-like habit: streaks, a daily devotional and verse memorizing.",
            "facts": [
                "The listing says you level up a streak by completing a Bible activity and track your progress.",
                "It offers a verse of the day with a prayer, a custom daily devotional and a memory game for verses.",
                "You can read or listen to the NIV and create verse images to share, per the listing.",
                "Version 2.24.0 (18 Nov 2026), iOS 18.0 or later.",
            ],
            "limits": "it has only about 200 ratings, so we show no rating, and the listing names one translation, the NIV.",
        },
        {
            "name": "Bible Videos: Audio & Prayer", "id": 6833978906, "anchor": "bible-videos", "ours": True,
            "developer": "Saga Ltd.",
            "row": ["A daily prayer, a Daily Word notification, a prayer calendar", "Free; Premium $29.99 a year or $9.99 a week", "No ratings yet", "A short daily prayer with a calendar"],
            "best_for": "a few minutes each day: a verse, a reflection and a prayer, then a mark on your calendar.",
            "facts": [
                "Each day has a verse, a short reflection and a prayer; you hold to say Amen and the days you prayed show on your prayer calendar, per the listing.",
                "The Daily Word is a short spoken devotion every morning, and a notification lets you know when it is ready.",
                "The whole World English Bible is in the app, and the listing says the Daily Prayer and the whole Bible are free; Premium unlocks every video and audio at $29.99 a year or $9.99 a week.",
                "Version 1.0 (24 Nov 2026), iOS 17.0 or later.",
            ],
            "limits": "it was released on 24 Nov 2026 and has no ratings yet; it is in English only, has one translation (the World English Bible) and its listing does not name reading plans.",
        },
    ],
    "who": [
        "<strong>You want a reading plan, free, in your language:</strong> Bible, by Life.Church.",
        "<strong>You want a fixed daily routine:</strong> Glorify.",
        "<strong>You want study plans and prayer together:</strong> Bible Chat.",
        "<strong>You learn by listening:</strong> Dwell: Audio Bible.",
        "<strong>You like streaks and games:</strong> Bible Loop.",
        "<strong>You want a short prayer and a calendar of the days you prayed:</strong> Bible Videos: Audio &amp; Prayer.",
    ],
    "cases": [
        "Reading the Bible in a year with a plan that sends you back each day (Bible, by Life.Church).",
        "Ten minutes every morning with a set routine (Glorify).",
        "Listening on the commute and at bedtime (Dwell).",
        "A daily verse and prayer, with the days you prayed on a calendar (Bible Videos: Audio &amp; Prayer).",
    ],
    "method": [
        "On 9 December 2026 we searched the US App Store for Bible reading and devotional apps, kept apps whose own description mentions plans, reminders, streaks or a daily routine and that were updated in 2026, and looked up six with Apple's lookup data for name, seller, price, in-app purchases, rating, version, date and description.",
        "We did not install or test the apps, and we cannot tell you which one keeps you reading: how each helps with a habit is what its listing says. Apps are ordered by rating, highest first, and by number of ratings when the rounded rating is the same; apps with no rating shown go last. We left out Abide to keep the list to six.",
        "Prices are the in-app purchase range in each listing on that date. We do not compare features that a listing does not state.",
    ],
    "faq": [
        ("What is the best app to build a daily Bible reading habit?",
         "The Bible app by Life.Church (4.9) has thousands of reading plans and no in-app purchases listed. Dwell (4.9) offers 75+ listening plans and daily reminders. Glorify (4.9) gives a set daily quiet time, Bible Chat (4.9) has study plans and a prayer routine, and Bible Loop has streaks and a verse memory game."),
        ("Which Bible app has reading plans?",
         "The Bible app by Life.Church lists thousands of reading plans in 100+ languages. Bible Chat lists structured Bible study plans and Dwell lists 75+ listening plans. Bible Videos: Audio & Prayer does not name reading plans in its listing."),
        ("Is there a Bible app with streaks?",
         "Bible Loop says you level up a streak by completing a Bible activity. Bible Videos: Audio & Prayer shows the days you prayed on a prayer calendar instead of a streak count."),
        ("Which Bible app sends daily reminders?",
         "Dwell lists daily reminders. Bible Chat lists Christian calendar reminders. Bible Videos: Audio & Prayer sends a notification when the day's Daily Word is ready."),
        ("Can I build the habit by listening instead of reading?",
         "Yes. Dwell is an audio Bible with 20+ voices and 14 translations, and it lists downloads for offline listening. The Bible app by Life.Church has audio Bibles for select versions, which are not downloadable. Bible Videos: Audio & Prayer reads chapters aloud and plays a spoken Daily Word, both part of Premium."),
    ],
    "sources": src("us"),
}

PAGES = [EN]
