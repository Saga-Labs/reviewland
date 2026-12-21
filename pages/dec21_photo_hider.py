"""Best photo hider apps for iPhone. EN. Photo Vault - Private Gallery (ours, Saga Ltd.) is placed by place_ours().

Search term: "photo hider" (App Store search hints, US, 21 Dec 2026: "photo hider", "calculator photo hider",
"free photo hider"). Checked 2026-12-21 (UTC): iTunes search and lookup (US) for the six apps (name, seller, price,
rating, version, date, minimum iOS, seller URL and description). What each app does comes only from each listing's own text.
"""

DAY = "2026-12-21"


def src(cc="us"):
    return [
        ("Converter: Hidden Photo Vault (official site)", "https://www.safespace.is"),
        ("Private Photo Vault - Pic Safe (official site)", "https://privatephotovault.com"),
        ("Secret Photo Vault: Keepsafe (official site)", "https://www.getkeepsafe.com"),
        ("Hide Photos Video - Hide it Pro (official site)", "https://hideitpro.com/"),
        ("Calculator# Hide Photos Videos (official site)", "https://www.newsoftwares.net/ns-vault/"),
        ("Photo Vault - Private Gallery (App Store)", f"https://apps.apple.com/{cc}/app/id1532670722"),
    ]


EN = {
    "group": "photo-hider", "lang": "en", "store": "us", "cover": None,
    "path": "best-photo-hider-apps-iphone/",
    "ct": "rl-photo-hider",
    "category": "Utilities",
    "link_label": "Official site",
    "published": DAY, "updated": DAY, "checked": DAY,
    "title": "Best Photo Hider Apps for iPhone (December 2026)",
    "h1": "Best photo hider apps for iPhone (December 2026)",
    "description": "Six iPhone photo hider apps compared by what each listing says about locks, disguises, backup, price and ratings. Checked on the App Store on 21 December 2026.",
    "llms": "Compares six iPhone photo hider apps (Converter: Hidden Photo Vault, Private Photo Vault, Keepsafe, Hide it Pro, Calculator# and Photo Vault - Private Gallery) by what each listing says about locks, disguises, backup, price, rating and version. Checked on the US App Store on 21 December 2026.",
    "answer": [
        "Private Photo Vault - Pic Safe has by far the most ratings of the six, about 1,022,000 at 4.8, and Keepsafe follows with about 388,000 at 4.7. Converter: Hidden Photo Vault has the highest rating, 4.9 over about 3,650, and disguises itself as a currency converter, while Calculator# Hide Photos Videos disguises itself as a calculator.",
        "If you want a hider that skips the camera roll with its own private camera, needs no account and keeps an iCloud copy optional, Photo Vault - Private Gallery lists exactly that. Every figure below is from each app's own US App Store listing on 21 December 2026.",
    ],
    "columns": ["App", "How the hider is opened or disguised", "Price (US)", "Rating (US)", "Best for"],
    "table_note": "Price and rating are from the US App Store as of Dec 21, 2026. \"Free\" means free to download; plan prices are shown only where the listing text states them. What each app does comes from each app's own description. Ratings are rounded to one decimal.",
    "apps": [
        {
            "name": "Converter: Hidden Photo Vault", "id": 1536734125, "anchor": "converter-hidden-photo-vault",
            "developer": "Dmitry Petrov", "url": "https://www.safespace.is",
            "row": ["Password; the app presents itself as a currency converter", "Free to download; the text says you buy it once, price not in the listing", "4.9 (3,654 ratings)", "A disguised vault that keeps encrypted files in your own iCloud"],
            "best_for": "hiding photos in an app that looks like a currency converter.",
            "facts": [
                "The listing asks \"Private photos in a currency converter?\" and says files are encrypted, stored locally and in iCloud, and reachable only with a password.",
                "It says no subscription is needed and that you purchase the app once. It also mentions IDs and bank cards as things you can store.",
                "Version 3.0.7 (2 Dec 2025), iOS 18.2 or later, rated 4+.",
            ],
            "limits": "it needs iOS 18.2 or later, and the listing gives no price or feature list beyond encryption and iCloud.",
        },
        {
            "name": "Private Photo Vault - Pic Safe", "id": 417571834, "anchor": "private-photo-vault",
            "developer": "Legendary Software Labs LLC", "url": "https://privatephotovault.com",
            "row": ["Passcode, pattern lock or PIN; decoy password; face-down lock", "Free; plan prices not in the listing", "4.8 (1,021,982 ratings)", "The most-rated hider, with a break-in report and a private browser"],
            "best_for": "the app with the most ratings and a break-in report with photo and GPS.",
            "facts": [
                "The listing says Private Photo Vault keeps photos and videos behind a password-protected app entry, with a PIN or pattern lock, password-protected albums, a decoy password and a face-down lock.",
                "It lists a break-in report with photo and GPS, a private web browser that can download photos into the app, import and export from the Photos app, and slideshows.",
                "It lists an encrypted Cloud Vault backup that needs a Cloud Vault password. Version 30.3 (15 Dec 2026), iOS 15.0 or later, rated 17+.",
            ],
            "limits": "it is rated 17+ and the listing does not state plan prices.",
        },
        {
            "name": "Secret Photo Vault: Keepsafe", "id": 510873505, "anchor": "keepsafe",
            "developer": "KeepSafe Software, Inc", "url": "https://www.getkeepsafe.com",
            "row": ["PIN pad, Touch ID and encryption; album PINs in Premium", "Free; Premium, price not in the listing", "4.7 (388,333 ratings)", "A long-running vault with backup and sync across devices"],
            "best_for": "a widely used vault that syncs and backs up your hidden photos.",
            "facts": [
                "The listing says Keepsafe locks photos and videos with PIN protection, Touch ID and encryption, and lists custom albums, an integrated camera and slideshow viewing.",
                "It lists photo backup, sync across Keepsafe installations on any platform and Safe Send for sharing pictures for a limited time.",
                "Premium is listed with Album Lock (a separate PIN per album), a private cloud of up to 10,000 items and Space Saver. Version 13.37.3 (18 Dec 2026), iOS 17.0 or later, rated 4+.",
            ],
            "limits": "album PINs and the private cloud are Premium features, and the listing does not state the price.",
        },
        {
            "name": "Hide Photos Video - Hide it Pro", "id": 523488488, "anchor": "hide-it-pro",
            "developer": "Anuj Tenani", "url": "https://hideitpro.com/",
            "row": ["Lock screen; disguise screen that looks like a crash", "Free; optional monthly cloud storage subscription, price not in the listing", "4.7 (24,864 ratings)", "Albums with a crash-screen disguise"],
            "best_for": "hiding photos and videos behind a lock with a crash-screen disguise.",
            "facts": [
                "The listing says the app hides photos and videos behind a lock screen, with multiple albums, GIF support and an in-app photo and video viewer.",
                "It lists a disguise screen that makes the app look as if it crashed, an escape unlock code that makes the app look empty, automatic locking on exit and one-tap USB export.",
                "An optional monthly subscription upgrades cloud storage. Version 6.3.0 (11 Jan 2026), iOS 15.6 or later, rated 4+.",
            ],
            "limits": "its last update was 11 January 2026, and the cloud storage price is not in the listing.",
        },
        {
            "name": "Photo Vault - Private Gallery", "id": 1532670722, "anchor": "photo-vault", "ours": True,
            "developer": "Saga Ltd.",
            "row": ["Face ID, Touch ID or passcode; a separate password for each album", "Premium billed yearly; the listing says one item can be saved to try it", "4.5 (11 ratings)", "A hider with a private camera, no account and an optional iCloud copy"],
            "best_for": "a private camera, no account and an optional iCloud copy.",
            "facts": [
                "The listing says a passcode or Face ID opens the gallery, no sign-up is required, and you can touch and hold an album to set its password.",
                "It lists a discreet Home Screen icon, Flip to Hide when the phone faces down, and a private camera that saves a photo straight to the vault without adding it to Photos.",
                "After importing, you choose whether to keep the originals in Photos or ask iOS to delete them. Deleted items can be recovered for 30 days from Recently Deleted.",
                "The vault is excluded from regular device backups. You can export an encrypted backup file protected by a password, and Premium adds an encrypted copy in your own iCloud.",
                "Premium includes unlimited items, a decoy vault with a second code and optional iCloud backup; the listing says you can save one photo or video to try the vault. Version 1.4.9 (16 Dec 2026), iOS 17.0 or later, rated 4+.",
            ],
            "limits": "it is new, with only 11 ratings, and unlimited items need the yearly Premium plan.",
        },
        {
            "name": "Calculator# Hide Photos Videos", "id": 1165276801, "anchor": "calculator-hide-photos",
            "developer": "Salman Ashraf", "url": "https://www.newsoftwares.net/ns-vault/",
            "row": ["Works as a calculator; PIN, password, pattern, Touch ID or Face ID", "Free; plan prices not in the listing", "4.4 (28,994 ratings)", "A calculator disguise that also locks documents, notes and contacts"],
            "best_for": "a hider that looks like a calculator and also stores documents and notes.",
            "facts": [
                "The listing says it looks like a calculator but secretly hides photos, videos, documents, passwords, notes, contacts and to-dos.",
                "It lists a panic switch, a disguise mode, hack monitoring, Wi-Fi transfer from a computer, a built-in browser and backup to iCloud, Dropbox, Google Drive and OneDrive.",
                "Version 3.4.13 (30 Oct 2026), iOS 15.0 or later, rated 17+.",
            ],
            "limits": "it is rated 17+, has the lowest rating of the six at 4.4, and the listing does not state plan prices.",
        },
    ],
    "who": [
        "<strong>You want the app most people use:</strong> Private Photo Vault - Pic Safe.",
        "<strong>You want a hider that does not look like one:</strong> Converter: Hidden Photo Vault (a currency converter) or Calculator# Hide Photos Videos (a calculator).",
        "<strong>You want backup and sync across devices:</strong> Keepsafe.",
        "<strong>You want a crash-screen disguise:</strong> Hide it Pro.",
        "<strong>You want no account and a camera that skips the camera roll:</strong> Photo Vault - Private Gallery.",
    ],
    "cases": [
        "Hiding photos behind a passcode, PIN, Face ID or Touch ID (all six).",
        "Disguising the hider as another app (Converter, Calculator#, Hide it Pro).",
        "Keeping a backup in case you lose the phone (Private Photo Vault, Keepsafe, Hide it Pro, Calculator#, Converter, Photo Vault - Private Gallery).",
        "Shooting a photo straight into the hider without it touching the camera roll (Keepsafe, Hide it Pro, Photo Vault - Private Gallery).",
    ],
    "method": [
        "On 21 December 2026 we searched the US App Store for the phrase the App Store suggests for \"photo hider\", kept apps whose own description says they hide photos and videos on the iPhone, and looked up six with Apple's lookup data (name, seller, price, rating, version, date, minimum iOS, seller URL and description).",
        "We did not install or test the apps. What each one does is what its listing says. Apps are ordered by rating, highest first.",
        "Prices are only what a listing's text states. Security strength is not compared, because a listing cannot prove it.",
    ],
    "faq": [
        ("What is a photo hider app?",
         "A photo hider app keeps photos and videos in a separate, locked space, so they are not in your camera roll when someone scrolls through it. The six apps here open with a passcode, PIN, Face ID or Touch ID, and some add a disguised look, a decoy password or a cloud backup."),
        ("What is the best photo hider app for iPhone?",
         "Private Photo Vault - Pic Safe has the most ratings, about 1,022,000 at 4.8, and Keepsafe has 4.7 over about 388,000. Converter: Hidden Photo Vault has the highest rating, 4.9 over about 3,650. Photo Vault - Private Gallery has a 4.5 rating from 11 ratings, so it is too new to rank by stars."),
        ("Can a photo hider look like another app?",
         "Yes. Calculator# Hide Photos Videos looks like a calculator, Converter: Hidden Photo Vault presents itself as a currency converter, and Hide it Pro uses a disguise screen that looks like the app crashed."),
        ("Are photo hider apps free?",
         "Private Photo Vault, Keepsafe, Hide it Pro, Calculator# and Converter are listed as free to download. Keepsafe, Hide it Pro and Calculator# list paid plans or storage, Converter's text says you buy it once, and Photo Vault - Private Gallery bills Premium yearly. The listings do not give prices, so check the payment sheet in each app before you pay."),
        ("What happens to my hidden photos if I lose my iPhone?",
         "It depends on the app. Private Photo Vault and Keepsafe list an encrypted cloud backup, Converter keeps encrypted files in iCloud, and Photo Vault - Private Gallery lists an encrypted backup file you export yourself. Set up the backup before you need it."),
    ],
    "sources": src("us"),
}

PAGES = [EN]
