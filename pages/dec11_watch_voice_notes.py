"""Best Apple Watch voice notes apps (iPhone). EN. Voice to Text Keyboard & Notes (ours, Saga Ltd.)
is the last entry: the list is ordered by rating and it has none yet.

Search term: "watch voice notes" (App Store search hints, US, 11 Dec 2026).
Checked 2026-12-11 (UTC): iTunes lookup (US) for the six apps (name, seller, price, rating, version, date,
minimum iOS and description). What each app does comes only from each listing's own text.
"""

DAY = "2026-12-11"
AS_OF = "Dec 11, 2026"


def src(cc="us"):
    return [
        ("Voice Memos (App Store)", f"https://apps.apple.com/{cc}/app/id1069512134"),
        ("Voicenotes AI Notes & Meetings (App Store)", f"https://apps.apple.com/{cc}/app/id6483293628"),
        ("Talk Memo: Watch Voice Notes (App Store)", f"https://apps.apple.com/{cc}/app/id6764329223"),
        ("Notes+: Watch & Voice Notes (App Store)", f"https://apps.apple.com/{cc}/app/id6497955555"),
        ("Voxxo: Watch Voice Notes & AI (App Store)", f"https://apps.apple.com/{cc}/app/id6755611995"),
        ("Voice to Text Keyboard & Notes (App Store)", f"https://apps.apple.com/{cc}/app/id6834709098"),
    ]


EN = {
    "group": "watch-voice-notes", "lang": "en", "store": "us", "cover": None,
    "path": "best-apple-watch-voice-notes-apps-iphone/",
    "ct": "rl-watch-voice-notes",
    "category": "Productivity",
    "published": DAY, "updated": DAY, "checked": DAY,
    "title": "Best Apple Watch Voice Notes Apps for iPhone (2026)",
    "h1": "Best Apple Watch voice notes apps for iPhone (2026)",
    "description": "Six apps that record a voice note on Apple Watch and give you the text on your iPhone: what each listing says about the Watch, transcription, price and ratings. Checked on the App Store on 11 December 2026.",
    "llms": "Compares six iPhone apps that capture voice notes from an Apple Watch (Voice Memos, Voicenotes, Talk Memo, Notes+, Voxxo and Voice to Text Keyboard & Notes) by what the listing says about the Watch, transcription, price, rating and version. Checked on the App Store on 11 December 2026.",
    "answer": [
        "Apple's own Voice Memos (4.8, over 1.1 million ratings) is the free default: its listing says it works on iPhone, iPad and Apple Watch, syncs through iCloud and can make transcripts automatically, in the languages it names. Voicenotes (4.8) adds summaries and an AI assistant, and lists watchOS among its platforms.",
        "Four newer apps are built around the wrist and have no ratings yet or very few: Talk Memo is a $3.99 one-time purchase, Notes+ is free with limits, Voxxo is free with an AI Pro plan, and Voice to Text Keyboard & Notes records up to two minutes on the Watch and writes it on your iPhone.",
    ],
    "columns": ["App", "What it does from the Watch", "Price (US)", "Rating (US)", "Best for"],
    "table_note": "Price and rating are from the US App Store as of Dec 11, 2026. \"Free\" means free to download; plan prices are shown only where the listing text states them. What each app does on the Watch comes from each app's own description. Ratings are rounded to one decimal.",
    "apps": [
        {
            "name": "Voice Memos", "id": 1069512134, "anchor": "voice-memos",
            "developer": "Apple Inc.",
            "row": ["Records on iPhone, iPad or Apple Watch; syncs with iCloud; automatic transcripts", "Free", "4.8 (1.15 million ratings)", "The free built-in default"],
            "best_for": "a free recorder that is already on your devices and syncs across them.",
            "facts": [
                "The listing says Voice Memos turns your iPhone, iPad or Apple Watch into a portable audio recorder.",
                "It says iCloud keeps recordings and edits in sync across iPhone, iPad, Apple Watch, Mac and Vision Pro.",
                "It lists automatic transcripts, available on iPhone 12 and later in the English variants it names.",
                "Version 2.11 (19 Oct 2026), iOS 10.0 or later.",
            ],
            "limits": "the transcript language list in the listing is English only, and it is a recorder, not a note organizer.",
        },
        {
            "name": "Voicenotes AI Notes & Meetings", "id": 6483293628, "anchor": "voicenotes",
            "developer": "Coping Hard Inc.",
            "row": ["Recording and transcription in 100+ languages; lists iOS, macOS and watchOS", "Free; plan prices not in the listing", "4.8 (7,376 ratings)", "Summaries and an AI assistant over your notes"],
            "best_for": "notes you want summarized and searched, across iPhone, Mac and Watch.",
            "facts": [
                "The listing says Voicenotes transcribes your speech, summarizes long recordings and lets you ask the AI to recall details, dates and decisions.",
                "It lists transcription in 100+ languages and works with Notion, Todoist, Readwise, WhatsApp via a bot and Zapier.",
                "It names iOS, macOS and watchOS as the places it works.",
                "Version 2.3.0 (10 Dec 2026), iOS 16.0 or later.",
            ],
            "limits": "the listing says nothing about what the Watch app does, so check it before counting on it.",
        },
        {
            "name": "Talk Memo: Watch Voice Notes", "id": 6764329223, "anchor": "talk-memo",
            "developer": "SungHyuk Yoon",
            "row": ["Record on the Watch; text note on the iPhone via on-device speech recognition", "$3.99, pay once", "No ratings yet", "A one-time purchase, no subscription"],
            "best_for": "people who want a single payment and notes that go to Notion or Obsidian.",
            "facts": [
                "The listing says what you record on your wrist becomes a text note on your iPhone, where on-device speech recognition turns it into text.",
                "You can start from the Action Button on Apple Watch Ultra or a watch face complication, among four ways listed.",
                "It says recording and transcription happen on the device, and memos sync through your own iCloud account.",
                "The listing says pay once, no subscriptions, no accounts. Version 1.4.2 (10 Dec 2026), iOS 17.0 or later.",
            ],
            "limits": "it has no ratings yet and costs $3.99 up front, so you pay before you can try it.",
        },
        {
            "name": "Notes+: Watch & Voice Notes", "id": 6497955555, "anchor": "notes-plus",
            "developer": "Hemal Modi",
            "row": ["Voice and typed notes on the Watch, reminders on the wrist; iPhone transcribes", "Free with limits; one-time Pro unlock (price not in the listing)", "No ratings yet", "Quick notes and reminders from the wrist"],
            "best_for": "short notes, checklists and reminders that tap your wrist.",
            "facts": [
                "The listing says you record a voice memo on the Watch and your iPhone turns it into text with Apple's speech recognition, on the iPhone where your language supports it.",
                "It also lists dictated or typed watch notes, checklists and reminders that ring on your wrist or iPhone.",
                "The free version has up to 25 notes, 3 upcoming reminders and voice notes up to 1 minute; a one-time Pro unlock removes the limits and records up to 5 minutes.",
                "No account and no ads. It needs watchOS 11 or iOS 17. Version 3.2.1 (6 Dec 2026).",
            ],
            "limits": "it has no ratings yet, and free voice notes are capped at one minute.",
        },
        {
            "name": "Voxxo: Watch Voice Notes & AI", "id": 6755611995, "anchor": "voxxo",
            "developer": "Mert Zeybek",
            "row": ["Record on the Watch, offline-capable; AI-organized note on the iPhone", "Free with 3 AI notes; weekly or monthly Pro", "No ratings yet", "Turning a note into an email, minutes or a task list"],
            "best_for": "people who want a voice note rewritten as an email, minutes or a task list.",
            "facts": [
                "The listing says recordings are saved on the watch and sync to your iPhone when it is back in range, and you can start from a complication or the Smart Stack.",
                "Transcription is free with Apple's on-device speech recognition; cloud transcription, AI processing and translation are part of Voxxo Pro.",
                "The free version has 3 AI-processed notes; Pro is a weekly or monthly subscription, with prices not in the listing text.",
                "Version 1.2.0 (7 Dec 2026), iOS 15.1 or later.",
            ],
            "limits": "it has no ratings yet, and the AI features are behind a subscription.",
        },
        {
            "name": "Voice to Text Keyboard & Notes", "id": 6834709098, "anchor": "voice-to-text", "ours": True,
            "developer": "Saga Ltd.",
            "row": ["Dictate a note of up to 2 minutes on the Watch; written on the iPhone and kept in History", "Free; dictation on iPhone needs Pro (monthly or annual)", "No ratings yet", "A dictation keyboard that also takes notes from the wrist"],
            "best_for": "one app for dictating into any text field and for short notes from the wrist.",
            "facts": [
                "The listing says you tap Speak on the Watch, dictate a note of up to 2 minutes and it appears written on your iPhone, saved in History and ready to paste, with the iPhone transcribing on the device.",
                "It adds a Journal you start on the Watch, which records until you tap Stop and shows up in a searchable Journal tab on the iPhone.",
                "It is mainly a keyboard: you tap Speak and your words appear in the app you type in. It also lists a Mac shortcut and more than 25 languages.",
                "The listing says audio and text stay on your devices. Dictation on iPhone requires Pro; the annual plan has a 3-day trial for eligible users, and the monthly plan starts immediately. Version 1.0.4 (10 Dec 2026), iOS 17.0 or later.",
            ],
            "limits": "it is new and has no ratings yet, and the listing does not say whether the Watch note needs Pro.",
        },
    ],
    "who": [
        "<strong>You want a free recorder with iCloud sync:</strong> Voice Memos.",
        "<strong>You want summaries and an AI that remembers your notes:</strong> Voicenotes.",
        "<strong>You prefer to pay once and send notes to Notion or Obsidian:</strong> Talk Memo.",
        "<strong>You want quick notes and reminders on your wrist:</strong> Notes+.",
        "<strong>You want a voice note turned into an email or minutes:</strong> Voxxo.",
        "<strong>You also want dictation in every text field:</strong> Voice to Text Keyboard & Notes.",
    ],
    "cases": [
        "A thought while running or walking, when you do not want to take out the phone (Talk Memo, Notes+, Voxxo, Voice to Text).",
        "A reminder that taps your wrist (Notes+).",
        "Meeting notes you want summarized (Voicenotes, Voxxo).",
        "A recording you also want to edit and share (Voice Memos).",
    ],
    "method": [
        "On 11 December 2026 we searched the US App Store for Apple Watch voice notes apps, which is the search the App Store suggests for \"watch voice notes\", kept apps whose own description says they record or take notes on the Apple Watch, and looked up six with Apple's lookup data for name, seller, price, rating, version, date, minimum iOS and description.",
        "We did not install or test the apps. What each one does is what its listing says. Apps are ordered by rating, highest first, and by number of ratings when the rounded rating is the same; the apps with no ratings yet go last. We left out apps with similar names whose listings do not describe the Apple Watch.",
        "Prices are only what a listing's text states. We do not compare features that a listing does not state.",
    ],
    "faq": [
        ("What is the best voice notes app for Apple Watch?",
         "It depends on what you want. Apple's Voice Memos is free, has 4.8 over 1.1 million ratings and syncs with iCloud. Voicenotes (4.8) adds summaries and AI. Talk Memo costs $3.99 once, Notes+ adds reminders, and Voxxo turns notes into emails or minutes with a subscription."),
        ("Can an Apple Watch turn my voice into text?",
         "Yes, in several apps. Talk Memo, Notes+, Voxxo and Voice to Text Keyboard & Notes all say the recording goes to your iPhone, where speech recognition writes it up. Voice Memos lists automatic transcripts in the English variants its listing names."),
        ("Is there a free Apple Watch voice notes app?",
         "Voice Memos is free. Notes+ is free with up to 25 notes and voice notes up to 1 minute, and Voxxo is free with 3 AI-processed notes. Talk Memo is a $3.99 purchase."),
        ("Does it work without my iPhone nearby?",
         "Voxxo's listing says recordings are saved on the watch and sync when the iPhone is back in range. For the others, check the listing or try it, because we did not test any app."),
        ("Does my voice leave my device?",
         "Talk Memo and Voice to Text Keyboard & Notes say transcription happens on the device, and Notes+ says it uses Apple's speech recognition on the iPhone where your language supports it. Voxxo offers cloud transcription in Pro, and Voicenotes lists AI features, so read their privacy policies."),
    ],
    "sources": src("us"),
}

PAGES = [EN]
