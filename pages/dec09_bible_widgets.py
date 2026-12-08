"""Best daily Bible verse widget apps for iPhone. EN. Bible Videos (ours, on sale since 24 Nov 2026) is the last entry:
the list is ordered by rating and it has none yet.

Checked 2026-12-09 (UTC): iTunes lookup (US) for the six apps (name, seller, price, rating, version, date, minimum iOS,
in-app purchases and description). What each widget does comes only from each listing's own text. Apps whose listing
does not mention a widget (Bible by Life.Church, #Bible - Verse of the Day) are not ranked.
"""

DAY = "2026-12-09"
AS_OF = "Dec 9, 2026"


def src(cc="us"):
    return [
        ("Bible Chat: Daily Devotional (App Store)", f"https://apps.apple.com/{cc}/app/id6448849666"),
        ("Bible Widgets: Verses & Prayer (App Store)", f"https://apps.apple.com/{cc}/app/id6745089450"),
        ("Bible Widget (App Store)", f"https://apps.apple.com/{cc}/app/id6468968478"),
        ("Daily Bible Verse Widget (App Store)", f"https://apps.apple.com/{cc}/app/id6739746345"),
        ("Bible Videos: Audio & Prayer (App Store)", f"https://apps.apple.com/{cc}/app/id6833978906"),
        ("Bible Widget Verses: PrayTime (App Store)", f"https://apps.apple.com/{cc}/app/id6758888164"),
    ]


EN = {
    "group": "bible-widgets", "lang": "en", "store": "us", "cover": None,
    "path": "best-daily-bible-verse-widget-apps-iphone/",
    "ct": "rl-bible-widgets",
    "category": "Reference",
    "published": DAY, "updated": DAY, "checked": DAY,
    "title": "Best Daily Bible Verse Widget Apps for iPhone (2026)",
    "h1": "Best daily Bible verse widget apps for iPhone (2026)",
    "description": "Six iPhone apps that put a Bible verse on your Home Screen or Lock Screen, compared: what each widget shows, what you can customize, what the subscription is for and the rating. Checked on the App Store on 9 December 2026.",
    "llms": "Compares six iPhone apps with a Bible verse widget for the Home Screen or Lock Screen (Bible Chat, Bible Widgets: Verses & Prayer, Bible Widget, Daily Bible Verse Widget, Bible Videos: Audio & Prayer and Bible Widget Verses: PrayTime) by what the widget shows, customization, subscription, rating and version. Checked on the App Store on Dec 9, 2026.",
    "answer": [
        "For a daily verse on your iPhone, Bible Widgets: Verses & Prayer (4.9) is the most customizable here: its listing says you can show verses, prayers, quotes or affirmations on a photo you upload. Bible Widget (4.8) adds Lock Screen widgets, including one with larger text, and Bible Chat (4.9) lists a Bible verse widget inside a larger Bible and prayer app. Daily Bible Verse Widget (4.8) keeps to a simple widget plus sharing. We checked six apps on Dec 9, 2026.",
        "All six are free to download. Four sell a subscription or a purchase for more features. In Bible Videos: Audio & Prayer, which is new and has no ratings yet, the widgets are free and the subscription is for videos and audio. Bible Widget Verses: PrayTime lists no in-app purchases.",
    ],
    "columns": ["App", "Widget", "Price (US)", "Rating (US)", "Best for"],
    "table_note": "Price and rating are from the US App Store as of Dec 9, 2026. \"Free\" means free to download. The widget details and what the purchases unlock come from each app's own description. Ratings are rounded to one decimal.",
    "apps": [
        {
            "name": "Bible Chat: Daily Devotional", "id": 6448849666, "anchor": "bible-chat",
            "developer": "Book Vitals Inc.",
            "row": ["Bible verse widget for the Lock Screen and Home Screen; Daily Prayer and Send a Blessing widgets", "Free; in-app purchases from $2.99 to $59.99", "4.9", "A widget inside a full Bible and prayer app"],
            "best_for": "a verse widget when you also want Bible study plans, prayer and several Bible versions in the same app.",
            "facts": [
                "The listing names a Bible Verse Widget that shows a new verse every day on the Lock Screen or Home Screen.",
                "It also names a Send a Blessing widget and Daily Prayer widgets.",
                "The listing says the subscription unlocks unlimited conversations, every feature and exclusive designs for the Daily Prayer widgets.",
                "Version 6.0.0 (1 Dec 2026), iOS 17.0 or later.",
            ],
            "limits": "the widget is one feature among many, and the listing prices run from $2.99 to $59.99 across several plans, so check the payment sheet.",
        },
        {
            "name": "Bible Widgets: Verses & Prayer", "id": 6745089450, "anchor": "bible-widgets-monkey-taps",
            "developer": "Monkey Taps",
            "row": ["Home and Lock Screen widgets with verses, prayers, quotes or affirmations", "Free; Premium and lifetime purchases from $14.99 to $59.99", "4.9", "The most customization"],
            "best_for": "choosing what the widget shows and putting it on your own photo.",
            "facts": [
                "The listing says you can display verses, prayers, quotes or affirmations in your widget.",
                "You can upload your own background photo or pick one from the gallery, per the listing.",
                "You can save quotes, build collections by theme and export quotes as images.",
                "Saved content can be read offline, per the listing. Version 7.13.0 (7 Dec 2026), iOS 18.0 or later.",
            ],
            "limits": "it needs iOS 18.0, and the purchase list has many Premium and lifetime options between $14.99 and $59.99.",
        },
        {
            "name": "Bible Widget", "id": 6468968478, "anchor": "bible-widget",
            "developer": "Kawaii, Incorporated",
            "row": ["Home Screen widget on a background you choose; Lock Screen widgets, one with larger text", "Free; Patron plans from $4.99 to $29.99", "4.8", "Topics and a Lock Screen widget with big text"],
            "best_for": "a verse chosen by topic (love, faith, hope, prayer, peace, strength) with a large-text Lock Screen option.",
            "facts": [
                "The listing says tapping the widget opens the verse in the app.",
                "It offers topics for what you need now, a devotional to reflect on and a prayer to pray.",
                "You can share a verse as an image and read and search the whole Bible, per the listing.",
                "Version 2.1.7 (28 Nov 2026), iOS 17.0 or later.",
            ],
            "limits": "the Patron plans are weekly ($4.99), monthly ($9.99) or a $29.99 plan, and the listing does not say which features need them.",
        },
        {
            "name": "Daily Bible Verse Widget", "id": 6739746345, "anchor": "daily-bible-verse-widget",
            "developer": "Daniel Ni",
            "row": ["Home and Lock Screen widgets with a daily verse", "Free; Premium plans from $2.99 to $99.99", "4.8", "A simple widget you can share from"],
            "best_for": "a plain daily verse on the Home and Lock Screen that you can send to friends.",
            "facts": [
                "The listing describes a daily Bible verse on your Home or Lock Screen with a clean, simple design.",
                "You can share verses by text, social media or messaging apps, per the listing.",
                "Version 2.2.2 (2 Nov 2026), iOS 18.0 or later.",
                "The purchase list includes weekly, monthly, yearly and a $99.99 lifetime plan.",
            ],
            "limits": "the listing describes few features beyond the widget and sharing, it needs iOS 18.0, and the lifetime plan costs $99.99.",
        },
        {
            "name": "Bible Widget Verses: PrayTime", "id": 6758888164, "anchor": "praytime",
            "developer": "Diego Martinez White",
            "row": ["Home Screen widgets in several sizes and Lock Screen widgets", "Free; no in-app purchases listed", "Few ratings", "A streak tracker next to the widget"],
            "best_for": "a widget with quick actions and a streak tracker, and no purchases to decide on.",
            "facts": [
                "The listing says the widgets come in several sizes for the Home Screen and has dedicated Lock Screen widgets.",
                "Quick actions let you mark a verse as read or save it to favorites, per the listing.",
                "It lists a streak tracker, several Bible translations and shareable verse cards.",
                "Version 1.2 (5 Aug 2026), iOS 17.0 or later, rated for ages 9 and up.",
            ],
            "limits": "it has only about 100 ratings, so we show no rating, and the listing gives no detail on which translations are included.",
        },
        {
            "name": "Bible Videos: Audio & Prayer", "id": 6833978906, "anchor": "bible-videos", "ours": True,
            "developer": "Saga Ltd.",
            "row": ["Verse widget for the Home Screen and Lock Screen, with a play button for today's Daily Word", "Free; Premium $29.99 a year or $9.99 a week", "No ratings yet", "A widget that plays a spoken devotion"],
            "best_for": "a verse widget that also starts today's spoken devotion with one tap.",
            "facts": [
                "The listing says the verse widget for the Home Screen and Lock Screen has a play button for today's Daily Word, a short spoken devotion with a passage, a reflection and a prayer.",
                "The listing says Daily Prayer, the whole Bible and the widgets are free.",
                "Premium unlocks every video and every audio, including the Daily Word, per the listing. It costs $29.99 a year or $9.99 a week.",
                "You can also use Siri and Shortcuts or a Control Center button, per the listing. Version 1.0 (24 Nov 2026), iOS 17.0 or later.",
            ],
            "limits": "it was released on 24 Nov 2026 and has no ratings yet; it is in English only, and the listing does not name widget customization such as your own background photo.",
        },
    ],
    "who": [
        "<strong>You want the most customization:</strong> Bible Widgets: Verses &amp; Prayer, with your own photo and a choice of verses, prayers, quotes or affirmations.",
        "<strong>You want topics and large text on the Lock Screen:</strong> Bible Widget.",
        "<strong>You want a widget plus Bible study plans and prayer in one app:</strong> Bible Chat.",
        "<strong>You want a simple verse you can send to friends:</strong> Daily Bible Verse Widget.",
        "<strong>You want a streak tracker and no purchases:</strong> Bible Widget Verses: PrayTime.",
        "<strong>You want the widget to start a spoken devotion:</strong> Bible Videos: Audio &amp; Prayer.",
    ],
    "cases": [
        "A new verse each time you unlock your phone, on the Lock Screen (Bible Widget, Bible Widgets: Verses &amp; Prayer).",
        "A Home Screen widget on your own photo (Bible Widgets: Verses &amp; Prayer).",
        "A morning verse that you tap to hear a short devotion (Bible Videos: Audio &amp; Prayer).",
    ],
    "method": [
        "On 9 December 2026 we searched the US App Store for Bible verse widget apps and kept those whose own description names a Home Screen or Lock Screen widget, then looked up six with Apple's lookup data for name, seller, price, in-app purchases, rating, version, date and description.",
        "We did not install or test the apps, so we do not say how a widget looks or how often it changes: the widget details are what each listing says. Apps are ordered by rating, highest first, and by number of ratings when the rounded rating is the same; apps with no rating shown go last. We left out Bible by Life.Church and #Bible - Verse of the Day because their listings do not mention a widget.",
        "Prices are the in-app purchase range in each listing on that date. We do not compare features that a listing does not state.",
    ],
    "faq": [
        ("What is the best daily Bible verse widget app for iPhone?",
         "It depends on what you want on the widget. Bible Widgets: Verses & Prayer (4.9) lets you choose verses, prayers, quotes or affirmations on your own photo. Bible Widget (4.8) has Lock Screen widgets, one with larger text. Bible Chat (4.9) lists a verse widget inside a full Bible and prayer app. Daily Bible Verse Widget (4.8) is a simple verse widget with sharing."),
        ("Can I put a Bible verse on my iPhone Lock Screen?",
         "Yes. Bible Widget, Bible Widgets: Verses & Prayer, Daily Bible Verse Widget, Bible Chat, Bible Widget Verses: PrayTime and Bible Videos: Audio & Prayer all say in their listings that they have a widget for the Lock Screen."),
        ("Are Bible verse widget apps free?",
         "All six are free to download. Bible Widget Verses: PrayTime lists no in-app purchases. The others list purchases: Bible Widget from $4.99 to $29.99, Bible Widgets: Verses & Prayer from $14.99 to $59.99, Daily Bible Verse Widget from $2.99 to $99.99 and Bible Chat from $2.99 to $59.99. In Bible Videos: Audio & Prayer the widgets are free and Premium is for videos and audio."),
        ("Can I use my own photo as the widget background?",
         "Bible Widgets: Verses & Prayer says you can upload your own background photo or pick one from its gallery. Bible Widget says you can choose the background of its Home Screen widget."),
        ("Can a Bible widget play audio?",
         "In Bible Videos: Audio & Prayer the widget has a play button for today's Daily Word, a short spoken devotion. The Daily Word is part of Premium, per the listing. The other listings do not describe audio in the widget."),
    ],
    "sources": src("us"),
}

PAGES = [EN]
