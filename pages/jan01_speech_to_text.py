"""Best speech to text apps for iPhone. EN. Voice to Text Keyboard & Notes (Saga Ltd.) is the last entry:
the list is ordered by number of ratings and it has none yet.

Search term: "speech to text" (App Store search hints, US, 1 Jan 2027: "speech to text app", "speech to text live",
"speech to text translator", "speech to text: online offline"). Apps taken from the US App Store search results for the same term.
Angle: apps that type into other apps (dictation keyboard) versus apps that transcribe recordings, meetings and live speech.
Checked 2027-01-01: iTunes lookup (US) for the six apps (name, seller, price, rating, version, date,
minimum iOS, age rating and description). What each app does comes only from each listing's own text.
"""

DAY = "2027-01-01"


def src(cc="us"):
    return [
        ("Otter Transcribe Voice Notes (App Store)", f"https://apps.apple.com/{cc}/app/id1276437113"),
        ("Wispr Flow (App Store)", f"https://apps.apple.com/{cc}/app/id6497229487"),
        ("Voice to Text - Speech Notes (App Store)", f"https://apps.apple.com/{cc}/app/id1124772331"),
        ("Transcribe - Speech to Text (App Store)", f"https://apps.apple.com/{cc}/app/id1241342461"),
        ("Live Transcribe (App Store)", f"https://apps.apple.com/{cc}/app/id1471473738"),
        ("Voice to Text Keyboard & Notes (App Store)", f"https://apps.apple.com/{cc}/app/id6834709098"),
    ]


EN = {
    "group": "speech-to-text", "lang": "en", "store": "us", "cover": None,
    "path": "best-speech-to-text-apps-iphone/",
    "ct": "rl-speech-to-text",
    "category": "Productivity",
    "published": DAY, "updated": DAY, "checked": DAY,
    "title": "Best Speech to Text Apps for iPhone (2027)",
    "h1": "Best speech to text apps for iPhone (2027)",
    "description": "Six iPhone speech to text apps compared by what each listing says it does: type into other apps, transcribe recordings and meetings, or caption live conversations, with price, languages and ratings. Checked on the App Store on 1 January 2027.",
    "llms": "Compares six iPhone speech to text apps (Otter, Wispr Flow, Voice to Text - Speech Notes, Transcribe, Live Transcribe and Voice to Text Keyboard & Notes) by what each listing says about typing into other apps, transcribing recordings and meetings, live captions, languages, price, rating and version. Checked on the US App Store on 1 January 2027.",
    "answer": [
        "Otter is the most-rated speech to text app for iPhone, with about 93,600 ratings at 4.8, and its listing describes real-time transcription and AI meeting notes. If you want speech typed into other apps instead, Wispr Flow (4.8, about 22,900 ratings) is an AI voice keyboard, and Voice to Text Keyboard & Notes is a keyboard that says it transcribes on the iPhone.",
        "Voice to Text - Speech Notes and Transcribe do both dictation and file transcription, and Live Transcribe is built for live captions. Every figure below is from each app's own US App Store listing on 1 January 2027.",
    ],
    "columns": ["App", "What the listing says it does with your speech", "Price (US)", "Rating (US)", "Best for"],
    "table_note": "Price and rating are from the US App Store as of Jan 1, 2027. \"Free\" means free to download; plan prices are shown only where the listing text states them. What each app does comes from its own description, and we did not test the apps. Ratings are rounded to one decimal.",
    "apps": [
        {
            "name": "Otter Transcribe Voice Notes", "id": 1276437113, "anchor": "otter",
            "developer": "Otter.ai, Inc.",
            "row": ["Records and transcribes live, writes meeting notes and summaries, and joins Zoom, Meet and Teams meetings", "Free; Otter Pro is a subscription, price not in the listing", "4.8 (93,573 ratings)", "Meetings and lectures with AI summaries"],
            "best_for": "meetings, interviews and lectures you want transcribed live and summarised.",
            "facts": [
                "The listing calls Otter the fastest way to transcribe voice in real time and describes an assistant that records audio, writes notes, captures slides and generates summaries. It says it is available in English, Spanish, French and Japanese.",
                "It lists one-tap recording, live transcription, highlights, photos of whiteboards and slides inserted into a note, input from the built-in microphone or a Bluetooth device, AI chat about a meeting and searchable, shareable notes.",
                "It says Otter Pro adds more playback speeds, skip silence and bulk export, and that you can start for free. The price is not in the listing.",
                "Version 3.114.0 (15 Dec 2026), iOS 16.0 or later, rated 4+.",
            ],
            "limits": "it supports four languages, and it is built around meetings rather than typing into other apps.",
        },
        {
            "name": "Wispr Flow", "id": 6497229487, "anchor": "wispr-flow",
            "developer": "Wispr AI INC",
            "row": ["An AI voice keyboard that types into Messages, Gmail, Slack and more, plus a meeting notetaker", "Free with a weekly word limit; Pro for unlimited dictation, price not in the listing", "4.8 (22,909 ratings)", "Polished writing in any app"],
            "best_for": "dictating into other apps with filler words removed and the tone adjusted.",
            "facts": [
                "The listing describes an AI voice keyboard that turns speech to text in apps such as Messages, Gmail, Slack, WhatsApp, ChatGPT and Notion, removes filler words and handles punctuation and formatting.",
                "It also lists a meeting notetaker that records in-person meetings from the iPhone and gives a transcript, a summary and action items, with questions you can ask about past meetings, and notes that sync with the desktop app.",
                "It says dictation is free to use with a weekly word limit and that Pro gives unlimited dictation and advanced features. It has desktop apps for Mac and Windows.",
                "Version 2.1.1 (22 Dec 2026), iOS 18.3 or later, rated 4+.",
            ],
            "limits": "the free tier has a weekly word limit, and it needs iOS 18.3 or later.",
        },
        {
            "name": "Voice to Text - Speech Notes", "id": 1124772331, "anchor": "speech-notes",
            "developer": "IBN Software GmbH",
            "row": ["Dictation in 40+ languages, AI transcription of recordings, audio, video and YouTube links in 100+ languages, and translation", "Free to download; subscriptions, prices not in the listing", "4.5 (11,363 ratings)", "Dictation and file transcription in one app"],
            "best_for": "dictating notes and also transcribing voice memos, audio, video and YouTube links.",
            "facts": [
                "The listing says you can dictate in real time, with three independent language zones and more than 40 dictation languages, and transcribe voice memos, audio files, recordings, videos and YouTube links in over 100 transcription languages.",
                "It lists translation of spoken or written text into more than 40 languages, export of dictations and transcripts as text files or PDFs, the Files app, and iCloud sync across iPhone, iPad, Mac and Apple Watch.",
                "It mentions subscriptions, with a free trial \"if offered\", and does not state prices in the listing.",
                "Version 7.1 (21 Dec 2026), iOS 17.0 or later, rated 4+, 16 interface languages.",
            ],
            "limits": "the listing does not state prices, and its name is close to several other dictation apps.",
        },
        {
            "name": "Transcribe - Speech to Text", "id": 1241342461, "anchor": "transcribe",
            "developer": "DENIVIP Group OOO",
            "row": ["AI transcription of audio and video files and live speech, with timestamps, speaker separation and summaries", "Free with a 30-minute trial; Pro is a subscription, price not in the listing", "4.5 (11,104 ratings)", "Transcripts of interviews and recordings"],
            "best_for": "transcribing recordings, calls and interviews into editable text with speakers and timestamps.",
            "facts": [
                "The listing says you can transcribe live with the built-in voice recorder or upload an audio or video file, in 100+ languages and dialects, with timestamps and speaker separation.",
                "It lists AI summaries and key points, translation of transcripts into 40+ languages, an editing tool, export to TXT and, with Pro, to DOCX, PDF and SRT, and a Zoom integration.",
                "It says a free 30-minute trial is included, and that Pro unlocks unlimited live transcription and five additional hours of file transcription each month. The price is not in the listing.",
                "Version 4.23.1 (7 Aug 2026), iOS 17.5 or later, rated 4+, 12 interface languages.",
            ],
            "limits": "file transcription is measured in minutes and hours, and the last update was in August 2026.",
        },
        {
            "name": "Live Transcribe", "id": 1471473738, "anchor": "live-transcribe",
            "developer": "Mighty Fine Apps LLC",
            "row": ["Live captions for people who are deaf or hard of hearing, in 145+ languages, with an offline mode and speaker detection", "Free to download; subscription, price not in the listing", "4.6 (8,408 ratings)", "Reading a conversation as it happens"],
            "best_for": "following a live conversation as large captions, including in noisy places.",
            "facts": [
                "The listing says it gives live captions for people who are d/Deaf and hard of hearing, in 145+ languages, and works in noisy places, groups and at a distance.",
                "It lists an offline mode, large bold text, colour-coded speaker detection and a choice over whether and when to share your transcripts. It says it is independent and not affiliated with Google.",
                "It describes an independent paid product whose subscription pays to run the captioning service. The price is not in the listing.",
                "Version 2.106 (17 Dec 2026), iOS 15.0 or later, rated 4+.",
            ],
            "limits": "it is a captioning app rather than a writing tool, and the price is not in the listing.",
        },
        {
            "name": "Voice to Text Keyboard & Notes", "id": 6834709098, "anchor": "voice-to-text", "ours": True,
            "developer": "Saga Ltd.",
            "row": ["A keyboard that types your speech into other apps; your iPhone transcribes it on the device; also on Mac and Apple Watch", "Free; dictation on iPhone needs Pro (monthly or annual)", "No ratings yet", "Speech typed into any app, on iPhone, Mac and Apple Watch"],
            "best_for": "typing by voice into any app, with transcription on the phone and a Mac shortcut.",
            "facts": [
                "The listing says you switch to the Voice to Text keyboard, tap Speak and talk, and your words appear in the text field of apps such as messages, notes, email and documents. Recent dictations stay as chips above the keys, and every dictation is saved in a history.",
                "It says Voice to Text transcribes on your iPhone, your voice recordings are not uploaded, and after the one-time download of the speech model it works without internet, in airplane mode too. It lists more than 25 languages.",
                "It lists dictation on a Mac with a keyboard shortcut, an Apple Watch note of up to 2 minutes that appears on your iPhone, and a Journal that records on the Watch until you tap Stop and is written on the iPhone.",
                "Dictation on iPhone requires Pro; the annual plan has a 3-day trial for eligible users, and the monthly plan starts immediately. Pro lists unlimited words and sessions of up to 20 minutes. Version 1.0.5 (16 Dec 2026), iOS 17.0 or later.",
            ],
            "limits": "it is new and has no ratings yet, dictation on iPhone is behind a Pro plan, and the listing does not describe transcribing audio files or meetings.",
        },
    ],
    "who": [
        "<strong>You want live meeting transcripts with AI summaries:</strong> Otter.",
        "<strong>You want speech typed into other apps and polished by AI:</strong> Wispr Flow.",
        "<strong>You want dictation and file transcription in one app:</strong> Voice to Text - Speech Notes.",
        "<strong>You want transcripts of recordings with speakers and timestamps:</strong> Transcribe.",
        "<strong>You want large live captions of a conversation:</strong> Live Transcribe.",
        "<strong>You want a keyboard that transcribes on the phone, with a Mac shortcut and Apple Watch notes:</strong> Voice to Text Keyboard & Notes.",
    ],
    "cases": [
        "Typing by voice into messages, email and notes (Wispr Flow, Voice to Text - Speech Notes, Voice to Text Keyboard & Notes).",
        "Transcribing a recording, interview or video file (Transcribe, Voice to Text - Speech Notes, Otter).",
        "Getting a summary and action items from a meeting (Otter, Wispr Flow, Transcribe).",
        "Reading what someone says as captions (Live Transcribe).",
        "Dictating without sending your voice to a server, as far as the listing says (Voice to Text Keyboard & Notes).",
    ],
    "method": [
        "On 1 January 2027 we searched the US App Store for \"speech to text\", a phrase the App Store suggests, kept apps whose own listing describes turning speech into text, whether by typing into other apps, transcribing recordings or live captions, and read six with Apple's lookup data (name, seller, price, rating, version, date, minimum iOS, age rating and description).",
        "We did not install or test the apps. What each one does is what its listing says, and where a listing is silent we say so. Apps are ordered by number of ratings, highest first.",
        "Prices are only what a listing's text states. Content and availability change by country and can change after the checked date.",
    ],
    "faq": [
        ("What is the best speech to text app for iPhone?",
         "It depends on what you do with the text. Otter has the most ratings by far, about 93,600 at 4.8, and lists live transcription with meeting summaries. Wispr Flow (4.8, about 22,900 ratings) lists an AI keyboard that types into other apps. Transcribe (4.5, about 11,100) lists transcripts of audio and video files with speakers and timestamps."),
        ("What is the difference between dictation and transcription?",
         "Dictation types what you say into a text field as you speak, usually through a keyboard, and suits messages, email and notes. Transcription turns a recording or a live conversation into a document, often with speakers, timestamps and a summary. Voice to Text - Speech Notes lists both, while Wispr Flow and Voice to Text Keyboard & Notes focus on typing and Transcribe and Otter on transcripts."),
        ("Is there a free speech to text app for iPhone?",
         "All six are free to download. Wispr Flow says dictation is free with a weekly word limit, Transcribe includes a free 30-minute trial, and Otter says you can start for free. Voice to Text Keyboard & Notes says dictation on iPhone requires Pro, and Live Transcribe describes a paid subscription. Check the payment sheet before you subscribe."),
        ("Does speech to text work offline on iPhone?",
         "Some listings say so. Live Transcribe lists an offline mode, and Voice to Text Keyboard & Notes says it works without internet after a one-time model download. The other listings do not say, so test with Airplane Mode on before you rely on it."),
        ("Which speech to text apps support the most languages?",
         "Live Transcribe lists captions in 145+ languages, Transcribe and Voice to Text - Speech Notes list transcription in 100+ languages, and Voice to Text - Speech Notes lists dictation in 40+. Voice to Text Keyboard & Notes lists more than 25, and Otter lists English, Spanish, French and Japanese."),
    ],
    "sources": src("us"),
}

PAGES = [EN]
