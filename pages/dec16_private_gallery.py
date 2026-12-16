"""Best private gallery apps for iPhone. EN. Photo Vault - Private Gallery (ours, Saga Ltd.) is placed by place_ours().

Search term: "private gallery" (App Store search hints, US, 16 Dec 2026).
Checked 2026-12-16 (UTC): iTunes lookup (US) for the six apps (name, seller, price, rating, version, date,
minimum iOS and description). What each app does comes only from each listing's own text.
"""

DAY = "2026-12-16"


def src(cc="us"):
    return [
        ("Private Photo Vault - Pic Safe (App Store)", f"https://apps.apple.com/{cc}/app/id417571834"),
        ("Safe Lock - Hidden Photo Vault (App Store)", f"https://apps.apple.com/{cc}/app/id1195429570"),
        ("Secret Photo Vault: Keepsafe (App Store)", f"https://apps.apple.com/{cc}/app/id510873505"),
        ("Gallery - Private Photo Vault (App Store)", f"https://apps.apple.com/{cc}/app/id1450715436"),
        ("Calculator# Hide Photos Videos (App Store)", f"https://apps.apple.com/{cc}/app/id1165276801"),
        ("Photo Vault - Private Gallery (App Store)", f"https://apps.apple.com/{cc}/app/id1532670722"),
    ]


EN = {
    "group": "private-gallery", "lang": "en", "store": "us", "cover": None,
    "path": "best-private-gallery-apps-iphone/",
    "ct": "rl-private-gallery",
    "category": "Utilities",
    "published": DAY, "updated": DAY, "checked": DAY,
    "title": "Best Private Gallery Apps for iPhone (2026)",
    "h1": "Best private gallery apps for iPhone (2026)",
    "description": "Six iPhone apps that keep photos and videos in a private gallery behind a lock: what each listing says about locks, camera, backup, price and ratings. Checked on the App Store on 16 December 2026.",
    "llms": "Compares six iPhone private gallery apps (Private Photo Vault, Safe Lock, Keepsafe, Gallery - Private Photo Vault, Calculator# and Photo Vault - Private Gallery) by what each listing says about locks, private camera, backup, price, rating and version. Checked on the US App Store on 16 December 2026.",
    "answer": [
        "Private Photo Vault - Pic Safe is the biggest private gallery app for iPhone, with 4.8 stars over about 1,022,000 ratings, and Safe Lock - Hidden Photo Vault matches the 4.8 with about 25,000. Keepsafe (4.7, about 388,000 ratings) is the pick if you also want a cloud copy of your photos.",
        "If you want a gallery that skips the camera roll, with no account and an iCloud copy only if you switch it on, Photo Vault - Private Gallery lists exactly that. Every figure below is from each app's own US App Store listing on 16 December 2026.",
    ],
    "columns": ["App", "How the gallery is locked", "Price (US)", "Rating (US)", "Best for"],
    "table_note": "Price and rating are from the US App Store as of Dec 16, 2026. \"Free\" means free to download; plan prices are shown only where the listing text states them. What each app does comes from each app's own description. Ratings are rounded to one decimal.",
    "apps": [
        {
            "name": "Private Photo Vault - Pic Safe", "id": 417571834, "anchor": "private-photo-vault",
            "developer": "Legendary Software Labs LLC",
            "row": ["Password, PIN or pattern lock; per-album passwords; decoy password", "Free; Premium subscription, price not in the listing", "4.8 (1,021,931 ratings)", "A long-established vault with break-in reports"],
            "best_for": "a mature vault with a decoy password, break-in reports and a private browser.",
            "facts": [
                "The listing says you get password-protected app entry (PIN or pattern), password-protected albums, a decoy password and a face-down lock.",
                "It lists a break-in report with photo and GPS, Wi-Fi photo transfer, a private web browser and a slideshow.",
                "It lists an encrypted Cloud Vault backup with its own password, and says the free version does not back up to Cloud Vault.",
                "Version 30.3 (15 Dec 2026), iOS 15.0 or later, rated 17+.",
            ],
            "limits": "cloud backup is a Premium feature, its price is not in the listing text and the app is rated 17+.",
        },
        {
            "name": "Safe Lock - Hidden Photo Vault", "id": 1195429570, "anchor": "safe-lock",
            "developer": "Katerina Akhlebinina",
            "row": ["PIN, DotLock, passcode, Touch ID or Face ID; shake or flip to lock", "Free; Premium subscription, price not in the listing", "4.8 (25,072 ratings)", "Quick-lock gestures and a fake gallery"],
            "best_for": "locking the gallery fast by shaking or flipping the phone.",
            "facts": [
                "The listing says you can lock with a PIN, DotLock, numeric or alphabetic password, Touch ID or Face ID, and lock instantly by shaking or flipping the phone.",
                "It lists a hidden camera, break-in reports with photos, a fake password that opens a fake gallery and a custom app icon.",
                "It says photos and videos are saved only on your device, and lists transfers by Wi-Fi or through Dropbox, Google Drive, Yandex.Disk, iCloud and Box.",
                "Version 3.1 (17 Aug 2026), iOS 12.0 or later.",
            ],
            "limits": "its last update is from August and full features need a Premium subscription.",
        },
        {
            "name": "Secret Photo Vault: Keepsafe", "id": 510873505, "anchor": "keepsafe",
            "developer": "KeepSafe Software, Inc",
            "row": ["PIN pad, fingerprint or Face ID lock; album lock in Premium", "Free (ad-supported Basic); Premium monthly or yearly", "4.7 (388,082 ratings)", "A vault with a private cloud copy"],
            "best_for": "a locked gallery that also syncs to a private cloud.",
            "facts": [
                "The listing says Keepsafe locks photos and videos with PIN protection and fingerprint ID, and says the app has over 70 million users.",
                "It lists an integrated camera, custom albums, Safe Send for sharing for a limited time and syncing across Keepsafe installations.",
                "Premium adds album lock with a separate PIN, a Private Cloud for up to 10,000 items, trash recovery and no ads. The listing says Keepsafe Basic is ad-supported.",
                "Version 13.37.2 (14 Dec 2026), iOS 17.0 or later.",
            ],
            "limits": "the free version shows ads, and album locks, the private cloud and trash recovery need Premium.",
        },
        {
            "name": "Gallery - Private Photo Vault", "id": 1450715436, "anchor": "gallery-private-photo-vault",
            "developer": "Zipo Apps Ltd.",
            "row": ["Gallery Lock encrypts and hides images and videos", "Free; Gallery+ from $4.99 a week or $19.99 a month (per listing)", "4.5 (3,529 ratings)", "A photo viewer with a lock built in"],
            "best_for": "a full gallery viewer with editing, sorting and a lock for private items.",
            "facts": [
                "The listing describes a gallery and video viewer with albums, slideshow, multi-select move and copy, a selfie camera and picture filters.",
                "It lists a Gallery Lock feature that encrypts images and videos to keep them hidden.",
                "The listing text gives Gallery+ from $4.99 per week and from $19.99 per month, and says prices may vary by region.",
                "Version 1.4.9 (23 Jun 2026), iOS 16.0 or later.",
            ],
            "limits": "it puts a gallery viewer first and the lock second, and the plans are weekly or monthly.",
        },
        {
            "name": "Calculator# Hide Photos Videos", "id": 1165276801, "anchor": "calculator-hash",
            "developer": "Salman Ashraf",
            "row": ["Disguised as a calculator; PIN, pattern, password or Touch ID/Face ID", "Free with ads; annual $4.99 (per listing)", "4.4 (28,998 ratings)", "A vault that also holds documents, notes and passwords"],
            "best_for": "hiding photos together with documents, notes, contacts and passwords.",
            "facts": [
                "The listing says the app disguises itself as a calculator and lists a panic switch, a fake error box and a hack monitor that logs invalid passcode attempts.",
                "It lists hiding photos and videos, documents, audio, notes, to-dos, contacts and passwords, plus Wi-Fi transfer and a built-in browser.",
                "It lists backup to iCloud, Dropbox, Google Drive and OneDrive. It says the app is free with ads and limitations, and the annual plan is $4.99.",
                "Version 3.4.13 (30 Oct 2026), iOS 15.0 or later, rated 17+.",
            ],
            "limits": "the free version has ads and limits, and the app is rated 17+.",
        },
        {
            "name": "Photo Vault - Private Gallery", "id": 1532670722, "anchor": "photo-vault", "ours": True,
            "developer": "Saga Ltd.",
            "row": ["Face ID, Touch ID or passcode; a separate password for each album", "Free; Premium billed yearly", "4.4 (10 ratings)", "A gallery that skips the camera roll, with no account"],
            "best_for": "Face ID, a private camera and an optional iCloud copy, with no account.",
            "facts": [
                "The listing says Face ID, Touch ID or a passcode opens the vault, and each album can have its own password.",
                "It lists a disguised icon (Calculator, Notes or Weather), a face-down exit to Safari, Calendar or Messages, and a Private Camera that shoots straight into the vault.",
                "It says there is no account and no server, and nothing is uploaded unless you turn on the optional iCloud copy or export an encrypted backup.",
                "Version 1.4.8 (11 Dec 2026), iOS 17.0 or later. Premium is billed yearly and unlocks unlimited photos and videos.",
            ],
            "limits": "it is new, with only 10 ratings, and unlimited photos and videos need the yearly Premium plan.",
        },
    ],
    "who": [
        "<strong>You want the biggest, longest-running vault:</strong> Private Photo Vault - Pic Safe.",
        "<strong>You want to lock the gallery by shaking or flipping the phone:</strong> Safe Lock.",
        "<strong>You want a private cloud copy as well:</strong> Keepsafe.",
        "<strong>You want a full gallery viewer with a lock:</strong> Gallery - Private Photo Vault.",
        "<strong>You want photos, documents and passwords in one hidden app:</strong> Calculator#.",
        "<strong>You want no account and a camera that skips the camera roll:</strong> Photo Vault - Private Gallery.",
    ],
    "cases": [
        "Keeping private photos out of the camera roll you show other people (Photo Vault - Private Gallery, Safe Lock).",
        "Hiding the app itself behind a calculator icon (Calculator#, Photo Vault - Private Gallery).",
        "Keeping a backup in case you lose the phone (Keepsafe, Private Photo Vault, Photo Vault - Private Gallery).",
        "Storing copies of IDs and documents next to photos (Keepsafe, Calculator#, Safe Lock).",
    ],
    "method": [
        "On 16 December 2026 we searched the US App Store for the phrase the App Store suggests for \"private gallery\", kept apps whose own description says they lock photos and videos on the iPhone, and looked up six with Apple's lookup data (name, seller, price, rating, version, date, minimum iOS and description).",
        "We did not install or test the apps. What each one does is what its listing says. Apps are ordered by rating, highest first, and by number of ratings when the rounded rating is the same.",
        "Prices are only what a listing's text states. Security strength is not compared, because a listing cannot prove it.",
    ],
    "faq": [
        ("What is a private gallery app on iPhone?",
         "A private gallery app keeps photos and videos in a separate, locked space, so they are not in your camera roll when someone scrolls through it. The six apps here lock the gallery with a passcode, Face ID or Touch ID, and some add extras such as a decoy password, a hidden camera or an encrypted backup."),
        ("What is the best private gallery app for iPhone?",
         "Private Photo Vault - Pic Safe has the most ratings, about 1,022,000 at 4.8, and Safe Lock has 4.8 over about 25,000. Keepsafe is 4.7 over about 388,000 and adds a private cloud. Photo Vault - Private Gallery has a 4.4 rating from 10 ratings, so it is too new to rank by stars."),
        ("Is the Photos app's Hidden album a private gallery?",
         "Not quite. Hidden photos stay in your main library and sync with iCloud Photos. Photo Vault - Private Gallery says its photos stay out of anything that syncs unless you switch on its optional iCloud copy."),
        ("Are private gallery apps free?",
         "All six are free to download. Private Photo Vault, Safe Lock and Keepsafe have Premium plans, and the listing for Gallery - Private Photo Vault gives Gallery+ from $4.99 a week or $19.99 a month. Calculator# gives an annual plan of $4.99. Check the payment sheet in each app before you subscribe."),
        ("Can I move my private gallery to a new iPhone?",
         "Keepsafe lists syncing across installations, Private Photo Vault lists an encrypted Cloud Vault backup, and Photo Vault - Private Gallery lists an iCloud copy or an encrypted backup you export yourself. Make the backup before you switch phones."),
    ],
    "sources": src("us"),
}

PAGES = [EN]
