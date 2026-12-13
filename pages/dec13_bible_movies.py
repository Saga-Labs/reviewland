"""Best Bible movie apps for iPhone. EN. Bible Videos: Audio & Prayer (ours, Saga Ltd.) is the last entry:
the list is ordered by rating and it has none yet.

Search term: "bible movies" (App Store search hints, US, 13 Dec 2026).
Checked 2026-12-13 (UTC): iTunes lookup (US) for the seven apps (name, seller, price, rating, version, date,
minimum iOS and description). What each app does comes only from each listing's own text.
"""

DAY = "2026-12-13"
AS_OF = "Dec 13, 2026"


def src(cc="us"):
    return [
        ("Bible - Audio & Video Bibles (App Store)", f"https://apps.apple.com/{cc}/app/id378075859"),
        ("The Chosen (App Store)", f"https://apps.apple.com/{cc}/app/id6443956656"),
        ("BibleWatch - Watch the Bible (App Store)", f"https://apps.apple.com/{cc}/app/id6761736440"),
        ("Living Scriptures (App Store)", f"https://apps.apple.com/{cc}/app/id993778919"),
        ("Bible Shorts: Watch & Study (App Store)", f"https://apps.apple.com/{cc}/app/id6795921981"),
        ("Bible Movies: Watch the Bible (App Store)", f"https://apps.apple.com/{cc}/app/id6806951407"),
        ("Bible Videos: Audio & Prayer (App Store)", f"https://apps.apple.com/{cc}/app/id6833978906"),
    ]


EN = {
    "group": "bible-movies", "lang": "en", "store": "us", "cover": None,
    "path": "best-bible-movie-apps-iphone/",
    "ct": "rl-bible-movies",
    "category": "Lifestyle",
    "published": DAY, "updated": DAY, "checked": DAY,
    "title": "Best Bible Movie Apps for iPhone (2026)",
    "h1": "Best Bible movie apps for iPhone (2026)",
    "description": "Seven iPhone apps for watching the Bible as film: what each listing says about episodes, series, languages, price and ratings. Checked on the App Store on 13 December 2026.",
    "llms": "Compares seven iPhone apps for watching the Bible as film (Bible - Audio & Video Bibles, The Chosen, BibleWatch, Living Scriptures, Bible Shorts, Bible Movies: Watch the Bible and Bible Videos: Audio & Prayer) by what each listing says about what you watch, cost and ratings, checked on the US App Store on 13 December 2026.",
    "answer": [
        "Bible - Audio & Video Bibles (4.85, about 132,500 ratings) has by far the most ratings and lists dramatized audio plus Gospel Films and the JESUS film, while The Chosen (4.79, about 13,500 ratings) is the app for a multi-season drama about the life of Jesus, and its listing says there are no subscriptions and no paywalls. BibleWatch (4.78, about 15,400 ratings) offers cinematic short episodes of Bible stories drawn from Scripture.",
        "Smaller apps take a narrower path: Bible Movies: Watch the Bible puts chapters on film word for word, Bible Shorts adds study tools, devotionals and an AI chat, Living Scriptures is a family streaming membership, and Bible Videos: Audio & Prayer pairs short story videos with a daily prayer and audio. Every figure below is from each app's own US App Store listing on 13 December 2026.",
    ],
    "columns": ["App", "What you watch", "Price (US)", "Rating (US)", "Best for"],
    "table_note": "Price and rating are from the US App Store as of Dec 13, 2026. \"Free\" means free to download; plan prices are shown only where the listing text states them. What each app offers comes from each app's own description. Ratings are rounded to one decimal.",
    "apps": [
        {
            "name": "Bible - Audio & Video Bibles", "id": 378075859, "anchor": "bible-is",
            "developer": "Faith Comes By Hearing",
            "row": ["Dramatized audio Bibles, Gospel Films and the JESUS film", "Free", "4.9 (132,516 ratings)", "Hearing the Bible in your own language"],
            "best_for": "listening to dramatized Scripture in many languages and watching Gospel Films.",
            "facts": [
                "The listing says you can hear, watch, read and share the Bible, with dramatized Scripture to listen to at home, at work or in the car.",
                "It lists custom plans and playlists, search by language or country, and bookmarks, highlights and notes.",
                "It says you can see the ministry of Jesus in Gospel Films and the JESUS film.",
                "Version 3.14.12 (25 Aug 2026), iOS 13.4 or later.",
            ],
            "limits": "film is one part of a larger audio and reading app, so there is no series of Bible stories to binge.",
        },
        {
            "name": "The Chosen", "id": 6443956656, "anchor": "the-chosen",
            "developer": "Come and See Foundation, Inc",
            "row": ["A multi-season drama about the life of Jesus", "Free; the listing says no subscriptions and no paywalls", "4.8 (13,492 ratings)", "A full series rather than short clips"],
            "best_for": "watching a full TV drama about the life of Jesus and its bonus content.",
            "facts": [
                "The listing says all seasons are available, ad-free, to stream on iPhone and iPad or cast to a TV, with no account required.",
                "It lists the app in 197 languages with the show translated in 175, and a choice of subtitle or audio language in the player.",
                "It adds app-exclusive extras such as aftershows and Bible roundtables.",
                "Version 4.9.0 (3 Dec 2026), iOS 17.0 or later.",
            ],
            "limits": "it is one drama, not a library of Bible stories, and episodes are long compared with short clips.",
        },
        {
            "name": "BibleWatch - Watch the Bible", "id": 6761736440, "anchor": "biblewatch",
            "developer": "I.M. INFLUENCE MEDIA LTD",
            "row": ["Cinematic short episodes of Bible stories, narrated and scored", "Free; plan prices not in the listing", "4.8 (15,413 ratings)", "A few minutes a day with streaks and quests"],
            "best_for": "a daily habit of short cinematic Bible stories.",
            "facts": [
                "The listing describes cinematic short videos told faithfully from Scripture, narrated, scored and animated.",
                "It says new stories and books are added regularly and lists background listening for a walk or commute.",
                "It adds daily quests, streaks and tiered achievements.",
                "Version 1.34 (9 Dec 2026), iOS 17.0 or later.",
            ],
            "limits": "the listing does not state its plan prices, so check the payment sheet in the app.",
        },
        {
            "name": "Living Scriptures", "id": 993778919, "anchor": "living-scriptures",
            "developer": "LIVING SCRIPTURES, INC",
            "row": ["Family-friendly faith-promoting streaming for adults and children", "Membership, month to month or annual", "4.7 (10,342 ratings)", "Streaming for the whole family"],
            "best_for": "a streaming membership of faith-based shows for adults and children.",
            "facts": [
                "The listing calls it a streaming service that curates and creates family-friendly, faith-promoting entertainment for adults and children.",
                "It says an active account is required to log in and membership is month to month or annual.",
                "It notes content may vary by region.",
                "Version 3.3.0 (23 Nov 2026), iOS 17.0 or later.",
            ],
            "limits": "it needs an account and a membership, and it is a general faith streaming service rather than Bible-only.",
        },
        {
            "name": "Bible Shorts: Watch & Study", "id": 6795921981, "anchor": "bible-shorts",
            "developer": "Beijing Parabola Technology Co., Ltd.",
            "row": ["Cinematic Bible videos plus study tools, devotionals and AI Bible Chat", "Subscription: first week $0.29, then $9.99 per week (per the listing)", "4.7 (6,470 ratings)", "Videos with study and prayer in one app"],
            "best_for": "short Bible videos with reading plans, devotionals and an AI chat in the same app.",
            "facts": [
                "The listing says you can watch cinematic short videos of Bible stories, read the complete Bible and follow guided reading plans.",
                "It lists daily devotionals, guided prayer and an AI Bible Chat for questions.",
                "The listing states subscription pricing of a first week at $0.29, then $9.99 per week.",
                "Version 1.6.0 (3 Dec 2026), iOS 17.2 or later.",
            ],
            "limits": "the listed price is weekly, so check the payment sheet and what the first week includes.",
        },
        {
            "name": "Bible Movies: Watch the Bible", "id": 6806951407, "anchor": "bible-movies-app",
            "developer": "超 高",
            "row": ["Bible chapters on film, word for word, with the text timed on screen", "Free first episode of each season; Premium by yearly subscription", "5.0 (29 ratings)", "Reading and watching at the same time"],
            "best_for": "watching Genesis, Mark, Luke and Matthew's Christmas story or John with the words on screen.",
            "facts": [
                "The listing says it puts Bible stories on film chapter by chapter, word for word, with every verse spoken on screen timed to the text, and calls them cinematic videos for adults with no cartoons.",
                "It lists Genesis 1 to 11, all 16 chapters of Mark, the Christmas story from Luke and Matthew, and John 1 to 10 so far, with more in production.",
                "The first episode of each season, the Bible text and study guides are free; Premium unlocks the other episodes with a yearly subscription.",
                "Version 1.9.2 (8 Dec 2026), iOS 17.0 or later.",
            ],
            "limits": "only 29 ratings so far, so the 5.0 is an early score.",
        },
        {
            "name": "Bible Videos: Audio & Prayer", "id": 6833978906, "anchor": "bible-videos", "ours": True,
            "developer": "Saga Ltd.",
            "row": ["Short cinematic Bible story videos, daily prayer and audio", "Free tier; Premium unlocks every video and audio", "No ratings yet", "Short stories with a daily prayer and widgets"],
            "best_for": "a few short story videos next to a daily verse, spoken prayer and audio meditations.",
            "facts": [
                "The listing says you can watch Bible stories as short cinematic videos, among them Moses and the Red Sea, Jonah, Daniel in the lions' den, the wedding at Cana, the Nativity and David and Goliath, with new chapters added as they are made.",
                "It adds a daily verse with a prayer, a spoken Daily Word, 8 guided Christian meditations, Bible chapters read aloud and the World English Bible to read offline.",
                "It lists Home Screen and Lock Screen widgets, Siri and Shortcuts, and a Control Center button.",
                "Daily Prayer, the whole Bible and the widgets are free; Premium unlocks every video and every audio. Version 1.0 (24 Nov 2026), iOS 17.0 or later.",
            ],
            "limits": "it is new and has no ratings yet, and it lists six story videos, so the film library is small.",
        },
    ],
    "who": [
        "<strong>You want to hear and watch Scripture in your own language:</strong> Bible - Audio & Video Bibles.",
        "<strong>You want a full drama about the life of Jesus:</strong> The Chosen.",
        "<strong>You want a daily habit of short cinematic episodes:</strong> BibleWatch.",
        "<strong>You want a faith streaming membership for the family:</strong> Living Scriptures.",
        "<strong>You want videos plus study tools and an AI chat:</strong> Bible Shorts.",
        "<strong>You want chapters on film with the words on screen:</strong> Bible Movies: Watch the Bible.",
        "<strong>You want short story videos with a daily prayer and audio:</strong> Bible Videos: Audio & Prayer.",
    ],
    "cases": [
        "A commute or a lunch break with one short episode (BibleWatch, Bible Shorts, Bible Videos).",
        "A long evening with a series (The Chosen, Living Scriptures).",
        "Reading along while a chapter plays (Bible Movies: Watch the Bible).",
        "Listening while the screen is locked (Bible - Audio & Video Bibles, BibleWatch, Bible Videos).",
    ],
    "method": [
        "On 13 December 2026 we searched the US App Store for the phrase the App Store suggests for \"bible movie\" (bible movies), kept apps whose own description says you can watch the Bible or Bible stories as film or video, and looked up seven with Apple's lookup data (name, seller, price, rating, version, date, minimum iOS and description).",
        "We did not install or test the apps. What each one does is what its listing says. Apps are ordered by rating, highest first, and by number of ratings when the rounded rating is the same; the apps with no ratings yet go last.",
        "Prices are only what a listing's text states. Content and availability change by country and can change after the checked date.",
    ],
    "faq": [
        ("What is the best Bible movie app for iPhone?",
         "It depends on what you want to watch. Bible - Audio & Video Bibles has about 132,500 ratings at 4.9 and lists Gospel Films and the JESUS film. The Chosen has 4.8 over about 13,500 ratings and is a full drama about the life of Jesus. BibleWatch has 4.8 over about 15,400 ratings and offers short cinematic episodes of Bible stories."),
        ("Is there a Bible movie app without a subscription?",
         "The Chosen's listing says no subscriptions and no paywalls, and Bible - Audio & Video Bibles is free to download. Bible Movies: Watch the Bible and Bible Videos: Audio & Prayer have free content and a paid Premium tier, so check each payment sheet."),
        ("Can I watch the Bible word for word on film?",
         "Bible Movies: Watch the Bible says it puts chapters on film word for word, with the verses on screen timed to the text. It lists Genesis 1 to 11, the Gospel of Mark, the Christmas story and part of John so far."),
        ("Which apps have short Bible story videos?",
         "BibleWatch, Bible Shorts and Bible Videos: Audio & Prayer each list short cinematic videos of Bible stories, and BibleWatch and Bible Shorts say they add more over time."),
        ("Can I listen with the screen locked?",
         "Several listings say so: BibleWatch lists background listening, and Bible Videos: Audio & Prayer says you can keep listening with your phone locked. Check the app you pick for the details."),
    ],
    "sources": src("us"),
}

PAGES = [EN]
