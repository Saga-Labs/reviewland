"""Best Bible scroll apps for iPhone. EN. Bible Videos: Audio & Prayer (ours, Saga Ltd.) is the last entry:
the list is ordered by rating and it has none yet.

Search term: "bible scroll" (App Store search hints, US, 14 Dec 2026).
Checked 2026-12-14 (UTC): iTunes lookup (US) for the seven apps (name, seller, price, rating, version, date,
minimum iOS and description). What each app does comes only from each listing's own text.
"""

DAY = "2026-12-14"
AS_OF = "Dec 14, 2026"


def src(cc="us"):
    return [
        ("Bible Mode: Reduce Screen Time (App Store)", f"https://apps.apple.com/{cc}/app/id6744124873"),
        ("Holy Scroll (App Store)", f"https://apps.apple.com/{cc}/app/id6743411441"),
        ("Scroll The Bible (App Store)", f"https://apps.apple.com/{cc}/app/id6756558351"),
        ("BibleScroll: Christian Focus (App Store)", f"https://apps.apple.com/{cc}/app/id6755406222"),
        ("BibleSwipe: Stop Doomscrolling (App Store)", f"https://apps.apple.com/{cc}/app/id6791399960"),
        ("Bible Shorts: Watch Videos (App Store)", f"https://apps.apple.com/{cc}/app/id6502339552"),
        ("Bible Videos: Audio & Prayer (App Store)", f"https://apps.apple.com/{cc}/app/id6833978906"),
    ]


EN = {
    "group": "bible-scroll", "lang": "en", "store": "us", "cover": None,
    "path": "best-bible-scroll-apps-iphone/",
    "ct": "rl-bible-scroll",
    "category": "Lifestyle",
    "published": DAY, "updated": DAY, "checked": DAY,
    "title": "Best Bible Scroll Apps for iPhone (2026)",
    "h1": "Best Bible scroll apps for iPhone (2026)",
    "description": "Seven iPhone apps for reading the Bible instead of doomscrolling: what each listing says about verse feeds, app blocking, videos, price and ratings. Checked on the App Store on 14 December 2026.",
    "llms": "Compares seven iPhone apps for replacing doomscrolling with Bible reading (Bible Mode, Holy Scroll, Scroll The Bible, BibleScroll, BibleSwipe, Bible Shorts and Bible Videos: Audio & Prayer) by what each listing says about verse feeds, app blocking, videos, cost and ratings, checked on the US App Store on 14 December 2026.",
    "answer": [
        "Scroll The Bible (4.8, about 23,700 ratings) has the most ratings and turns the Bible into a full-screen vertical verse feed, while Bible Mode (4.9, about 13,200 ratings) and BibleScroll (4.8, about 13,100 ratings) lock your distracting apps until you read or pray. Holy Scroll and BibleSwipe offer verse-by-verse scrolling with far fewer ratings (123 and 345).",
        "Bible Shorts takes a different route with short cinematic videos of Bible stories, and Bible Videos: Audio & Prayer pairs story videos with a daily prayer and audio, reading by page or scroll. Every figure below is from each app's own US App Store listing on 14 December 2026.",
    ],
    "columns": ["App", "How it replaces scrolling", "Price (US)", "Rating (US)", "Best for"],
    "table_note": "Price and rating are from the US App Store as of Dec 14, 2026. \"Free\" means free to download; the listings of these apps do not state plan prices in their text, so check each payment sheet. What each app offers comes from each app's own description. Ratings are rounded to one decimal.",
    "apps": [
        {
            "name": "Bible Mode: Reduce Screen Time", "id": 6744124873, "anchor": "bible-mode",
            "developer": "Friday Labs LLC",
            "row": ["Locks apps you choose until you scan your Bible or finish a short verse reflection", "Free; paid features, plan prices not in the listing", "4.9 (13,152 ratings)", "A 2-minute reset before social apps"],
            "best_for": "putting a short prayer or Bible moment in front of the apps that pull you away.",
            "facts": [
                "The listing says you pick the apps to lock and unlock them by scanning your open Bible or by completing a short in-app verse reflection with prayer and affirmation.",
                "It lists a Bible Chat, a Quiet Time Mode, full Bible access with KJV and ESV, and rotating Lock Screen and Home Screen widgets.",
                "It tracks streaks, time saved and monthly stats.",
                "Version 2.3.4 (6 Oct 2026), iOS 17.6 or later.",
            ],
            "limits": "it is built around locking other apps, so it is a habit tool more than a place to read long passages, and its plan prices are not in the listing.",
        },
        {
            "name": "Holy Scroll", "id": 6743411441, "anchor": "holy-scroll",
            "developer": "Discipleship Tech, Inc.",
            "row": ["Verse-by-verse infinite scroll, like a social feed, that resumes where you stopped", "Free; plan prices not in the listing", "4.9 (123 ratings)", "A quiet, distraction-free reader"],
            "best_for": "reading Scripture in a feed-style scroll with notes and no clutter.",
            "facts": [
                "The listing describes a verse-by-verse infinite scroll and a Continue button that returns you to where you stopped.",
                "It says you can double tap to like a verse and hold down to add a note.",
                "It says search, notes, translations, highlights and bookmarks stay hidden until you reach for them.",
                "Version 1.3.0 (18 Jul 2026), iOS 26.0 or later.",
            ],
            "limits": "it needs iOS 26 and has 123 ratings so far, and the listing does not give plan prices.",
        },
        {
            "name": "Scroll The Bible", "id": 6756558351, "anchor": "scroll-the-bible",
            "developer": "JCBSN LLC",
            "row": ["A full-screen vertical feed through every book and chapter, one verse at a time", "Free; plan prices not in the listing", "4.8 (23,704 ratings)", "Scrolling plus study tools on each verse"],
            "best_for": "a social-feed way to read the whole Bible with study help on every verse.",
            "facts": [
                "The listing says the main feed is a full-screen vertical scroll through every book and chapter, and you can comment on verses and share them.",
                "Tapping a verse opens study tools: Deep Study, Original Language, Explain It Easier and Related Verses.",
                "It lists a Discover page of random verses, each with historical context and cross references, and a verse search with Basic and Advanced Study.",
                "Version 1.29 (6 Dec 2026), iOS 17.0 or later.",
            ],
            "limits": "the listing does not give plan prices, so check the payment sheet in the app.",
        },
        {
            "name": "BibleScroll: Christian Focus", "id": 6755406222, "anchor": "biblescroll",
            "developer": "Screen Detox Inc",
            "row": ["Blocks your chosen apps every day until you read today's passage", "Free; paid subscription unlocks the features, price not in the listing", "4.8 (13,068 ratings)", "A daily reading that unlocks your phone"],
            "best_for": "making a daily reading the key that unlocks your social apps.",
            "facts": [
                "The listing says it blocks your most distracting apps until you finish today's passage, then they stay open for the rest of the day.",
                "It lists the BSB, WEB, KJV, ASV and WEB Catholic Edition, plus Spanish (Reina-Valera 1909, Biblia de Jerusalén) and Portuguese (Bíblia Livre).",
                "It adds daily streaks, a daily verse, a verse widget and saved verses.",
                "The listing says users with a paid subscription get these features. Version 1.1.29 (9 Dec 2026), iOS 18.0 or later.",
            ],
            "limits": "the features are listed as part of the paid subscription and it needs iOS 18.",
        },
        {
            "name": "BibleSwipe: Stop Doomscrolling", "id": 6791399960, "anchor": "bibleswipe",
            "developer": "Matty Hempstead",
            "row": ["Swipeable verse-by-verse reading with a guided chapter plan", "Free; BibleSwipe Pro subscription, price not in the listing", "4.8 (345 ratings)", "Reading plans, explanations and an AI Q&A"],
            "best_for": "swiping through a chapter plan with short explanations.",
            "facts": [
                "The listing describes swipeable, verse-by-verse reading with simple explanations and biblical context.",
                "It lists guided chapter reading plans, progress tracking, daily streaks, saved and shareable verses and a screen-time comparison.",
                "It also lists BibleSwipe AI questions and answers.",
                "A Pro subscription unlocks full access. Version 1.0.5 (13 Oct 2026), iOS 26.0 or later.",
            ],
            "limits": "it needs iOS 26, has 345 ratings, and full access is behind the Pro subscription.",
        },
        {
            "name": "Bible Shorts: Watch Videos", "id": 6502339552, "anchor": "bible-shorts",
            "developer": "Vulcan Labs Company Limited",
            "row": ["Swipe through short cinematic videos of Bible stories, plus a reader, devotionals and AI chat", "Free; plan prices not in the listing", "4.6 (61 ratings)", "Videos first, reading second"],
            "best_for": "watching a one-minute Bible story video and then reading the passage it comes from.",
            "facts": [
                "The listing says you swipe through videos of Bible stories, people and moments, and each short links to its passage.",
                "It lists a full Bible reader with highlights, bookmarks and reading plans, daily devotionals and guided prayer.",
                "It adds an AI Bible Chat, verse widgets and wallpapers, and streaks with reminders.",
                "Version 1.9 (2 Dec 2026), iOS 17.0 or later.",
            ],
            "limits": "61 ratings so far, and the listing does not state plan prices.",
        },
        {
            "name": "Bible Videos: Audio & Prayer", "id": 6833978906, "anchor": "bible-videos", "ours": True,
            "developer": "Saga Ltd.",
            "row": ["Short story videos, a daily prayer, audio and the whole Bible to turn or scroll", "Free tier; Premium unlocks every video and audio", "No ratings yet", "A daily prayer and a few story videos"],
            "best_for": "a daily verse and spoken prayer, a few short story videos and a Bible you can read offline.",
            "facts": [
                "The listing says you hold to say Amen after a daily verse, a short reflection and a prayer, and the days you prayed show on a calendar.",
                "It lists short cinematic story videos (Moses and the Red Sea, Jonah, Daniel in the lions' den, the wedding at Cana, the Nativity, David and Goliath), 8 guided Christian meditations and Bible chapters read aloud.",
                "It says the whole World English Bible is in the app with no connection needed, and you can turn the pages or scroll.",
                "It lists Home Screen and Lock Screen widgets, Siri and Shortcuts and a Control Center button. Daily Prayer, the whole Bible and the widgets are free; Premium unlocks every video and audio. Version 1.0 (24 Nov 2026), iOS 17.0 or later.",
            ],
            "limits": "it is new and has no ratings yet, it does not block other apps and it is not a verse-by-verse feed.",
        },
    ],
    "who": [
        "<strong>You want a prayer or Bible moment before social apps open:</strong> Bible Mode or BibleScroll.",
        "<strong>You want a feed that scrolls like social media:</strong> Scroll The Bible or Holy Scroll.",
        "<strong>You want swipeable reading with a chapter plan:</strong> BibleSwipe.",
        "<strong>You want short Bible story videos to swipe through:</strong> Bible Shorts.",
        "<strong>You want a daily prayer, story videos and audio:</strong> Bible Videos: Audio & Prayer.",
    ],
    "cases": [
        "Replacing a morning scroll with one passage (Scroll The Bible, Holy Scroll, BibleSwipe).",
        "Making yourself read before opening social apps (Bible Mode, BibleScroll).",
        "A one-minute Bible story video on a break (Bible Shorts, Bible Videos).",
        "Ending the day with a spoken prayer (Bible Videos, Bible Mode).",
    ],
    "method": [
        "On 14 December 2026 we searched the US App Store for the phrase the App Store suggests for \"bible\" (bible scroll), kept apps whose own description says they replace scrolling with Bible reading or short Bible videos, and looked up seven with Apple's lookup data (name, seller, price, rating, version, date, minimum iOS and description).",
        "We did not install or test the apps. What each one does is what its listing says. Apps are ordered by rating, highest first, and by number of ratings when the rounded rating is the same; the apps with no ratings yet go last.",
        "Prices are only what a listing's text states. Content and availability change by country and can change after the checked date.",
    ],
    "faq": [
        ("What is the best Bible scroll app for iPhone?",
         "It depends on how you want to replace scrolling. Scroll The Bible has the most ratings, about 23,700 at 4.8, and is a vertical verse feed with study tools. Bible Mode has 4.9 over about 13,200 ratings and locks the apps you pick until you read or reflect, and BibleScroll has 4.8 over about 13,100 ratings and keeps them locked until you finish today's passage."),
        ("Which Bible apps block social media apps until you read?",
         "Bible Mode says it locks apps you choose and unlocks them when you scan your Bible or finish a short reflection with prayer. BibleScroll says it blocks your most distracting apps until you have read today's passage. Both list these as part of their paid features, so check the payment sheet."),
        ("Is there a Bible app that scrolls verse by verse like social media?",
         "Scroll The Bible describes a full-screen vertical feed through every book and chapter, Holy Scroll describes a verse-by-verse infinite scroll, and BibleSwipe describes swipeable verse-by-verse reading. Holy Scroll and BibleSwipe need iOS 26."),
        ("Is there a Bible app with short videos to swipe through?",
         "Bible Shorts lists swipeable short videos of Bible stories, each linking to its passage. Bible Videos: Audio & Prayer lists short story videos too, with a daily prayer and audio."),
        ("Do I need a subscription?",
         "All seven are free to download. Several list paid features or a subscription, and the listings of these apps do not state plan prices, so check the payment sheet in each app before you subscribe."),
    ],
    "sources": src("us"),
}

PAGES = [EN]
