"""Best photo vault apps with Face ID for iPhone. EN. Photo Vault (ours, id1532670722, 1.4.4) is placed after the apps
with a rating; Arca (few ratings) is last.

Checked 2026-12-09 (UTC): iTunes lookup (US) for the six apps (name, seller, price, rating, version, date, minimum iOS,
in-app purchases and description). Criterion: the listing itself names Face ID (or Face ID/Touch ID) and the app was
updated in 2026. We state only what each listing says about Face ID; we did not test any unlock.
"""

DAY = "2026-12-09"
AS_OF = "Dec 9, 2026"


def src(cc="us"):
    return [
        ("Safe Lock - Hidden Photo Vault (App Store)", f"https://apps.apple.com/{cc}/app/id1195429570"),
        ("PV - Secret Photo Album (App Store)", f"https://apps.apple.com/{cc}/app/id867586326"),
        ("Secret Photo Album · 1Locker (App Store)", f"https://apps.apple.com/{cc}/app/id1462756877"),
        ("Locker: Hide Pictures & Videos (App Store)", f"https://apps.apple.com/{cc}/app/id1254051789"),
        ("Photo Vault: Hide Pics Video (App Store)", f"https://apps.apple.com/{cc}/app/id1532670722"),
        ("Arca Photo Vault - Hide & Lock (App Store)", f"https://apps.apple.com/{cc}/app/id6779157571"),
        ("Photo Vault security (Saga Labs)", "https://aisagalab.com/photo-vault-security.html"),
    ]


EN = {
    "group": "vault-face-id", "lang": "en", "store": "us", "cover": None,
    "path": "best-photo-vault-apps-face-id-iphone/",
    "ct": "rl-vault-face-id",
    "category": "Photo & Video",
    "published": DAY, "updated": DAY, "checked": DAY,
    "title": "Best Photo Vault Apps With Face ID on iPhone (2026)",
    "h1": "Best photo vault apps with Face ID on iPhone (2026)",
    "description": "Six photo vault apps for iPhone whose App Store listings name Face ID, compared: what each listing says about Face ID, the other locks, what the subscription is for and the rating. Checked on the App Store on 9 December 2026.",
    "llms": "Compares six iPhone photo vault apps whose listings name Face ID (Safe Lock - Hidden Photo Vault, PV - Secret Photo Album, Secret Photo Album 1Locker, Locker: Hide Pictures & Videos, Photo Vault: Hide Pics Video and Arca Photo Vault) by what the listing says about Face ID, other locks, price, rating and version. Checked on the App Store on Dec 9, 2026.",
    "answer": [
        "Every app here names Face ID in its App Store listing. Safe Lock - Hidden Photo Vault (4.8) lists Face ID and Touch ID next to a PIN code, DotLock and numeric or alphabetic passwords. PV - Secret Photo Album (4.7) lists password and Face ID protection plus a fake password. Secret Photo Album 1Locker (4.7) lists Face ID/Touch ID protection and a decoy account, and Locker: Hide Pictures & Videos (4.4) puts FaceID/TouchID in its first line. Arca Photo Vault lists a 6-digit PIN and Face ID. We checked six apps on Dec 9, 2026.",
        "All six are free to download and list in-app purchases or a Premium plan for more storage or features. We did not test any unlock: we report what each listing says.",
    ],
    "columns": ["App", "What the listing says about Face ID", "Price (US)", "Rating (US)", "Best for"],
    "table_note": "Price and rating are from the US App Store as of Dec 9, 2026. \"Free\" means free to download. The Face ID wording and what the purchases unlock come from each app's own description. Ratings are rounded to one decimal.",
    "apps": [
        {
            "name": "Safe Lock - Hidden Photo Vault", "id": 1195429570, "anchor": "safe-lock",
            "developer": "Katerina Akhlebinina",
            "row": ["Lists Touch ID and Face ID among its locks", "Free; Premium from $4.99 to $29.99", "4.8", "The most lock choices"],
            "best_for": "choosing between PIN, DotLock, numeric or alphabetic passwords, Touch ID and Face ID.",
            "facts": [
                "The listing names PIN code, Touch ID, Face ID, DotLock, numeric and alphabetic passwords.",
                "It has a hidden camera inside the app that adds new photos straight to the locked album, per the listing.",
                "The listing says photos and videos are saved only on your device.",
                "Version 3.1 (17 Aug 2026), iOS 12.0 or later.",
            ],
            "limits": "its last update was in August 2026, and the listing describes Wi-Fi transfer and export to or import from cloud platforms but does not name a backup feature.",
        },
        {
            "name": "PV - Secret Photo Album", "id": 867586326, "anchor": "pv",
            "developer": "Haibin Jiao",
            "row": ["Lists \"Password and Face ID protection\"", "Free; purchases from $3.99 to $79.99", "4.7", "Face ID with Wi-Fi transfer"],
            "best_for": "a vault with Face ID that also moves files to a computer over Wi-Fi.",
            "facts": [
                "The listing says PV protects photos and videos by passcode, fingerprint Touch ID and encryption, and its feature list names password and Face ID protection.",
                "It lists a fake password, audio files and Wi-Fi Transfer between the phone and a computer on the same network.",
                "Third-party cloud backup is a privilege of Pro members, per the listing.",
                "Version 7.7.15 (6 Dec 2026), iOS 17.0 or later.",
            ],
            "limits": "the purchase list has seven plans from $3.99 to $79.99, and its FAQ warns that without a backup the photos are gone if the app is deleted.",
        },
        {
            "name": "Secret Photo Album · 1Locker", "id": 1462756877, "anchor": "1locker",
            "developer": "Touchberry Inc",
            "row": ["Lists \"Face ID/Touch ID protection\"", "Free; purchases from $2.99 to $49.99", "4.7", "Face ID, a decoy account and no ads"],
            "best_for": "Face ID or Touch ID plus a decoy account, with a listing that says there are no ads.",
            "facts": [
                "The listing names easy-to-use PIN access, Face ID/Touch ID protection and a decoy account to hide real private stuff.",
                "It lists photo and video backup through Wi-Fi and says backup to the cloud needs an in-app purchase.",
                "It also lists passwords and notes storage and says there are no annoying ads.",
                "Version 4.0.4 (26 Oct 2026), iOS 15.0 or later, rated 17+.",
            ],
            "limits": "cloud backup needs a purchase, and its purchases include a $49.99 option and a $2.99 storage option, so check what each unlocks.",
        },
        {
            "name": "Locker: Hide Pictures & Videos", "id": 1254051789, "anchor": "locker",
            "developer": "Relentless Consulting, Inc",
            "row": ["Stores items \"behind FaceID/TouchID protection\"", "Free; Premium from $0.99 to $19.99", "4.4", "Face ID first, with a calculator or timer icon"],
            "best_for": "a vault that leads with FaceID/TouchID and can change its icon to a calculator or timer.",
            "facts": [
                "The listing says you store photos, videos, notes, files and app links behind FaceID/TouchID protection and can set up FaceID, TouchID or PIN protection.",
                "It warns that you cannot access the Locker if you skip FaceID/TouchID setup and forget your PIN.",
                "It says that if the app is deleted or the device is lost, files are not recoverable except from a previous device backup.",
                "Version 4.2.13 (8 Dec 2026), iOS 13.0 or later.",
            ],
            "limits": "it has the lowest rating here (4.4), and the listing says files are not recoverable after deletion or loss without a device backup.",
        },
        {
            "name": "Photo Vault: Hide Pics Video", "id": 1532670722, "anchor": "photo-vault", "ours": True,
            "developer": "Saga Ltd.",
            "row": ["Lists \"Face ID, Touch ID or a passcode to open the vault\"", "Free; yearly Premium plan", "No rating shown", "Face ID with a camera that skips the camera roll"],
            "best_for": "Face ID, Touch ID or a passcode, with a private camera, no account and an optional iCloud copy.",
            "facts": [
                "The listing says Face ID, Touch ID or a passcode opens the vault.",
                "It has a face-down exit that jumps to Safari, Calendar or Messages, and a Private Camera that shoots straight into the vault, per the listing.",
                "The listing says there is no account and no server, and the optional iCloud copy is encrypted in your own iCloud.",
                "Version 1.4.4 (7 Dec 2026), iOS 17.0 or later, 19 languages. Premium is billed yearly and gives unlimited photos and videos.",
            ],
            "limits": "it is a new app whose rating count is too small to show a rating here, and unlimited photos and videos need the yearly Premium plan.",
        },
        {
            "name": "Arca Photo Vault - Hide & Lock", "id": 6779157571, "anchor": "arca",
            "developer": "Pacifiq",
            "row": ["Lists \"a 6-digit PIN and Face ID\"", "Free; $3.99 a month to $49.99 lifetime", "Few ratings", "Face ID with a decoy vault"],
            "best_for": "a PIN and Face ID vault with a decoy vault, a disguised icon and encrypted backup.",
            "facts": [
                "The listing says private photos and videos are hidden behind a 6-digit PIN and Face ID.",
                "A second PIN opens a separate decoy vault, and the icon can be disguised as Calculator, Clock, Calendar or Photos, per the listing.",
                "The listing says it uses AES-256 encryption, has no server and no account, and can save an encrypted backup file to Files or iCloud Drive.",
                "Version 1.41 (3 Dec 2026), iOS 18.0 or later.",
            ],
            "limits": "it has only about 40 ratings, so we show no rating, it needs iOS 18.0, and the decoy vault, break-in report, encrypted backup and disguised icons are listed under Premium.",
        },
    ],
    "who": [
        "<strong>You want the widest choice of locks:</strong> Safe Lock - Hidden Photo Vault.",
        "<strong>You want Face ID and Wi-Fi transfer to a computer:</strong> PV - Secret Photo Album.",
        "<strong>You want Face ID/Touch ID, a decoy account and no ads:</strong> Secret Photo Album 1Locker.",
        "<strong>You want a vault that leads with FaceID/TouchID:</strong> Locker: Hide Pictures &amp; Videos.",
        "<strong>You want Face ID with no account and photos that skip the camera roll:</strong> Photo Vault: Hide Pics Video.",
        "<strong>You want a decoy vault and a disguised icon:</strong> Arca Photo Vault.",
    ],
    "cases": [
        "Opening the vault in a second with your face instead of typing a PIN.",
        "Taking sensitive photos straight into the vault (Safe Lock, Photo Vault, Arca).",
        "Giving your phone to someone with a decoy PIN set (1Locker, Arca, PV).",
    ],
    "method": [
        "On 9 December 2026 we searched the US App Store for photo vault apps, kept apps whose own description names Face ID and that were updated in 2026, and looked up six with Apple's lookup data for name, seller, price, in-app purchases, rating, version, date and description.",
        "We did not install or test the apps, so we do not say how well Face ID works in any of them. Face ID is a lock your iPhone provides: each listing only tells you the app offers it. Apps are ordered by rating, highest first, and by number of ratings when the rounded rating is the same; apps with no rating shown go last. We left out vaults that name only Touch ID or a PIN, and Secret Photo Album - SA, to keep the list to six.",
        "Prices are the in-app purchase range in each listing on that date. We do not compare features that a listing does not state.",
    ],
    "faq": [
        ("What is the best photo vault app with Face ID for iPhone?",
         "Safe Lock - Hidden Photo Vault (4.8) lists the most lock choices, including Face ID. PV - Secret Photo Album (4.7) and Secret Photo Album 1Locker (4.7) list Face ID with a fake password or decoy account. Locker: Hide Pictures & Videos (4.4) leads with FaceID/TouchID. Photo Vault: Hide Pics Video and Arca Photo Vault also list Face ID."),
        ("Can I unlock a photo vault with Face ID?",
         "Yes. All six apps on this page name Face ID in their listings. Photo Vault's listing says Face ID, Touch ID or a passcode opens the vault, and Locker's says that you cannot get in if you skip FaceID/TouchID setup and forget your PIN."),
        ("What happens if Face ID does not work?",
         "The listings give a fallback in most cases: Safe Lock, PV, 1Locker, Locker and Arca each list a PIN or password, and Photo Vault lists a passcode. Locker's listing warns that forgetting the PIN without FaceID/TouchID means losing access."),
        ("Do photo vault apps with Face ID back up my photos?",
         "It varies. 1Locker says cloud backup needs an in-app purchase. PV lists third-party cloud backup for Pro members. Arca lists an encrypted backup file to Files or iCloud Drive. Photo Vault has an optional iCloud copy and an exported password-locked file. Locker's listing says files are not recoverable without a device backup."),
    ],
    "sources": src("us"),
}

PAGES = [EN]
