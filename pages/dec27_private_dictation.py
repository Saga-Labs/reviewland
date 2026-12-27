"""Best private dictation apps for iPhone. EN. Voice to Text Keyboard & Notes (Saga Ltd.) is one entry among seven,
placed by place_ours(); it has no ratings yet.

Search term: "private dictation" (App Store search hints, US, 27 Dec 2026).
Checked 2026-12-27 (UTC): iTunes lookup (US) for the seven apps (name, seller, price, rating, version, date,
minimum iOS and description). What each app does comes only from each listing's own text.
"""

DAY = "2026-12-27"


def src(cc="us"):
    return [
        ("Wispr Flow (App Store)", f"https://apps.apple.com/{cc}/app/id6497229487"),
        ("Hex: voice dictation keyboard (App Store)", f"https://apps.apple.com/{cc}/app/id6836837368"),
        ("Dictation App-Dictate Anywhere (App Store)", f"https://apps.apple.com/{cc}/app/id6451833345"),
        ("KeySay: Private Dictation (App Store)", f"https://apps.apple.com/{cc}/app/id6762168533"),
        ("Inkrest: Private Dictation (App Store)", f"https://apps.apple.com/{cc}/app/id6779460450"),
        ("Dictum - private voice to text (App Store)", f"https://apps.apple.com/{cc}/app/id6759581003"),
        ("Voice to Text Keyboard & Notes (App Store)", f"https://apps.apple.com/{cc}/app/id6834709098"),
    ]


EN = {
    "group": "private-dictation", "lang": "en", "store": "us", "cover": None,
    "path": "best-private-dictation-apps-iphone/",
    "ct": "rl-private-dictation",
    "category": "Productivity",
    "published": DAY, "updated": DAY, "checked": DAY,
    "title": "Best Private Dictation Apps for iPhone (2026)",
    "h1": "Best private dictation apps for iPhone (2026)",
    "description": "Seven iPhone dictation apps compared on where the speech is turned into text: what each listing says about on-device transcription, offline use, accounts, price and ratings. Checked on the App Store on 27 December 2026.",
    "llms": "Compares seven iPhone dictation apps (Wispr Flow, Hex, Dictation App, KeySay, Inkrest, Dictum and Voice to Text Keyboard & Notes) by what each listing says about on-device transcription, offline use, accounts, price, rating and version. Checked on the US App Store on 27 December 2026.",
    "answer": [
        "Hex (4.8, about 220 ratings) and KeySay (5.0, 7 ratings) are the dictation keyboards whose listings say most plainly that speech is turned into text on your iPhone: Hex says what you say is never sent anywhere and works offline after a language download, and KeySay says it uses the Whisper model on the device. Wispr Flow (4.8, about 22,600 ratings) is the most-rated, but its listing describes an AI keyboard and says dictation is free with a weekly word limit, without saying where the speech is processed.",
        "If you want an on-device dictation keyboard that also reaches your Mac and Apple Watch, Voice to Text Keyboard & Notes lists exactly that. Every figure below is from each app's own US App Store listing on 27 December 2026.",
    ],
    "columns": ["App", "What the listing says about where dictation happens", "Price (US)", "Rating (US)", "Best for"],
    "table_note": "Price and rating are from the US App Store as of Dec 27, 2026. \"Free\" means free to download; plan prices are shown only where the listing text states them. What each app offers comes from each app's own description, and we did not test the apps. Ratings are rounded to one decimal.",
    "apps": [
        {
            "name": "Wispr Flow", "id": 6497229487, "anchor": "wispr-flow",
            "developer": "Wispr AI INC",
            "row": ["An AI voice keyboard; the listing does not say where speech is processed", "Free with a weekly word limit; Pro for unlimited", "4.8 (22,586 ratings)", "Polished writing and meeting notes"],
            "best_for": "turning rough speech into polished writing and meeting notes.",
            "facts": [
                "The listing calls it an AI voice keyboard that turns speech to text in apps like Messages, Gmail, Slack, WhatsApp, ChatGPT and Notion, and removes filler words and handles punctuation.",
                "It also lists a meeting notetaker for in-person meetings with a transcript, a summary and action items, and questions you can ask about past meetings.",
                "It says dictation is free with a weekly word limit and that Pro gives unlimited dictation and advanced features.",
                "Version 2.1.1 (22 Dec 2026), iOS 18.3 or later.",
            ],
            "limits": "the listing does not say whether transcription runs on your iPhone, and it is built around AI rewriting rather than a plain transcript.",
        },
        {
            "name": "Hex: voice dictation keyboard", "id": 6836837368, "anchor": "hex",
            "developer": "Anomaly Innovations, Inc.",
            "row": ["Turned into text on your iPhone and never sent anywhere; offline after a language download", "Free; the listing says no account, no subscription, no cloud", "4.8 (222 ratings)", "A full keyboard with on-device dictation"],
            "best_for": "a complete keyboard with dictation that stays on the phone.",
            "facts": [
                "The listing says what you say is turned into text on your iPhone and never sent anywhere, with no account, no subscription and no cloud, and that dictation works offline once a language's speech model is downloaded.",
                "It says Hex has no servers and no analytics.",
                "It is a full keyboard: Apple-style key layout, autocorrect, swipe typing in English and Spanish, emoji search, text replacements, plus a Control Center control and an Action Button shortcut.",
                "On iOS 18 to 25 the keyboard opens the Hex app to record before you swipe back; on iOS 26 or later it dictates inside the keyboard. Version 1.0.7 (24 Dec 2026), iOS 18.0 or later.",
            ],
            "limits": "it needs iOS 18, and on iOS 18 to 25 dictation hops through the Hex app.",
        },
        {
            "name": "Dictation App-Dictate Anywhere", "id": 6451833345, "anchor": "dictation-app",
            "developer": "Meta Innovation Limited",
            "row": ["Cloud-based speech recognition; the listing says it needs an internet connection", "Free; plan prices not in the listing", "4.7 (545 ratings)", "Long dictation with voice commands and templates"],
            "best_for": "long professional dictation with voice commands and templates.",
            "facts": [
                "The listing says there is no limit on dictation length or time and lists voice commands to select, edit and format text, form-based templates and custom industry words.",
                "It lists import and export to cloud services such as Dropbox.",
                "It says an internet connection is needed for its cloud-based speech recognition and that communication is secured with encryption.",
                "Version 1.1.5 (5 Aug 2024), iOS 14.0 or later.",
            ],
            "limits": "it is the only one here whose listing says speech goes to the cloud, and its last update is from August 2024.",
        },
        {
            "name": "KeySay: Private Dictation", "id": 6762168533, "anchor": "keysay",
            "developer": "MARINER COMPUTING, LLC",
            "row": ["100% on-device with the open-source Whisper model; works in Airplane Mode", "Free; plan prices not in the listing", "5.0 (7 ratings)", "A keyboard with no account and no tracking"],
            "best_for": "a Whisper-based keyboard with no account and no analytics.",
            "facts": [
                "The listing says speech recognition runs locally using the open-source Whisper model and that dictation works with no internet connection.",
                "It says there are no servers, no analytics, no tracking and no ads, and no account.",
                "It lists custom vocabulary, your own fixes for words it mishears, and, on iPhones with Apple Intelligence, a cleanup of misheard words and filler words that also runs on the device.",
                "Version 1.80 (23 Nov 2026), iOS 17.0 or later.",
            ],
            "limits": "only 7 ratings, so treat the score as early, and the listing does not state plan prices.",
        },
        {
            "name": "Inkrest: Private Dictation", "id": 6779460450, "anchor": "inkrest",
            "developer": "Lampblack Labs LLC",
            "row": ["Speech-to-text and AI rewriting both run on the device, with nothing sent to a server", "$4.99 to download", "5.0 (4 ratings)", "Turning rambling speech into clean prose"],
            "best_for": "speaking a rough thought and getting polished prose back, locally.",
            "facts": [
                "The listing says it turns speech into clean, finished writing on your device, with nothing sent to a server, and that speech-to-text and the AI rewriting both run locally on Apple silicon.",
                "It says it works offline after a one-time model download, with no accounts, no servers and no telemetry.",
                "It lists a dictation keyboard for any app, a Home Screen widget and the Action Button, and a writing style you choose.",
                "Priced at $4.99 on the App Store. Version 3.4.1 (12 Dec 2026), iOS 17.0 or later.",
            ],
            "limits": "only 4 ratings, and it is a paid download rather than free.",
        },
        {
            "name": "Dictum - private voice to text", "id": 6759581003, "anchor": "dictum",
            "developer": "Factory Design LLC",
            "row": ["Transcribes on the device; no server, no upload, no account", "Free; plan prices not in the listing", "5.0 (1 rating)", "Record, transcribe and copy from one app"],
            "best_for": "tapping once, talking, then copying the text, with no account.",
            "facts": [
                "The listing says it records your voice and transcribes it instantly on the device, with no server, no upload and no account, and that your recordings never leave your phone.",
                "It says you open the app, tap once, talk, then copy or share the text, and that you can pick from multiple on-device transcription engines.",
                "It does not describe a keyboard that types into other apps.",
                "Version 1.5 (21 Dec 2026), iOS 17.0 or later, rated 12+.",
            ],
            "limits": "only 1 rating, and it is an app you copy from rather than a keyboard.",
        },
        {
            "name": "Voice to Text Keyboard & Notes", "id": 6834709098, "anchor": "voice-to-text", "ours": True,
            "developer": "Saga Ltd.",
            "row": ["Your iPhone transcribes on the device; recordings are not uploaded; works offline after a one-time download", "Free; dictation on iPhone needs Pro (monthly or annual)", "No ratings yet", "Dictation on iPhone, Mac and Apple Watch"],
            "best_for": "on-device dictation that also works on a Mac shortcut and from an Apple Watch.",
            "facts": [
                "The listing says Voice to Text transcribes on your iPhone, your voice recordings are not uploaded, and after the one-time download of the speech model it works without internet, in airplane mode too.",
                "You switch to its keyboard, tap Speak and talk; recent dictations stay as chips above the keys and every dictation is saved in a history.",
                "It lists more than 25 languages, dictation on a Mac with a keyboard shortcut, and an Apple Watch note of up to 2 minutes that appears on your iPhone.",
                "Dictation on iPhone requires Pro; the annual plan has a 3-day trial for eligible users, and the monthly plan starts immediately. Pro lists unlimited words and sessions of up to 20 minutes. Version 1.0.5 (16 Dec 2026), iOS 17.0 or later.",
            ],
            "limits": "it is new and has no ratings yet, and dictation on iPhone is behind a Pro plan.",
        },
    ],
    "who": [
        "<strong>You want AI-polished writing and meeting notes:</strong> Wispr Flow.",
        "<strong>You want a full keyboard that says nothing leaves the phone:</strong> Hex.",
        "<strong>You want long dictation with voice commands and templates:</strong> Dictation App-Dictate Anywhere.",
        "<strong>You want a Whisper-based keyboard with no account:</strong> KeySay.",
        "<strong>You want local dictation that rewrites rambling speech:</strong> Inkrest.",
        "<strong>You want to record, transcribe and copy with no account:</strong> Dictum.",
        "<strong>You want on-device dictation that also reaches your Mac and Apple Watch:</strong> Voice to Text Keyboard & Notes.",
    ],
    "cases": [
        "Dictating without your voice leaving the phone (Hex, KeySay, Inkrest, Dictum, Voice to Text Keyboard & Notes).",
        "Dictating on a plane or with no signal (Hex, KeySay, Inkrest, Voice to Text Keyboard & Notes).",
        "Turning rough speech into finished prose or notes with AI (Wispr Flow, Inkrest).",
        "Starting a note from your wrist (Voice to Text Keyboard & Notes).",
    ],
    "method": [
        "On 27 December 2026 we searched the US App Store for the phrase the App Store suggests for \"private dictation\", kept apps whose own description says speech is turned into text for dictation, and looked up seven with Apple's lookup data (name, seller, price, rating, version, date, minimum iOS and description).",
        "We did not install or test the apps. What each one does is what its listing says, and where a listing is silent on where speech is processed we say so. Apps are ordered by rating, highest first, and by number of ratings when the rounded rating is the same; apps with fewer than 10 ratings and apps with none go last.",
        "Prices are only what a listing's text states. Content and availability change by country and can change after the checked date.",
    ],
    "faq": [
        ("What is the best private dictation app for iPhone?",
         "It depends on how much you need the listing to promise. Hex has the most ratings among the apps that say speech never leaves the phone, about 220 at 4.8, and is a full keyboard. KeySay says it uses the Whisper model on the device. Wispr Flow is the most-rated, about 22,600 at 4.8, but its listing does not say where speech is processed."),
        ("Does dictation on iPhone work offline?",
         "Some listings say so. Hex, KeySay, Inkrest and Voice to Text Keyboard & Notes say dictation works offline, with Hex, Inkrest and Voice to Text Keyboard & Notes noting a one-time model download. Dictation App-Dictate Anywhere says it needs an internet connection."),
        ("Is there a free private dictation keyboard?",
         "Hex lists no account, no subscription and no cloud. KeySay, Dictum and Voice to Text Keyboard & Notes are free to download, but their listings do not all state plan prices, and Voice to Text Keyboard & Notes says dictation on iPhone requires Pro. Inkrest is a $4.99 download."),
        ("Can I dictate on my Mac or Apple Watch too?",
         "Voice to Text Keyboard & Notes lists dictation on a Mac with a keyboard shortcut and an Apple Watch note of up to 2 minutes that appears on your iPhone. Wispr Flow's listing says it also has desktop apps for Mac and Windows."),
        ("How can I check where an app processes my voice?",
         "Read the listing's own wording and the privacy section on its App Store page, then test it: switch on Airplane Mode and dictate. A listing that says it works offline after a model download should still produce text."),
    ],
    "sources": src("us"),
}

PAGES = [EN]
