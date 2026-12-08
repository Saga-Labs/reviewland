"""Best apps to hide videos on iPhone. EN. Photo Vault (ours, id1532670722, 1.4.4) is the last entry: the list is
ordered by rating and it shows none.

Checked 2026-12-09 (UTC): iTunes lookup (US) for the six apps (name, seller, price, rating, version, date, minimum iOS,
in-app purchases and description). Criterion: the listing itself says the app hides or stores videos and the app was
updated in 2026. What each app does with videos comes only from each listing's own text; we did not test any app.
"""

DAY = "2026-12-09"
AS_OF = "Dec 9, 2026"


def src(cc="us"):
    return [
        ("Private Photo Vault - Pic Safe (App Store)", f"https://apps.apple.com/{cc}/app/id417571834"),
        ("Secret Photo Vault: Keepsafe (App Store)", f"https://apps.apple.com/{cc}/app/id510873505"),
        ("Hide Photos Video -Hide it Pro (App Store)", f"https://apps.apple.com/{cc}/app/id523488488"),
        ("Locker: Hide Pictures & Videos (App Store)", f"https://apps.apple.com/{cc}/app/id1254051789"),
        ("Vault - Hide photos & videos (App Store)", f"https://apps.apple.com/{cc}/app/id513852898"),
        ("Photo Vault: Hide Pics Video (App Store)", f"https://apps.apple.com/{cc}/app/id1532670722"),
        ("Photo Vault security (Saga Labs)", "https://aisagalab.com/photo-vault-security.html"),
    ]


EN = {
    "group": "hide-videos", "lang": "en", "store": "us", "cover": None,
    "path": "best-apps-to-hide-videos-iphone/",
    "ct": "rl-hide-videos",
    "category": "Photo & Video",
    "published": DAY, "updated": DAY, "checked": DAY,
    "title": "Best Apps to Hide Videos on iPhone (2026)",
    "h1": "Best apps to hide videos on iPhone (2026)",
    "description": "Six iPhone apps that hide videos, compared: how each listing says videos are imported, played and backed up, what the subscription is for and the rating. Checked on the App Store on 9 December 2026.",
    "llms": "Compares six iPhone apps that hide videos (Private Photo Vault - Pic Safe, Keepsafe, Hide it Pro, Locker: Hide Pictures & Videos, Vault - Hide photos & videos and Photo Vault: Hide Pics Video) by what each listing says about videos, backup, price, rating and version. Checked on the App Store on Dec 9, 2026.",
    "answer": [
        "Private Photo Vault - Pic Safe (4.8) is the best-known option: its listing names video support with a Watch Videos feature and encrypted cloud backup. Keepsafe (4.7) lists full-screen and slideshow viewing for photos and videos, and Hide it Pro (4.7) lists an inbuilt video player and albums for photos and videos. Locker (4.4) stores videos in its own space instead of your Photos library, and Vault (4.3) lists bulk import of photos and videos. We checked six apps on Dec 9, 2026.",
        "All six are free to download and list in-app purchases or a Premium plan. Keepsafe lists cloud features, Private Photo Vault lists encrypted cloud backup and Hide it Pro lists a paid cloud storage upgrade; in Photo Vault: Hide Pics Video, the backup is an exported password-locked file or an optional iCloud copy.",
    ],
    "columns": ["App", "What the listing says about videos", "Price (US)", "Rating (US)", "Best for"],
    "table_note": "Price and rating are from the US App Store as of Dec 9, 2026. \"Free\" means free to download. What the listing says about videos and what the purchases unlock come from each app's own description. Ratings are rounded to one decimal.",
    "apps": [
        {
            "name": "Private Photo Vault - Pic Safe", "id": 417571834, "anchor": "private-photo-vault",
            "developer": "Legendary Software Labs LLC",
            "row": ["Video support: Watch Videos; encrypted cloud backup", "Free; purchases from $6.99 to $39.99", "4.8", "A large vault with video and cloud backup"],
            "best_for": "watching videos inside the vault and keeping an encrypted cloud backup.",
            "facts": [
                "The listing has a Video Support section with Watch Videos, and lists Pin Lock, a decoy password and an image gallery.",
                "It lists encrypted cloud backup with a separate Cloud Vault password, and says its staff cannot view your photos or videos.",
                "The listing says the free version does not back up your files to Cloud Vault.",
                "Version 30.1 (23 Nov 2026), iOS 15.0 or later, rated 17+.",
            ],
            "limits": "backup is not in the free version, the purchase list runs from $6.99 to $39.99, and it is rated 17+.",
        },
        {
            "name": "Secret Photo Vault: Keepsafe", "id": 510873505, "anchor": "keepsafe",
            "developer": "KeepSafe Software, Inc",
            "row": ["Photos and videos behind a PIN; full-screen and slideshow viewing", "Free; Premium from $4.99 to $35.99", "4.7", "The same vault on all your devices"],
            "best_for": "viewing videos full screen or as a slideshow and syncing the vault between devices.",
            "facts": [
                "The listing says it locks personal photos and videos with PIN protection and lists full-screen and slideshow viewing for photos and videos.",
                "It lists an integrated camera and syncing of images and videos to all your Keepsafe installations on any platform.",
                "Album Lock, which gives albums their own PIN codes, is listed as a Premium feature.",
                "Version 13.37.1 (3 Dec 2026), iOS 17.0 or later.",
            ],
            "limits": "per-album PINs and ad-free viewing are Premium, and the purchase list has eight items from $4.99 to $35.99.",
        },
        {
            "name": "Hide Photos Video -Hide it Pro", "id": 523488488, "anchor": "hide-it-pro",
            "developer": "Anuj Tenani",
            "row": ["Photo and video albums with an inbuilt video player", "Free; purchases from $4.99 to $9.99", "4.7", "Video albums with a built-in player"],
            "best_for": "organizing hidden videos into albums and playing them in the app's own player.",
            "facts": [
                "The listing says you can create multiple photo and video albums and view videos in an inbuilt video player.",
                "You can add videos from the phone gallery, from iTunes or directly from the camera, per the listing.",
                "It lists moving items between albums and unhiding items back to your phone gallery.",
                "Version 6.3.0 (11 Jan 2026), iOS 15.6 or later. A monthly subscription upgrades cloud storage.",
            ],
            "limits": "its last update was in January 2026, and cloud backup of your files is a paid monthly storage upgrade.",
        },
        {
            "name": "Locker: Hide Pictures & Videos", "id": 1254051789, "anchor": "locker",
            "developer": "Relentless Consulting, Inc",
            "row": ["Videos stored in Locker rather than the Photos library", "Free; Premium from $0.99 to $19.99", "4.4", "A Face ID vault with a calculator or timer icon"],
            "best_for": "keeping videos out of the Photos library behind FaceID/TouchID, with a calculator or timer icon.",
            "facts": [
                "The listing says you store photos and videos in Locker rather than in your Photos library.",
                "Access is through FaceID, TouchID or a PIN, and the app icon can be changed to a calculator or timer, per the listing.",
                "It also stores notes, files and app links.",
                "Version 4.2.13 (8 Dec 2026), iOS 13.0 or later.",
            ],
            "limits": "it has the second-lowest rating here, and the listing says files are not recoverable if the app is deleted or the device is lost, unless you have a device backup.",
        },
        {
            "name": "Vault - Hide photos & videos", "id": 513852898, "anchor": "vault-nq",
            "developer": "NQ Mobile Inc.",
            "row": ["Bulk import of photos and videos; cloud backup", "Free; purchases from $0.99 to $19.99", "4.3", "Bulk import and folders"],
            "best_for": "importing many photos and videos at once and sorting them into folders.",
            "facts": [
                "The listing says bulk photo and video import and intelligent folder management keep the phone organized.",
                "It says Vault can back up your photos and videos to the cloud and that Touch ID can unlock it.",
                "Newly taken photos can be encrypted and saved straight into the vault, per the listing.",
                "Version 4.6.58 (6 Nov 2026), iOS 13.0 or later. The listing says the app can disguise itself as the Camera.",
            ],
            "limits": "it has the lowest rating here (4.3), and the purchase list has ten items, with the disguise listed under unique Premium services.",
        },
        {
            "name": "Photo Vault: Hide Pics Video", "id": 1532670722, "anchor": "photo-vault", "ours": True,
            "developer": "Saga Ltd.",
            "row": ["Imports videos from your library and plays them inside the vault", "Free; yearly Premium plan", "No rating shown", "Videos that play inside the vault, with no account"],
            "best_for": "importing videos from your library into albums and playing them full screen inside the vault, with no account.",
            "facts": [
                "The listing says you import photos and videos from your library, organize them into albums and play videos inside the vault.",
                "Face ID, Touch ID or a passcode opens the vault, and each album can have its own password, per the listing.",
                "You can export the whole vault, videos included, to one password-locked file in Files, on a computer or in your own iCloud Drive; an optional iCloud copy is encrypted.",
                "Version 1.4.4 (7 Dec 2026), iOS 17.0 or later, rated 4+. There is no account and no server, per the listing.",
            ],
            "limits": "it is a new app whose rating count is too small to show a rating here, and unlimited photos and videos need the yearly Premium plan.",
        },
    ],
    "who": [
        "<strong>You want a big vault with video playback and cloud backup:</strong> Private Photo Vault - Pic Safe.",
        "<strong>You want your vault on several devices:</strong> Keepsafe.",
        "<strong>You want video albums with a built-in player:</strong> Hide it Pro.",
        "<strong>You want videos out of the Photos library, behind Face ID, with a calculator icon:</strong> Locker: Hide Pictures &amp; Videos.",
        "<strong>You want to import many videos at once:</strong> Vault - Hide photos &amp; videos.",
        "<strong>You want videos in a vault with no account, and a backup file you keep yourself:</strong> Photo Vault: Hide Pics Video.",
    ],
    "cases": [
        "Moving private videos out of the Photos library and behind a lock.",
        "Keeping a long video behind a lock while you hand your phone to someone else.",
        "Hiding a batch of videos at once (Vault - Hide photos &amp; videos).",
        "Keeping a copy of your hidden videos in a password-locked file (Photo Vault: Hide Pics Video).",
    ],
    "method": [
        "On 9 December 2026 we searched the US App Store for apps that hide videos, kept apps whose own description says they hide or store videos and that were updated in 2026, and looked up six with Apple's lookup data for name, seller, price, in-app purchases, rating, version, date and description.",
        "We did not install or test the apps, so we do not say how large a video each one can hold or how fast it imports. What each does with videos is what its listing says. Apps are ordered by rating, highest first, and by number of ratings when the rounded rating is the same; apps with no rating shown go last. We left out Safe Lock - Hidden Photo Vault to keep the list to six.",
        "Prices are the in-app purchase range in each listing on that date. We do not compare features that a listing does not state.",
    ],
    "faq": [
        ("What is the best app to hide videos on iPhone?",
         "Private Photo Vault - Pic Safe (4.8) lists video support with Watch Videos and encrypted cloud backup. Keepsafe (4.7) lists full-screen and slideshow viewing for videos, and Hide it Pro (4.7) lists video albums with an inbuilt player. Locker (4.4), Vault (4.3) and Photo Vault: Hide Pics Video also hide videos."),
        ("Can a hidden video app play videos inside the vault?",
         "Yes in most of them. Private Photo Vault lists Watch Videos, Hide it Pro lists an inbuilt video player, Keepsafe lists full-screen and slideshow viewing, and Photo Vault: Hide Pics Video says videos play inside the vault."),
        ("Do hidden videos still show in the Photos app?",
         "Locker's listing says you store photos and videos in Locker rather than in your Photos library, and Vault's says newly taken photos can be saved straight into it instead of the photo album. Photo Vault's listing says its Private Camera shoots straight into the vault; videos you already have are imported from your library."),
        ("Which apps back up hidden videos?",
         "Private Photo Vault lists encrypted cloud backup, but not in the free version. Keepsafe lists syncing to other installations. Hide it Pro sells a monthly cloud storage upgrade. Vault lists cloud backup. Photo Vault: Hide Pics Video exports the vault to a password-locked file and has an optional encrypted iCloud copy."),
    ],
    "sources": src("us"),
}

PAGES = [EN]
