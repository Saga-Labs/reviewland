"""Best voice journal apps for iPhone. EN. Voice to Text Keyboard & Notes (Saga Ltd.) is one entry among seven,
placed by place_ours(); it has no ratings yet.

Search term: "voice journal" (App Store search hints, US, 26 Dec 2026).
Checked 2026-12-26 (UTC): iTunes lookup (US) for the seven apps (name, seller, price, rating, version, date,
minimum iOS and description). What each app does comes only from each listing's own text.
"""

DAY = "2026-12-26"


def src(cc="us"):
    return [
        ("Untold - Voice Journal (App Store)", f"https://apps.apple.com/{cc}/app/id6451427834"),
        ("pillowtalk - voice reflection (App Store)", f"https://apps.apple.com/{cc}/app/id6484401671"),
        ("Journal by Apple (App Store)", f"https://apps.apple.com/{cc}/app/id6447391597"),
        ("Day One: Daily Journal & Diary (App Store)", f"https://apps.apple.com/{cc}/app/id1044867788"),
        ("Glimpse - Voice Journal (App Store)", f"https://apps.apple.com/{cc}/app/id6744384970"),
        ("Yap - Voice Journal & Diary (App Store)", f"https://apps.apple.com/{cc}/app/id6789624503"),
        ("Voice to Text Keyboard & Notes (App Store)", f"https://apps.apple.com/{cc}/app/id6834709098"),
    ]


EN = {
    "group": "voice-journal", "lang": "en", "store": "us", "cover": None,
    "path": "best-voice-journal-apps-iphone/",
    "ct": "rl-voice-journal",
    "category": "Productivity",
    "published": DAY, "updated": DAY, "checked": DAY,
    "title": "Best Voice Journal Apps for iPhone (2026)",
    "h1": "Best voice journal apps for iPhone (2026)",
    "description": "Seven iPhone apps for journaling by voice: what each listing says about speaking entries, transcription, privacy, AI, price and ratings. Checked on the App Store on 26 December 2026.",
    "llms": "Compares seven iPhone voice journal apps (Untold, pillowtalk, Apple Journal, Day One, Glimpse, Yap and Voice to Text Keyboard & Notes) by what each listing says about speaking entries, transcription, privacy, AI features, rating and version. Checked on the US App Store on 26 December 2026.",
    "answer": [
        "Untold (4.9, about 2,300 ratings) and pillowtalk (4.9, about 360 ratings) are the best-rated apps built around speaking your journal on iPhone, and both add AI replies or insights. Apple's own Journal (4.8, about 357,200 ratings) is the most-rated and says you can record your voice into an entry and have it transcribed automatically.",
        "If you want your voice journal written locally with no AI layer, Voice to Text Keyboard & Notes lists a Journal you start on Apple Watch that your iPhone transcribes on the device. Every figure below is from each app's own US App Store listing on 26 December 2026.",
    ],
    "columns": ["App", "What the voice journal looks like", "Price (US)", "Rating (US)", "Best for"],
    "table_note": "Price and rating are from the US App Store as of Dec 26, 2026. \"Free\" means free to download; plan prices are shown only where the listing text states them, and none of these seven listings do. What each app offers comes from each app's own description. Ratings are rounded to one decimal.",
    "apps": [
        {
            "name": "Untold - Voice Journal", "id": 6451427834, "anchor": "untold",
            "developer": "Thoughts ACC, Inc.",
            "row": ["Speech-to-text journaling with AI follow-up questions and encrypted entries", "Free; plan prices not in the listing", "4.9 (2,337 ratings)", "Talking your entries with AI prompts"],
            "best_for": "talking through your day and getting follow-up questions back.",
            "facts": [
                "The listing says you can log entries like you would talk to a friend, with speech-to-text AI so you journal as fast as you think.",
                "It lists prompts with follow-up questions based on your entries, and a feed of short stories and personality breakdowns written about you.",
                "It says everything you share is fully encrypted.",
                "Version 1.3.67 (21 Dec 2026), iOS 16.0 or later.",
            ],
            "limits": "it is built around AI-written content about you, and the listing does not state plan prices or say where transcription happens.",
        },
        {
            "name": "pillowtalk - voice reflection", "id": 6484401671, "anchor": "pillowtalk",
            "developer": "Pillowtalk Labs Inc",
            "row": ["Talk or type entries, transcribed in 99+ languages, with AI insights and dream analysis", "Free; plan prices not in the listing", "4.9 (358 ratings)", "Venting and dream journals"],
            "best_for": "talking out stress or dreams and getting AI feedback.",
            "facts": [
                "The listing says you can talk or type private journal entries, with transcripts in 99+ languages.",
                "It lists AI feedback on your entries, dream analysis, guided journal prompts and weekly streaks.",
                "It also lists tools to wind down before sleep, including mindfulness and CBT-based techniques.",
                "Version 1.0.33 (22 Jan 2026), iOS 16.0 or later.",
            ],
            "limits": "its last update is from January 2026, and the AI feedback is the focus rather than a plain transcript.",
        },
        {
            "name": "Journal", "id": 6447391597, "anchor": "apple-journal",
            "developer": "Apple Inc.",
            "row": ["Entries with photos, places and a voice recording that is transcribed automatically", "Free", "4.8 (357,219 ratings)", "A free journal with iCloud sync"],
            "best_for": "a free journal from Apple with prompts, streaks and iCloud sync.",
            "facts": [
                "The listing says you can record your voice directly into your journal and have it transcribed automatically.",
                "It lists journaling suggestions made with on-device intelligence, a calendar, streaks and insights, and a Home Screen or Lock Screen widget.",
                "It says you can lock the journal with your device passcode, Touch ID or Face ID, and sync between iPhone, iPad and Mac with iCloud.",
                "Version 1.12 (19 Oct 2026), iOS 17.2 or later.",
            ],
            "limits": "speaking is one way to add to an entry rather than the whole design, and certain features are only in select languages and regions.",
        },
        {
            "name": "Day One: Daily Journal & Diary", "id": 1044867788, "anchor": "day-one",
            "developer": "Bloom Built Inc",
            "row": ["Unlimited entries with photo, video, audio or drawing, plus prompts and streaks", "Free; Silver or Gold subscription for some features", "4.8 (119,467 ratings)", "A long-running journal with end-to-end encryption"],
            "best_for": "a full journal with end-to-end encryption on iPhone, Apple Watch, iPad and Mac.",
            "facts": [
                "The listing says unlimited journal entries are free, and you can add a photo, video, audio or drawing to an entry.",
                "It lists separate journals, prompts and templates, reminders and streaks, and On This Day.",
                "It says unlimited media, syncing across devices and reflective summaries need a Day One Silver or Gold subscription.",
                "Version 2026.26 (22 Dec 2026), iOS 18.0 or later.",
            ],
            "limits": "the listing mentions adding audio but does not describe turning speech into text, and syncing needs a paid plan.",
        },
        {
            "name": "Glimpse - Voice Journal", "id": 6744384970, "anchor": "glimpse",
            "developer": "Get a Glimpse, LLC",
            "row": ["Spoken entries transcribed into journal text, with AI summaries and a chat with your journal", "Free; plan prices not in the listing", "4.8 (382 ratings)", "AI summaries of what you said"],
            "best_for": "speaking entries and reviewing them through AI summaries.",
            "facts": [
                "The listing says you speak your thoughts and they become transcribed journal entries, with no typing needed.",
                "It lists AI insights, daily, weekly and monthly summaries, a chat about your entries and journaling prompts.",
                "It says entries can be protected with a password or biometrics and have an encrypted cloud backup.",
                "Version 1.4.6 (14 Dec 2026), iOS 17.5 or later.",
            ],
            "limits": "entries are backed up in the cloud and analysed by AI, and the listing does not state plan prices.",
        },
        {
            "name": "Yap - Voice Journal & Diary", "id": 6789624503, "anchor": "yap",
            "developer": "Martin Dimitrov",
            "row": ["Hold a button and talk; the day is sorted into mood, habits, to-dos and a daily note", "Free; plan prices not in the listing", "5.0 (3 ratings)", "Talking about your day with no account"],
            "best_for": "a hold-to-talk journal with no account that sorts what you say.",
            "facts": [
                "The listing says you hold the button, talk about your day and let go, and it is written down and sorted for you.",
                "It lists a daily note, people, mood, habits, to-dos with notifications, and widgets.",
                "It says everything is local on your device, with no account and no ads.",
                "Version 1.4.2 (15 Nov 2026), iOS 16.4 or later.",
            ],
            "limits": "only 3 ratings, so treat the score as early, and the listing does not state plan prices.",
        },
        {
            "name": "Voice to Text Keyboard & Notes", "id": 6834709098, "anchor": "voice-to-text", "ours": True,
            "developer": "Saga Ltd.",
            "row": ["A Journal you start on Apple Watch; the iPhone writes it in a searchable Journal tab, day by day", "Free; dictation on iPhone needs Pro (monthly or annual)", "No ratings yet", "A local voice journal inside a dictation keyboard"],
            "best_for": "a voice journal that is transcribed on your devices, inside a dictation keyboard.",
            "facts": [
                "The listing says you start the Journal on your Apple Watch and it records until you tap Stop, then your iPhone writes what was said in the Journal tab, day by day, and you can search it.",
                "It says audio and text stay on your devices, and that the iPhone transcribes on the device, also without internet after a one-time download of the speech model.",
                "It is mainly a keyboard: you tap Speak and your words appear in the app you type in. It also lists a Mac shortcut and more than 25 languages.",
                "Dictation on iPhone requires Pro; the annual plan has a 3-day trial for eligible users, and the monthly plan starts immediately. Version 1.0.5 (16 Dec 2026), iOS 17.0 or later.",
            ],
            "limits": "it is new and has no ratings yet, it has no AI summaries or prompts in the listing, and the listing does not say whether the Watch Journal needs Pro.",
        },
    ],
    "who": [
        "<strong>You want AI follow-up questions after you talk:</strong> Untold.",
        "<strong>You want to vent or log dreams with AI feedback:</strong> pillowtalk.",
        "<strong>You want a free journal from Apple with iCloud sync:</strong> Journal.",
        "<strong>You want end-to-end encryption and a long-running journal:</strong> Day One.",
        "<strong>You want AI summaries of what you said:</strong> Glimpse.",
        "<strong>You want hold-to-talk with no account and local storage:</strong> Yap.",
        "<strong>You want a Watch journal transcribed on your devices, in a dictation keyboard:</strong> Voice to Text Keyboard & Notes.",
    ],
    "cases": [
        "Talking through the day on a walk or commute (Untold, Glimpse, Yap).",
        "Keeping the audio and text on your own devices (Yap, Voice to Text Keyboard & Notes).",
        "Starting an entry from your wrist (Voice to Text Keyboard & Notes, Day One lists an Apple Watch app).",
        "Getting AI feedback or summaries on what you said (Untold, pillowtalk, Glimpse).",
    ],
    "method": [
        "On 26 December 2026 we searched the US App Store for the phrase the App Store suggests for \"voice journal\", kept apps whose own description says you can speak journal entries or record your voice into a journal, and looked up seven with Apple's lookup data (name, seller, price, rating, version, date, minimum iOS and description).",
        "We did not install or test the apps. What each one does is what its listing says. Apps are ordered by rating, highest first, and by number of ratings when the rounded rating is the same; apps with fewer than 10 ratings and apps with none go last.",
        "Prices are only what a listing's text states. Content and availability change by country and can change after the checked date.",
    ],
    "faq": [
        ("What is the best voice journal app for iPhone?",
         "It depends on what you want back. Untold has the most ratings among the apps built around speaking, about 2,300 at 4.9, and adds AI follow-up questions. Apple's Journal is free and says you can record your voice and have it transcribed automatically. Voice to Text Keyboard & Notes has no ratings yet but lists a Watch Journal transcribed on your iPhone."),
        ("Can I keep a voice journal without sending my voice to the cloud?",
         "Some listings say so. Yap says everything is local on your device with no account. Voice to Text Keyboard & Notes says the iPhone transcribes on the device and audio and text stay on your devices. Glimpse lists an encrypted cloud backup, and the other listings do not say where transcription happens."),
        ("Can I start a voice journal entry from my Apple Watch?",
         "Voice to Text Keyboard & Notes lists a Journal you start on the Watch that your iPhone transcribes. Day One lists an Apple Watch app, but its listing does not describe voice transcription."),
        ("Does Apple's Journal app support voice?",
         "Its listing says you can record your voice directly into your journal and have it transcribed automatically, or record your surroundings for context. Certain features are only available in select languages and regions."),
        ("Are voice journal apps free?",
         "All seven are free to download. Only Day One's listing names paid tiers (Silver or Gold), and none states a plan price, so check the payment sheet in each app. Voice to Text Keyboard & Notes says dictation on iPhone requires Pro."),
    ],
    "sources": src("us"),
}

PAGES = [EN]
