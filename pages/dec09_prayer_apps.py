"""Best Christian prayer apps for iPhone. EN. Bible Videos (ours, on sale since 24 Nov 2026) is the last entry:
the list is ordered by rating and it has none yet.

Checked 2026-12-09 (UTC): iTunes lookup (US) for the six apps (name, seller, price, rating, version, date, minimum iOS,
in-app purchases and description). What each app does comes only from each listing's own text.
"""

DAY = "2026-12-09"
AS_OF = "Dec 9, 2026"


def src(cc="us"):
    return [
        ("Hallow: Prayer & Meditation (App Store)", f"https://apps.apple.com/{cc}/app/id1405323394"),
        ("Glorify: Devotional & Prayer (App Store)", f"https://apps.apple.com/{cc}/app/id1490587079"),
        ("Prayminder (App Store)", f"https://apps.apple.com/{cc}/app/id1309466339"),
        ("Pray.com: Bible & Daily Prayer (App Store)", f"https://apps.apple.com/{cc}/app/id1161035371"),
        ("Echo Prayer (App Store)", f"https://apps.apple.com/{cc}/app/id880759027"),
        ("Bible Videos: Audio & Prayer (App Store)", f"https://apps.apple.com/{cc}/app/id6833978906"),
    ]


EN = {
    "group": "prayer-apps", "lang": "en", "store": "us", "cover": None,
    "path": "best-christian-prayer-apps-iphone/",
    "ct": "rl-prayer-apps",
    "category": "Lifestyle",
    "published": DAY, "updated": DAY, "checked": DAY,
    "title": "Best Christian Prayer Apps for iPhone (2026)",
    "h1": "Best Christian prayer apps for iPhone (2026)",
    "description": "Six Christian prayer apps for iPhone compared: guided prayer, prayer lists, reminders and devotionals, what the subscription is for, the rating and who each one suits. Checked on the App Store on 9 December 2026.",
    "llms": "Compares six Christian prayer apps for iPhone (Hallow, Glorify, Prayminder, Pray.com, Echo Prayer and Bible Videos: Audio & Prayer) by type of prayer, reminders, what the listing says about subscriptions, rating and version. Checked on the App Store on Dec 9, 2026.",
    "answer": [
        "The best prayer app depends on how you pray. Hallow (4.9) offers audio-guided prayer and meditation sessions with a Catholic focus, including the Rosary. Glorify (4.9) pairs a daily devotional with prayer and meditation. Prayminder (4.9) is for people who want reminders to pray for their own list, and its listing says it is free, shows no ads and needs no account. Echo Prayer (4.8) keeps a prayer list that you can share with a group, and Pray.com (4.8) has prayer plans and bedtime Bible stories. We checked six apps on Dec 9, 2026.",
        "All six are free to download. Hallow, Glorify, Pray.com and Echo Prayer list subscriptions. In Bible Videos: Audio & Prayer, which is new and has no ratings yet, the daily prayer is free and the subscription is for videos and audio.",
    ],
    "columns": ["App", "Prayer style", "Price (US)", "Rating (US)", "Best for"],
    "table_note": "Price and rating are from the US App Store as of Dec 9, 2026. \"Free\" means free to download. The prayer style and what the subscription unlocks come from each app's own description. Ratings are rounded to one decimal.",
    "apps": [
        {
            "name": "Hallow: Prayer & Meditation", "id": 1405323394, "anchor": "hallow",
            "developer": "Hallow, Inc.",
            "row": ["Audio-guided prayer and meditation; Rosary, Lectio Divina, Divine Mercy Chaplet", "Free; $9.99 a month or $69.99 a year", "4.9", "Guided prayer with a Catholic focus"],
            "best_for": "guided audio prayer, especially the Rosary and other Catholic devotions.",
            "facts": [
                "The listing says it has more than 10,000 sessions on contemplative prayer, meditation, Catholic Bible readings and music.",
                "Daily prayer methods include Lectio Divina on the daily readings, the Rosary and the Divine Mercy Chaplet, per the listing.",
                "It lists Night Prayer, sleep Bible stories and seasonal challenges such as Lent and Advent.",
                "Version 13.15.3 (28 Nov 2026), iOS 16.4 or later.",
            ],
            "limits": "its content leans Catholic, and the purchase list shows subscriptions only ($9.99 a month, $69.99 a year).",
        },
        {
            "name": "Glorify: Devotional & Prayer", "id": 1490587079, "anchor": "glorify",
            "developer": "TUPOE LTD",
            "row": ["Daily devotional, prayer and guided Christian meditation", "Free; Plus from $4.99 to $69.99", "4.9", "A daily quiet-time routine"],
            "best_for": "a daily quiet time that starts with a quote, a Bible passage and a devotional, then prayer.",
            "facts": [
                "The listing describes a routine of an inspiring quote, a Bible passage and a devotional, then a Daily Walk with God, a virtual walk meditating on the Word.",
                "It lists guided Christian meditation, sleep and calming meditations and Bible courses.",
                "You can share prayer requests and discuss devotionals with others, per the listing.",
                "Version 2.190.1 (7 Dec 2026), iOS 17.0 or later.",
            ],
            "limits": "it is a subscription app with many plan prices ($4.99 to $69.99 in the purchase list), so check the payment sheet.",
        },
        {
            "name": "Prayminder", "id": 1309466339, "anchor": "prayminder",
            "developer": "Prayminder AB",
            "row": ["A prayer list with reminders through the day", "Free; no in-app purchases listed", "4.9", "Reminders to pray, with no account"],
            "best_for": "turning prayer into a habit with reminders for your own prayers and verses.",
            "facts": [
                "The listing says you add prayers, Scripture or any words and the app brings them back with gentle reminders across your day.",
                "You can organize prayers in groups such as family, church or work and attach Bible verses, per the listing.",
                "It shows a simple record of how your prayer rhythm is growing, and the Bible text comes through YouVersion.",
                "The listing says it is free, shows no ads and works without an account. Version 1.5.3 (24 Nov 2026), iOS 17.0 or later.",
            ],
            "limits": "the listing describes no guided or audio prayer, so it suits people who already know what they want to pray for.",
        },
        {
            "name": "Pray.com: Bible & Daily Prayer", "id": 1161035371, "anchor": "pray-com",
            "developer": "Pray, Inc.",
            "row": ["Prayer plans, daily and nightly prayers, Bedtime Bible Stories", "Free; purchases from $1.99 to $109.99", "4.8", "Prayer plans and bedtime stories"],
            "best_for": "prayer plans and audio at bedtime.",
            "facts": [
                "The listing describes prayer plans with new daily and nightly prayers meant to build a prayer habit.",
                "It lists Bedtime Bible Stories, guided Christian meditation and more than 250 audio Bible stories.",
                "The purchase list includes a Premium subscription, a no-ads option and several Pray Bible Experience purchases.",
                "Version 2.160.4 (7 Dec 2026), iOS 16.0 or later.",
            ],
            "limits": "the purchase list has seven items from $1.99 to $109.99, and the listing does not explain which content each unlocks.",
        },
        {
            "name": "Echo Prayer", "id": 880759027, "anchor": "echo-prayer",
            "developer": "The Parable Group, Inc.",
            "row": ["A prayer list you can share, with reminders", "Free; Echo Plus+ from $2.99 to $14.99", "4.8", "Prayer lists and groups"],
            "best_for": "keeping a list of prayers, marking them answered and sharing requests with a small group.",
            "facts": [
                "The listing says you can keep as many prayers as you want, categorize them and mark them as answered.",
                "You can share prayer requests with individuals or groups, per the listing.",
                "Push notifications or emails can remind you to pray for your own, shared or group prayers.",
                "Version 3.6.9 (30 Oct 2026), iOS 13.0 or later.",
            ],
            "limits": "it is a list and reminder app: the listing describes no guided or audio prayer, and it sells an Echo Plus+ upgrade.",
        },
        {
            "name": "Bible Videos: Audio & Prayer", "id": 6833978906, "anchor": "bible-videos", "ours": True,
            "developer": "Saga Ltd.",
            "row": ["A daily verse, reflection and prayer; hold to say Amen; prayer calendar", "Free; Premium $29.99 a year or $9.99 a week", "No ratings yet", "A short daily prayer you finish with Amen"],
            "best_for": "a short daily prayer with a verse and a reflection, and a calendar of the days you prayed.",
            "facts": [
                "Each day has a verse, a short reflection and a prayer. When you finish, you hold to say Amen, and the days you prayed show on your calendar, per the listing.",
                "The Daily Word is a short spoken devotion every morning with a passage, a reflection and a prayer, read aloud; a notification tells you when it is ready.",
                "The listing says Daily Prayer and the whole Bible are free. Premium unlocks every video and audio, including the Daily Word, at $29.99 a year or $9.99 a week.",
                "It also lists 8 guided Christian meditations, one for each feeling. Version 1.0 (24 Nov 2026), iOS 17.0 or later.",
            ],
            "limits": "it was released on 24 Nov 2026 and has no ratings yet; it is in English only, and its listing mentions no prayer list and no group sharing.",
        },
    ],
    "who": [
        "<strong>You want guided audio prayer, and the Rosary:</strong> Hallow.",
        "<strong>You want a daily devotional plus prayer:</strong> Glorify.",
        "<strong>You want reminders to pray, free, with no account:</strong> Prayminder.",
        "<strong>You want prayer plans and bedtime stories:</strong> Pray.com.",
        "<strong>You want a prayer list shared with a group:</strong> Echo Prayer.",
        "<strong>You want a short daily prayer with a prayer calendar:</strong> Bible Videos: Audio &amp; Prayer.",
    ],
    "cases": [
        "Praying through a list of family, church and work requests with reminders (Prayminder, Echo Prayer).",
        "A small group that prays for each other during the week (Echo Prayer).",
        "Guided prayer on a commute, with the Rosary or Lectio Divina (Hallow).",
        "A daily verse and prayer in a few minutes, with a record of the days you prayed (Bible Videos: Audio &amp; Prayer).",
    ],
    "method": [
        "On 9 December 2026 we searched the US App Store for Christian prayer apps, kept apps whose own description is mainly about prayer and that were updated in 2026, and looked up six with Apple's lookup data for name, seller, price, in-app purchases, rating, version, date and description.",
        "We did not install or test the apps. What each one does is what its listing says. Apps are ordered by rating, highest first, and by number of ratings when the rounded rating is the same; the one with no ratings yet goes last. We left out other well-known apps such as Abide to keep the list to six.",
        "Prices are the in-app purchase range in each listing on that date. We do not compare features that a listing does not state.",
    ],
    "faq": [
        ("What is the best Christian prayer app for iPhone?",
         "It depends on how you pray. Hallow (4.9) has audio-guided prayer with a Catholic focus. Glorify (4.9) pairs a daily devotional with prayer. Prayminder (4.9) sends reminders to pray for your own list. Pray.com (4.8) has prayer plans and bedtime stories, and Echo Prayer (4.8) keeps a prayer list you can share with a group."),
        ("Is there a free prayer app for iPhone?",
         "Prayminder's listing says it is free, shows no ads and works without an account, and it lists no in-app purchases. The other five are free to download and list purchases or, in Bible Videos: Audio & Prayer, a Premium plan for videos and audio; its daily prayer is free."),
        ("Which prayer app has guided audio prayers?",
         "Hallow lists more than 10,000 audio-guided sessions. Pray.com lists daily and nightly prayers and guided Christian meditation, and Glorify lists guided Christian meditation. Bible Videos: Audio & Prayer lists a spoken Daily Word and 8 guided meditations; its audio is part of Premium."),
        ("Which prayer app can I use to remind myself to pray?",
         "Prayminder is built around reminders: you add prayers or verses and it brings them back through the day. Echo Prayer can send push notifications or emails to remind you to pray for your list. Bible Videos: Audio & Prayer sends a notification when the Daily Word is ready."),
        ("Can I pray with a group in an app?",
         "Echo Prayer lets you share prayer requests with individuals or groups. Glorify lists a place to share prayer requests and discuss devotionals."),
    ],
    "sources": src("us"),
}

PAGES = [EN]
