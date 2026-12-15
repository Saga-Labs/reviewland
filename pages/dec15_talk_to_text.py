"""Best talk to text apps for iPhone. EN. Voice to Text Keyboard & Notes (ours, Saga Ltd.) is the last
entry: the list is ordered by rating and it has none yet.

Search term: "talk to text" (App Store search hints, US, 15 Dec 2026).
Checked 2026-12-15 (UTC): iTunes lookup (US) for the seven apps (name, seller, price, rating, version, date,
minimum iOS and description). What each app does comes only from each listing's own text.
"""

DAY = "2026-12-15"
AS_OF = "Dec 15, 2026"


def src(cc="us"):
    return [
        ("Voicenotes AI Notes & Meetings (App Store)", f"https://apps.apple.com/{cc}/app/id6483293628"),
        ("SpeakApp AI: Voice Notes (App Store)", f"https://apps.apple.com/{cc}/app/id6468764490"),
        ("Transcribe Audio to Text Notes (App Store)", f"https://apps.apple.com/{cc}/app/id1460290478"),
        ("Transcribe AI: Voice to Text (App Store)", f"https://apps.apple.com/{cc}/app/id6451265628"),
        ("Voice to Text — Speech Notes (App Store)", f"https://apps.apple.com/{cc}/app/id1124772331"),
        ("Transcribe - Speech to Text (App Store)", f"https://apps.apple.com/{cc}/app/id1241342461"),
        ("Voice to Text Keyboard & Notes (App Store)", f"https://apps.apple.com/{cc}/app/id6834709098"),
    ]


EN = {
    "group": "talk-to-text", "lang": "en", "store": "us", "cover": None,
    "path": "best-talk-to-text-apps-iphone/",
    "ct": "rl-talk-to-text",
    "category": "Productivity",
    "published": DAY, "updated": DAY, "checked": DAY,
    "title": "Best Talk to Text Apps for iPhone (2026)",
    "h1": "Best talk to text apps for iPhone (2026)",
    "description": "Seven iPhone apps that turn your voice into text: what each listing says about live dictation, file transcription, summaries, a keyboard, price and ratings. Checked on the App Store on 15 December 2026.",
    "llms": "Compares seven iPhone talk to text apps (Voicenotes, SpeakApp AI, Transcribe Audio to Text Notes, Transcribe AI, Voice to Text - Speech Notes, Transcribe - Speech to Text and Voice to Text Keyboard & Notes) by what each listing says about live dictation, file transcription, summaries, keyboard use, price, rating and version. Checked on the US App Store on 15 December 2026.",
    "answer": [
        "Voicenotes (4.8, about 7,400 ratings) is the best-rated talk to text app in this list and adds summaries and an AI that remembers your notes, while Voice to Text - Speech Notes (about 11,400 ratings) and Transcribe - Speech to Text (about 11,100) have the most ratings, at 4.5. SpeakApp AI (4.6, about 9,900 ratings) turns speech into clean text and then into emails or bullet notes.",
        "If you want to talk into the text field of any app rather than record a note, Voice to Text Keyboard & Notes is the one built as a keyboard. Every figure below is from each app's own US App Store listing on 15 December 2026.",
    ],
    "columns": ["App", "How you talk to text", "Price (US)", "Rating (US)", "Best for"],
    "table_note": "Price and rating are from the US App Store as of Dec 15, 2026. \"Free\" means free to download; plan prices are shown only where the listing text states them, and none of these listings do. What each app does comes from each app's own description. Ratings are rounded to one decimal.",
    "apps": [
        {
            "name": "Voicenotes AI Notes & Meetings", "id": 6483293628, "anchor": "voicenotes",
            "developer": "Coping Hard Inc.",
            "row": ["Record, and it transcribes in 100+ languages, then summarizes", "Free; plan prices not in the listing", "4.8 (7,389 ratings)", "Voice notes you can ask questions about later"],
            "best_for": "talking out an idea or a meeting and getting a summary you can search.",
            "facts": [
                "The listing says you hit record, it transcribes your speech, summarizes what matters and lets you ask your AI to recall details, dates and decisions later.",
                "It lists accurate transcription in 100+ languages, search across everything you recorded, and creating content from your notes.",
                "It works on iOS, macOS and watchOS and lists Notion, Todoist, Readwise, WhatsApp (via bot) and Zapier.",
                "Version 2.3.1 (11 Dec 2026), iOS 16.0 or later.",
            ],
            "limits": "it is a note-taking app rather than a keyboard, and the listing does not state plan prices.",
        },
        {
            "name": "SpeakApp AI: Voice Notes", "id": 6468764490, "anchor": "speakapp",
            "developer": "VoicePop Inc.",
            "row": ["One tap to record; real-time text without filler words", "Free; plan prices not in the listing", "4.6 (9,929 ratings)", "Turning speech into emails, tasks and bullet notes"],
            "best_for": "talking a draft and having AI tidy it into an email, a task or bullet points.",
            "facts": [
                "The listing says it captures your voice with a single tap and transcribes it in real time, with punctuation and without filler words or repetitions.",
                "It lists importing recordings from other apps, files or YouTube, and voice messages from WhatsApp and Telegram.",
                "It adds summaries, bullet notes, translations, conversion into an email or a task, tone adjustment and AI length adjustment.",
                "Version 4.43 (14 Dec 2026), iOS 16.0 or later.",
            ],
            "limits": "the listing does not state plan prices, and it is built around recordings more than a keyboard.",
        },
        {
            "name": "Transcribe Audio to Text Notes", "id": 1460290478, "anchor": "transcribe-notes",
            "developer": "WBS s. r. o.",
            "row": ["Record or import audio and video, with speaker labels", "Free; weekly or yearly Unlimited plans, prices not in the listing", "4.6 (3,788 ratings)", "Lectures and interviews you want as editable text"],
            "best_for": "turning a lecture, call or video into a transcript with speaker labels.",
            "facts": [
                "The listing says you can record or import audio and video, live transcribe conversations and paste links from YouTube, TikTok and Instagram.",
                "It lists speaker identification, summaries, rewrites, chatting with your notes, translation and export to PDF, TXT or DOCX.",
                "It says each note is encrypted and stored privately, and offers Yearly Unlimited and Weekly Unlimited subscriptions.",
                "Version 2.20 (11 Dec 2026), iOS 15.0 or later.",
            ],
            "limits": "full use needs a subscription and the listing does not state its prices.",
        },
        {
            "name": "Transcribe AI: Voice to Text", "id": 6451265628, "anchor": "transcribe-ai",
            "developer": "Tharindu Prabath",
            "row": ["Speak into the phone; get a transcript, a tidy note, key points and a summary", "Free; plan prices not in the listing", "4.6 (861 ratings)", "Meetings, lectures and idea journals"],
            "best_for": "speaking a thought and getting a clean note and a short summary back.",
            "facts": [
                "The listing says you speak into your phone and it converts your words into a transcription.",
                "It adds an AI-processed note, a list of important points and a summarized version.",
                "It suggests meetings, study, idea journals, interviews and podcasts as uses. Rated 17+.",
                "Version 1.25.1 (20 Sep 2026), iOS 17.0 or later.",
            ],
            "limits": "it has fewer ratings than the bigger apps here and the listing does not state plan prices.",
        },
        {
            "name": "Voice to Text — Speech Notes", "id": 1124772331, "anchor": "voice-to-text-speech-notes",
            "developer": "IBN Software GmbH",
            "row": ["Dictate in real time in 40+ languages, or transcribe recordings in 100+", "Free; subscriptions, prices not in the listing", "4.5 (11,353 ratings)", "Dictation, transcripts and translation in one app"],
            "best_for": "dictating notes and also transcribing recordings, videos and YouTube links.",
            "facts": [
                "The listing says you can dictate text in real time and configure three independent language zones, with more than 40 dictation languages.",
                "It lists AI transcription of voice memos, audio files, videos and YouTube links in over 100 languages, and translation into more than 40 languages.",
                "It exports text files or PDFs and syncs across iPhone, iPad, Mac and Apple Watch with iCloud, with Apple Shortcuts.",
                "Version 6.40 (11 Nov 2026), iOS 17.0 or later.",
            ],
            "limits": "dictation is behind subscriptions whose prices are not in the listing text.",
        },
        {
            "name": "Transcribe - Speech to Text", "id": 1241342461, "anchor": "transcribe",
            "developer": "DENIVIP Group OOO",
            "row": ["Record live or upload audio and video; transcripts in 100+ languages", "Free; subscription, price not in the listing", "4.5 (11,070 ratings)", "Meetings, calls and WhatsApp voice messages"],
            "best_for": "transcripts of calls, voice messages and files, with timestamps and speakers.",
            "facts": [
                "The listing says you can transcribe live with the built-in recorder or upload an audio or video file, and that it will transcribe phone calls and WhatsApp voice messages.",
                "It lists 100+ languages and dialects, timestamps, speaker separation, AI summaries and translation into 40+ languages.",
                "It says 30 minutes are included to try it, and that transcripts and unused time credits stay with you after a subscription ends.",
                "Version 4.23.1 (7 Aug 2026), iOS 17.5 or later.",
            ],
            "limits": "it needs iOS 17.5 and its latest update is older than most apps here.",
        },
        {
            "name": "Voice to Text Keyboard & Notes", "id": 6834709098, "anchor": "voice-to-text-keyboard", "ours": True,
            "developer": "Saga Ltd.",
            "row": ["A keyboard: tap Speak and your words appear in any text field", "Free; dictation on iPhone needs Pro (monthly or annual)", "No ratings yet", "Talking straight into messages, notes and email"],
            "best_for": "talking into the app you are already typing in, with a history of what you said.",
            "facts": [
                "The listing says you switch to the Voice to Text keyboard, tap Speak and your words appear in the text field of messages, notes, email and documents.",
                "Your recent dictations stay as chips above the keys and every dictation is saved in a history you can copy from.",
                "It says it transcribes on your iPhone, recordings are not uploaded, and after a one-time speech model download it works without internet, in airplane mode too.",
                "It lists more than 25 languages, Apple Watch notes of up to 2 minutes and a Mac shortcut. Dictation on iPhone requires Pro, with a 3-day trial on the annual plan for eligible users. Version 1.0.4 (10 Dec 2026), iOS 17.0 or later.",
            ],
            "limits": "it is new and has no ratings yet, it does not transcribe audio files and dictation needs Pro.",
        },
    ],
    "who": [
        "<strong>You want summaries and an AI that remembers your notes:</strong> Voicenotes.",
        "<strong>You want speech turned into an email, a task or bullet points:</strong> SpeakApp AI.",
        "<strong>You want transcripts of lectures, calls or videos with speaker labels:</strong> Transcribe Audio to Text Notes or Transcribe - Speech to Text.",
        "<strong>You want a quick clean note and key points:</strong> Transcribe AI.",
        "<strong>You want dictation plus translation and iCloud sync:</strong> Voice to Text - Speech Notes.",
        "<strong>You want to talk into any text field:</strong> Voice to Text Keyboard & Notes.",
    ],
    "cases": [
        "Talking a message or email instead of typing it (Voice to Text Keyboard & Notes, SpeakApp AI).",
        "Capturing a meeting or a lecture as text (Voicenotes, Transcribe - Speech to Text, Transcribe Audio to Text Notes).",
        "Turning a WhatsApp voice message into text (SpeakApp AI, Transcribe - Speech to Text).",
        "Dictating in one language and translating it (Voice to Text - Speech Notes).",
    ],
    "method": [
        "On 15 December 2026 we searched the US App Store for the phrase the App Store suggests for \"talk to text\", kept apps whose own description says they turn speech into text on the iPhone, and looked up seven with Apple's lookup data (name, seller, price, rating, version, date, minimum iOS and description).",
        "We did not install or test the apps. What each one does is what its listing says. Apps are ordered by rating, highest first, and by number of ratings when the rounded rating is the same; the apps with no ratings yet go last.",
        "Prices are only what a listing's text states. Accuracy and speed are not compared, because a listing cannot show them.",
    ],
    "faq": [
        ("What is the best talk to text app for iPhone?",
         "It depends on how you want to talk. Voicenotes has the best rating, 4.8 over about 7,400 ratings, and adds summaries. Voice to Text - Speech Notes and Transcribe - Speech to Text have the most ratings, about 11,400 and 11,100 at 4.5. Voice to Text Keyboard & Notes is built as a keyboard, so your words appear in any text field."),
        ("Can I talk to text in any app on iPhone?",
         "Apple's built-in keyboard has a dictation key. Among the apps here, Voice to Text Keyboard & Notes lists a keyboard where you tap Speak and your words appear in the text field of the app you are in. The others are apps you open to record, dictate or import audio."),
        ("Can talk to text apps transcribe a WhatsApp voice message?",
         "SpeakApp AI lists importing voice messages from WhatsApp and Telegram, and Transcribe - Speech to Text says it will transcribe WhatsApp voice messages and phone calls."),
        ("Are talk to text apps free?",
         "All seven are free to download, but full use is paid in most. Transcribe - Speech to Text says 30 minutes are included to try it, and Voice to Text Keyboard & Notes lists dictation on iPhone as a Pro feature. None of the listings state plan prices in their text, so check the payment sheet in each app."),
        ("Does my voice leave my phone?",
         "Voice to Text Keyboard & Notes says it transcribes on your iPhone and recordings are not uploaded. Transcribe Audio to Text Notes says notes are encrypted and stored privately. For the others the listings do not say, so check each privacy label before you use one."),
    ],
    "sources": src("us"),
}

PAGES = [EN]
