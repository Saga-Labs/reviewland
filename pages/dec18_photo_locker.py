"""Best photo locker apps for iPhone. EN. Photo Vault - Private Gallery (ours, Saga Ltd.) is placed by place_ours().

Search term: "photo locker" (App Store search hints, US, 18 Dec 2026).
Checked 2026-12-18 (UTC): iTunes lookup (US) for the six apps (name, seller, price, rating, version, date,
minimum iOS, seller URL and description). What each app does comes only from each listing's own text.
"""

DAY = "2026-12-18"


def src(cc="us"):
    return [
        ("PV - Secret Photo Album (official site)", "https://photovault.cn"),
        ("Hide Photos Video - Hide it Pro (official site)", "https://hideitpro.com/"),
        ("Calculator Lock - Secure Vault (developer site)", "https://zipoapps.com/iosprivacy"),
        ("Gallery Lock - Photos Vault (official site)", "https://zipoapps.com/gallerylockios/"),
        ("Locker: Hide Pictures & Videos (App Store)", f"https://apps.apple.com/{cc}/app/id1254051789"),
        ("Photo Vault - Private Gallery (App Store)", f"https://apps.apple.com/{cc}/app/id1532670722"),
    ]


EN = {
    "group": "photo-locker", "lang": "en", "store": "us", "cover": None,
    "path": "best-photo-locker-apps-iphone/",
    "ct": "rl-photo-locker",
    "category": "Utilities",
    "link_label": "Official site",
    "published": DAY, "updated": DAY, "checked": DAY,
    "title": "Best Photo Locker Apps for iPhone (2026)",
    "h1": "Best photo locker apps for iPhone (2026)",
    "description": "Six iPhone photo locker apps compared by what each listing says about locks, disguised icons, backup, price and ratings. Checked on the App Store on 18 December 2026.",
    "llms": "Compares six iPhone photo locker apps (PV - Secret Photo Album, Hide it Pro, Calculator Lock, Gallery Lock, Locker and Photo Vault - Private Gallery) by what each listing says about locks, disguised icons, backup, price, rating and version. Checked on the US App Store on 18 December 2026.",
    "answer": [
        "PV - Secret Photo Album has the most ratings of the six, about 30,300 at 4.7, and Hide it Pro matches the 4.7 with about 24,900. Locker: Hide Pictures & Videos has about 23,500 at 4.4 and also stores notes and files.",
        "If you want a locker that skips the camera roll, needs no account and keeps an iCloud copy optional, Photo Vault - Private Gallery lists exactly that. Every figure below is from each app's own US App Store listing on 18 December 2026.",
    ],
    "columns": ["App", "How the locker is opened", "Price (US)", "Rating (US)", "Best for"],
    "table_note": "Price and rating are from the US App Store as of Dec 18, 2026. \"Free\" means free to download; plan prices are shown only where the listing text states them. What each app does comes from each app's own description. Ratings are rounded to one decimal.",
    "apps": [
        {
            "name": "PV - Secret Photo Album", "id": 867586326, "anchor": "pv-secret-photo-album",
            "developer": "Haibin Jiao", "url": "https://photovault.cn",
            "row": ["Passcode, Touch ID or Face ID; fake password", "Free; ad-free and cloud sync are paid, prices not in the listing", "4.7 (30,341 ratings)", "A long-running locker with a fake password and in-app cloud"],
            "best_for": "a locker with a fake password, tags, notes and an in-app photo editor.",
            "facts": [
                "The listing says PV protects photos and videos with a passcode, fingerprint Touch ID and data encryption, and lists Face ID and a fake password.",
                "It lists a trash folder, slideshow, custom album covers, a custom app icon, tags, notes and search, audio files and a photo editor.",
                "It lists an Emergency Switch that jumps to another app when the phone faces down, and Nearby Drop to transfer photos between phones.",
                "Ad-free use, cloud sync and third-party cloud backup are listed as paid features. Version 7.7.15 (6 Dec 2026), iOS 17.0 or later.",
            ],
            "limits": "the free version has ads, and cloud sync and backup are paid features with prices not in the listing.",
        },
        {
            "name": "Hide Photos Video - Hide it Pro", "id": 523488488, "anchor": "hide-it-pro",
            "developer": "Anuj Tenani", "url": "https://hideitpro.com/",
            "row": ["Lock screen; disguise screen that looks like a crash", "Free; optional monthly cloud storage subscription, price not in the listing", "4.7 (24,861 ratings)", "Albums with a crash-screen disguise"],
            "best_for": "hiding photos and videos behind a lock with a disguise screen.",
            "facts": [
                "The listing says the app hides photos and videos behind a lock screen and supports multiple albums and GIF files.",
                "It lists a disguise screen that makes the app look as if it crashed, an escape unlock code that makes the app look empty and automatic locking on exit.",
                "It lists an in-app picture viewer and video player, emailing files, one-tap USB export and cloud backup.",
                "An optional monthly subscription upgrades cloud storage. Version 6.3.0 (11 Jan 2026), iOS 15.6 or later, rated 4+.",
            ],
            "limits": "its last update is from January, and cloud storage needs a monthly subscription.",
        },
        {
            "name": "Calculator Lock - Secure Vault", "id": 6446200267, "anchor": "calculator-lock",
            "developer": "Zipo Apps Ltd.", "url": "https://zipoapps.com/iosprivacy",
            "row": ["Hidden behind a working calculator", "Free; plan prices not in the listing", "4.6 (6,794 ratings)", "A calculator-disguised vault with contacts and notes"],
            "best_for": "a locker that looks like a calculator and also keeps contacts and notes.",
            "facts": [
                "The listing says the app hides photos and videos under a Secret Vault protected by a hidden calculator lock.",
                "It lists a built-in photo viewer and video player, and says hidden photos do not show in other vault apps, the photo album or the file manager.",
                "It lists hidden contacts, personal notes and a password section inside the calculator.",
                "Version 3.8 (20 Dec 2024), iOS 13.0 or later, rated 17+.",
            ],
            "limits": "its last update is from December 2024 and the app is rated 17+.",
        },
        {
            "name": "Gallery Lock - Photos Vault", "id": 6447337409, "anchor": "gallery-lock",
            "developer": "Zipo Apps Ltd.", "url": "https://zipoapps.com/gallerylockios/",
            "row": ["Numeric PIN or biometric authentication", "Free; Premium features, price not in the listing", "4.6 (1,897 ratings)", "A locker with a safe browser and intruder photos"],
            "best_for": "hiding photos, files and notes with a built-in safe browser.",
            "facts": [
                "The listing says files are stored privately in the app and can only be viewed after a numeric PIN or biometric authentication.",
                "It lists hidden audio, documents and any file type, private notes, an inbuilt image viewer and a safe browser that saves downloads inside the app.",
                "Premium features include cloud backup, a replacement app icon, a place-down lock, intruder photos on a wrong password or biometric, Wi-Fi file transfer and folder styles.",
                "Version 3.1.10 (1 Jul 2026), iOS 16.0 or later, rated 4+.",
            ],
            "limits": "cloud backup, intruder photos and the disguise icon are Premium features, and the price is not in the listing.",
        },
        {
            "name": "Locker: Hide Pictures & Videos", "id": 1254051789, "anchor": "locker",
            "developer": "Relentless Consulting, Inc",
            "row": ["Face ID, Touch ID or PIN; app icon can become a calculator or timer", "Free; Premium Pass monthly with a trial, price not in the listing", "4.4 (23,499 ratings)", "A locker for photos, notes, files and app links"],
            "best_for": "keeping photos, notes, any file and app links in one locked place.",
            "facts": [
                "The listing says photos, videos, notes, files and app links sit behind Face ID, Touch ID or PIN protection.",
                "It lists changing the app icon to a calculator or a timer, and says files are stored only on the device, never on the developer's servers.",
                "It warns that if you forget your PIN without Face ID or Touch ID set up, or delete the app or lose the device, files are not recoverable unless you have a device backup.",
                "Premium Pass is an auto-renewing monthly subscription that begins with a free trial. Version 4.2.13 (8 Dec 2026), iOS 13.0 or later, rated 4+.",
            ],
            "limits": "files cannot be recovered if the app is deleted or the PIN is forgotten, and the Premium Pass price is not in the listing.",
        },
        {
            "name": "Photo Vault - Private Gallery", "id": 1532670722, "anchor": "photo-vault", "ours": True,
            "developer": "Saga Ltd.",
            "row": ["Face ID, Touch ID or passcode; a separate password for each album", "Free; Premium billed yearly", "4.4 (10 ratings)", "A locker that skips the camera roll, with no account"],
            "best_for": "Face ID, a private camera and an optional iCloud copy, with no account.",
            "facts": [
                "The listing says a passcode or Face ID opens the vault, no sign-up is required, and you can touch and hold an album to set its password.",
                "It lists a discreet Home Screen icon, Flip to Hide when the phone faces down, a private camera that saves straight to the vault and albums you can view offline.",
                "It says the vault is excluded from regular device backups. You can export an encrypted backup file protected by a password, and Premium adds an encrypted copy in your own iCloud.",
                "Premium unlocks unlimited items and a decoy vault with a second code; the listing says you can save one photo or video to try the vault. Version 1.4.9 (16 Dec 2026), iOS 17.0 or later.",
            ],
            "limits": "it is new, with only 10 ratings, and unlimited items need the yearly Premium plan.",
        },
    ],
    "who": [
        "<strong>You want the biggest locker with a fake password:</strong> PV - Secret Photo Album.",
        "<strong>You want a crash-screen disguise on a long-established app:</strong> Hide it Pro.",
        "<strong>You want the locker to look like a calculator:</strong> Calculator Lock.",
        "<strong>You want a safe browser and intruder photos:</strong> Gallery Lock.",
        "<strong>You want photos, notes, files and app links in one place:</strong> Locker.",
        "<strong>You want no account and a camera that skips the camera roll:</strong> Photo Vault - Private Gallery.",
    ],
    "cases": [
        "Locking photos behind Face ID or a passcode (all six).",
        "Disguising the locker as another app or a crash screen (Hide it Pro, Calculator Lock, Locker, PV, Photo Vault - Private Gallery).",
        "Keeping notes, files or contacts next to photos (Locker, Calculator Lock, Gallery Lock).",
        "Making a backup in case you lose the phone (PV, Hide it Pro, Gallery Lock, Photo Vault - Private Gallery).",
    ],
    "method": [
        "On 18 December 2026 we searched the US App Store for the phrase the App Store suggests for \"photo locker\", kept apps whose own description says they lock photos and videos on the iPhone, and looked up six with Apple's lookup data (name, seller, price, rating, version, date, minimum iOS and description).",
        "We did not install or test the apps. What each one does is what its listing says. Apps are ordered by rating, highest first, and by number of ratings when the rounded rating is the same.",
        "Prices are only what a listing's text states. Security strength is not compared, because a listing cannot prove it.",
    ],
    "faq": [
        ("What is a photo locker app on iPhone?",
         "A photo locker app keeps photos and videos in a separate, locked space, so they are not in your camera roll when someone scrolls through it. The six apps here open with a passcode, Face ID or Touch ID, and some add a disguised icon, a fake password or a cloud backup."),
        ("What is the best photo locker app for iPhone?",
         "PV - Secret Photo Album has the most ratings, about 30,300 at 4.7, and Hide it Pro has 4.7 over about 24,900. Locker has 4.4 over about 23,500 and also keeps notes and files. Photo Vault - Private Gallery has a 4.4 rating from 10 ratings, so it is too new to rank by stars."),
        ("Can a photo locker look like a calculator?",
         "Yes. Calculator Lock opens behind a working calculator, and Locker lets you change its icon to a calculator or a timer. Hide it Pro uses a disguise screen that looks like the app crashed."),
        ("Are photo locker apps free?",
         "All six are free to download. Hide it Pro, PV, Gallery Lock and Locker list paid features or subscriptions, but their listings do not give prices, and Photo Vault - Private Gallery bills Premium yearly. Check the payment sheet in each app before you subscribe."),
        ("What happens to my locked photos if I lose my iPhone?",
         "It depends on the app. Locker says files are stored only on the device and cannot be recovered without a device backup, while PV, Hide it Pro and Gallery Lock list cloud backup and Photo Vault - Private Gallery lists an encrypted backup file you export yourself. Set up the backup before you need it."),
    ],
    "sources": src("us"),
}

PAGES = [EN]
