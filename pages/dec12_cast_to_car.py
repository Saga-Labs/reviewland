"""Best apps to cast video to your car screen (iPhone). EN. Car TV Player – Cast to Car (ours, Saga Ltd.)
is the last entry: the list is ordered by rating and it has none yet.

Search term: "cast to car screen" (App Store search hints, US, 12 Dec 2026).
Checked 2026-12-12 (UTC): iTunes lookup (US) for the six apps (name, seller, price, rating, version, date,
minimum iOS and description). What each app does comes only from each listing's own text.
"""

DAY = "2026-12-12"
AS_OF = "Dec 12, 2026"


def src(cc="us"):
    return [
        ("Car TV - IPTV M3U Video Player (App Store)", f"https://apps.apple.com/{cc}/app/id6815615283"),
        ("Car TV: Car Video Player (App Store)", f"https://apps.apple.com/{cc}/app/id1134525405"),
        ("CarDash: Video Player for Cars (App Store)", f"https://apps.apple.com/{cc}/app/id6797764175"),
        ("By Car: Video Player & Cast TV (App Store)", f"https://apps.apple.com/{cc}/app/id6823750834"),
        ("APTV - Car Player (App Store)", f"https://apps.apple.com/{cc}/app/id6463870028"),
        ("Car TV Player – Cast to Car (App Store)", f"https://apps.apple.com/{cc}/app/id6833951195"),
    ]


EN = {
    "group": "cast-to-car", "lang": "en", "store": "us", "cover": None,
    "path": "best-apps-cast-video-to-car-screen-iphone/",
    "ct": "rl-cast-to-car",
    "category": "Utilities",
    "published": DAY, "updated": DAY, "checked": DAY,
    "title": "Best Apps to Cast Video to Your Car Screen (iPhone, 2026)",
    "h1": "Best apps to cast video to your car screen (iPhone, 2026)",
    "description": "Six iPhone apps that cast your own videos to a parked car's screen: what each listing says about casting, mirroring, playlists, price and ratings. Checked on the App Store on 12 December 2026.",
    "llms": "Compares six iPhone apps that cast videos to a compatible car screen while parked (Car TV - IPTV M3U Video Player, Car TV: Car Video Player, CarDash, By Car, APTV - Car Player and Car TV Player – Cast to Car) by what the listing says about casting, mirroring, playlists, subscription, rating and version. Checked on the App Store on 12 December 2026.",
    "answer": [
        "Car TV - IPTV M3U Video Player (4.7, about 1,700 ratings) and CarDash (4.5, about 4,550 ratings) have the most ratings among the apps whose listings promise casting to a car screen. CarDash adds trip scores and widgets, and the Car TV listing says it can mirror your iPhone screen and play M3U playlists.",
        "Smaller apps do the same job in a narrower way: APTV lists YouTube and screen mirroring, By Car adds a dashboard and map themes, and Car TV Player – Cast to Car sticks to videos from Photos and Files plus your own M3U playlists. Every listing says video is for when the car is parked, and which car screens work depends on the car.",
    ],
    "columns": ["App", "What it casts", "Price (US)", "Rating (US)", "Best for"],
    "table_note": "Price and rating are from the US App Store as of Dec 12, 2026. \"Free\" means free to download; plan prices are shown only where the listing text states them. What each app casts comes from each app's own description. Ratings are rounded to one decimal.",
    "apps": [
        {
            "name": "Car TV - IPTV M3U Video Player", "id": 6815615283, "anchor": "car-tv-iptv",
            "developer": "Vandana Merja",
            "row": ["Cast your iPhone screen to the car display; M3U playlists and live TV", "Free; plan prices not in the listing", "4.7 (1,699 ratings)", "One-tap casting plus M3U playlists"],
            "best_for": "casting your phone to the car with one tap and keeping several M3U playlists.",
            "facts": [
                "The listing says you can cast your iPhone screen to your car display and mirror supported apps, videos and other content, starting with the Cast to Car feature.",
                "It lists M3U playlists for live TV, favorite channels and categories, several playlists and search across channels and titles.",
                "It frames the use as watching while the car is parked, for example on a break or at a campsite.",
                "Version 1.2 (11 Nov 2026), iOS 18.0 or later.",
            ],
            "limits": "the listing does not state its plan prices, so check the payment sheet in the app.",
        },
        {
            "name": "Car TV: Car Video Player", "id": 1134525405, "anchor": "car-tv-video-player",
            "developer": "Patel Nishaben",
            "row": ["Cast videos from Photos and Files to a compatible car display; M3U playlists", "Free; plan prices not in the listing", "4.6 (63 ratings)", "Your own videos and playlists, no mirroring claimed"],
            "best_for": "casting your own videos and M3U links without a long feature list.",
            "facts": [
                "The listing says you can cast supported videos from your iPhone to a compatible car display and use personal videos from Photos and Files.",
                "It adds M3U and M3U8 playlists by URL, live TV channels and several playlists.",
                "It says the app provides no channels or movies and you must bring your own legally accessible content.",
                "Version 1.0.3 (18 Nov 2026), iOS 18.0 or later.",
            ],
            "limits": "only 63 ratings, and the listing says playback depends on your car and your media formats.",
        },
        {
            "name": "CarDash: Video Player for Cars", "id": 6797764175, "anchor": "cardash",
            "developer": "Laigang Wang",
            "row": ["Cast videos from Photos and Files to CarPlay; one IPTV playlist on the free tier", "Free with limits; Pro plans priced in the app", "4.5 (4,552 ratings)", "Casting plus trip scores and Home Screen widgets"],
            "best_for": "a car app that also scores your drives and styles your Home Screen.",
            "facts": [
                "The listing says Cast plays your own media on compatible CarPlay displays, imports videos from Photos or Files and takes your own M3U or M3U8 playlist.",
                "The free version has a limited car-playback allowance and one IPTV playlist source; Pro removes the Cast limits.",
                "It also lists trip scores, route history, vehicle-themed widgets and sounds for connecting or arriving.",
                "It warns that a CarPlay audio connection alone does not guarantee video support. Version 1.4.1 (10 Dec 2026), iOS 17.0 or later.",
            ],
            "limits": "casting is limited until you pay for Pro, and half the app is about driving, not video.",
        },
        {
            "name": "By Car: Video Player & Cast TV", "id": 6823750834, "anchor": "by-car",
            "developer": "YG TECT YAZILIM LIMITED SIRKETI",
            "row": ["Mirror your iPhone and cast videos and photos; M3U playlists", "Free with ads; monthly or yearly Premium", "4.5 (131 ratings)", "Mirroring plus a digital dashboard and map themes"],
            "best_for": "mirroring plus a speedometer-style dashboard and game-style maps.",
            "facts": [
                "The listing says you can mirror your iPhone screen to compatible car displays and cast supported videos, photos and apps.",
                "It lists M3U and IPTV playlists, movies, series and live TV, a digital speedometer, trip statistics and 13 map themes.",
                "Many features are free; Premium removes ads and unlocks Live TV and video playback on the car screen, maps on the car screen and all dashboard designs, through monthly and yearly subscriptions.",
                "Version 1.0.4 (18 Nov 2026), iOS 15.0 or later.",
            ],
            "limits": "video playback on the car screen needs Premium, and it has ads in the free version.",
        },
        {
            "name": "APTV - Car Player (Official)", "id": 6463870028, "anchor": "aptv",
            "developer": "Charles Wilson",
            "row": ["Cast videos, photos and YouTube to CarPlay; mirror your screen; cast to a Smart TV", "Free; Premium subscription unlocks casting", "4.2 (116 ratings)", "YouTube and screen mirroring in one app"],
            "best_for": "watching YouTube and web videos on the car screen, or mirroring everything.",
            "facts": [
                "The listing says the app turns the car screen into a TV for your iPhone: cast videos, photos and YouTube, play videos from websites and mirror your screen in real time.",
                "It says the same app can cast to a Smart TV at home.",
                "A Premium subscription unlocks casting to CarPlay, screen mirroring and web video casting; the listing does not give a price.",
                "Version 1.4 (30 Nov 2026), iOS 15.0 or later.",
            ],
            "limits": "casting is behind the subscription and the listing does not give a price.",
        },
        {
            "name": "Car TV Player – Cast to Car", "id": 6833951195, "anchor": "car-tv-player", "ours": True,
            "developer": "Saga Ltd.",
            "row": ["Videos from Photos or Files on a compatible car screen; your own M3U playlists", "Free five-second test clip; weekly or yearly subscription", "No ratings yet", "A short test, then videos and M3U without extras"],
            "best_for": "checking that your car screen shows video before you pay, then playing your own files and playlists.",
            "facts": [
                "The listing says you park, pick a video from Photos or Files and play it on a compatible car screen, and you can also open your own M3U playlists.",
                "It offers a free five-second clip to check your parked car's screen; full access needs a weekly or yearly subscription, and eligible new subscribers can try the weekly plan free for three days.",
                "It says previous lifetime purchases can be restored.",
                "Version 1.1.6 (11 Dec 2026), iOS 26.0 or later.",
            ],
            "limits": "it is new and has no ratings yet, it does not list screen mirroring or YouTube, and it needs iOS 26.",
        },
    ],
    "who": [
        "<strong>You want one-tap casting of your phone screen:</strong> Car TV - IPTV M3U Video Player.",
        "<strong>You want only your own videos and M3U links:</strong> Car TV: Car Video Player.",
        "<strong>You want casting plus trip scores and widgets:</strong> CarDash.",
        "<strong>You want a dashboard and map themes with mirroring:</strong> By Car.",
        "<strong>You want YouTube and screen mirroring:</strong> APTV.",
        "<strong>You want to test your car screen first, then play your own files:</strong> Car TV Player – Cast to Car.",
    ],
    "cases": [
        "A charging stop or a long wait with a movie you saved to Photos or Files (all six).",
        "Live channels from your own M3U playlist (all except APTV, whose listing does not mention playlists).",
        "YouTube or a web video on the car screen (APTV).",
        "Mirroring your whole phone (Car TV - IPTV, By Car, APTV).",
    ],
    "method": [
        "On 12 December 2026 we searched the US App Store for the phrase the App Store suggests for \"cast to car\" (cast to car screen), kept apps whose own description says they cast or play videos on a car screen, and looked up six with Apple's lookup data for name, seller, price, rating, version, date, minimum iOS and description.",
        "We did not install or test the apps, and we did not test any car. What each one does is what its listing says. Apps are ordered by rating, highest first, and by number of ratings when the rounded rating is the same; the apps with no ratings yet go last. We left out apps whose listings describe another job, such as a browser extension or a dashcam.",
        "Prices are only what a listing's text states. Which car screens work depends on your car and iPhone, and every listing says to watch only while parked.",
    ],
    "faq": [
        ("What is the best app to cast video to a car screen from an iPhone?",
         "It depends on what you want. Car TV - IPTV M3U Video Player has 4.7 over about 1,700 ratings and lists screen casting and M3U playlists. CarDash has about 4,550 ratings and adds trip scores and widgets. APTV lists YouTube and mirroring. All of them work only with a compatible car screen."),
        ("Can I watch video on my car screen while driving?",
         "No. Every listing we read says to use video only while the car is parked, and which screens support video depends on your car, your iPhone and iOS version."),
        ("Do I need a subscription to cast to my car?",
         "Usually. CarDash has a limited free allowance and Pro removes it, By Car and APTV put car playback behind a subscription, and Car TV Player – Cast to Car offers a free five-second test clip before a weekly or yearly plan. Check the payment sheet in each app."),
        ("Do these apps include TV channels or movies?",
         "No. Car TV: Car Video Player and CarDash say they provide no channels or streaming content and you bring your own videos or M3U playlists."),
        ("What is an M3U playlist?",
         "It is a text file or link that lists streams or video files. Five of the six apps say they open your own M3U playlist; you supply the link, the app does not."),
    ],
    "sources": src("us"),
}

PAGES = [EN]
