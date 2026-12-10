"""Best M3U / IPTV player apps for the car screen (iPhone). EN. Car TV Player – Cast to Car (ours, Saga Ltd.)
is the last entry: the list is ordered by rating and it has none yet.

Search term: "car tv iptv m3u" / "car tv: cast m3u tv player" (App Store search hints, US, 10 Dec 2026).
Checked 2026-12-10 (UTC): iTunes lookup (US) for the six apps (name, seller, price, rating, version, date,
minimum iOS and description). What each app does comes only from each listing's own text.
"""

DAY = "2026-12-10"
AS_OF = "Dec 10, 2026"


def src(cc="us"):
    return [
        ("VHF: M3U & IPTV Player (App Store)", f"https://apps.apple.com/{cc}/app/id1192668634"),
        ("Car TV - IPTV M3U Video Player (App Store)", f"https://apps.apple.com/{cc}/app/id6815615283"),
        ("Car TV - IPTV Smart Player (App Store)", f"https://apps.apple.com/{cc}/app/id6448987395"),
        ("APTV - Car TV Player & Cast (App Store)", f"https://apps.apple.com/{cc}/app/id6476621657"),
        ("Car TV: Smart M3U IPTV Player (App Store)", f"https://apps.apple.com/{cc}/app/id6818414002"),
        ("Car TV Player – Cast to Car (App Store)", f"https://apps.apple.com/{cc}/app/id6833951195"),
    ]


EN = {
    "group": "car-iptv-m3u", "lang": "en", "store": "us", "cover": None,
    "path": "best-m3u-iptv-player-apps-car-screen-iphone/",
    "ct": "rl-car-iptv-m3u",
    "category": "Utilities",
    "published": DAY, "updated": DAY, "checked": DAY,
    "title": "Best M3U and IPTV Player Apps for Your Car Screen (iPhone, 2026)",
    "h1": "Best M3U and IPTV player apps for your car screen (iPhone, 2026)",
    "description": "Six iPhone apps that play your own M3U playlists and videos, and say they can show them on a compatible car screen while parked: what each listing says about playlists, car playback, subscriptions and ratings. Checked on the App Store on 10 December 2026.",
    "llms": "Compares six iPhone apps that play your own M3U playlists and local videos and mention car-screen playback while parked (VHF, Car TV - IPTV M3U Video Player, Car TV - IPTV Smart Player, APTV, Car TV: Smart M3U IPTV Player and Car TV Player – Cast to Car) by playlist support, car playback, subscription, rating and version. Checked on the App Store on 10 December 2026.",
    "answer": [
        "None of these apps comes with channels: you bring your own M3U playlist, and the car part only works on a compatible screen while the car is parked. VHF (4.7) is the most complete playlist player, with M3U, M3U8 and Xtream Codes, but its listing does not mention a car screen; Car TV - IPTV M3U Video Player (4.7) adds a one-tap Cast to Car feature.",
        "All six are free to download. APTV's listing shows a weekly $9.99 and a lifetime $29.99 plan, and Car TV: Smart M3U IPTV Player lists a $49.99 yearly plan. Car TV Player – Cast to Car is new and has no ratings yet; it lets you test your screen with a free five-second clip before you subscribe.",
    ],
    "columns": ["App", "What it plays", "Price (US)", "Rating (US)", "Best for"],
    "table_note": "Price and rating are from the US App Store as of Dec 10, 2026. \"Free\" means free to download; plan prices are shown only where the listing text states them. What each app plays and what car playback means come from each app's own description. Ratings are rounded to one decimal.",
    "apps": [
        {
            "name": "VHF: M3U & IPTV Player", "id": 1192668634, "anchor": "vhf",
            "developer": "Tram Ngoc Thi Nguyen",
            "row": ["M3U and M3U8 playlists, Xtream Codes accounts, local playlist files", "Free; plan prices not in the listing", "4.7", "Managing several playlists"],
            "best_for": "organizing your own playlists, with search, favorites and recently viewed.",
            "facts": [
                "The listing says you add M3U or M3U8 URLs, import playlist files from your device or connect an Xtream Codes account.",
                "It lists a built-in player with HLS, UDP and RTMP support, audio-language switching and embedded subtitles when the stream supports them.",
                "It runs on iPhone, iPad and Apple TV, per the listing.",
                "The listing describes it as an independent media player that provides no channels or playlists. Version 4.2 (6 Dec 2026), iOS 18.0 or later.",
            ],
            "limits": "its listing does not mention a car screen or CarPlay, so check your car before counting on it.",
        },
        {
            "name": "Car TV - IPTV M3U Video Player", "id": 6815615283, "anchor": "car-tv-iptv-m3u",
            "developer": "Vandana Merja",
            "row": ["M3U playlists and live channels, with Cast to Car", "Free; plan prices not in the listing", "4.7", "One-tap cast of your phone to the car display"],
            "best_for": "casting your iPhone screen to a car display with one tap.",
            "facts": [
                "The listing describes a Cast to Car feature that mirrors supported apps, videos and other content from your phone to the car display.",
                "You stream live channels from your M3U playlists, manage several playlists and search across channels and titles, per the listing.",
                "The listing pitches it for waiting time, such as a lake, a campsite or a break on a road trip, on a parked car's display.",
                "Version 1.2 (11 Nov 2026), iOS 18.0 or later.",
            ],
            "limits": "its listing does not say which cars or displays work, so test it on yours.",
        },
        {
            "name": "Car TV - IPTV Smart Player", "id": 6448987395, "anchor": "car-tv-iptv-smart-player",
            "developer": "Dmitri Iasibis",
            "row": ["Your own playlists and videos in many formats, with live IPTV streams", "Free; Premium subscription", "4.6 (26,089 ratings)", "The most-rated app here"],
            "best_for": "a player with a very large user base that handles many file formats.",
            "facts": [
                "The listing says it plays only content you add, and names formats including m3u, mp4, mov, avi, mp3 and flac, plus live IPTV streams.",
                "You build a personal library of channels, playlists and videos and filter it to find what you want, per the listing.",
                "Premium adds passcodes on playlists, unlimited playlists and no ads, according to the listing.",
                "Version 5.1.0 (5 Nov 2026), iOS 17.0 or later.",
            ],
            "limits": "the listing text says nothing about playing on a car screen, and the free version has playlist limits and ads.",
        },
        {
            "name": "APTV - Car TV Player & Cast", "id": 6476621657, "anchor": "aptv",
            "developer": "Ion Danilov",
            "row": ["M3U and M3U8 playlists; CarPlay video when parked; AirPlay to TV", "Free; $9.99 a week or $29.99 lifetime", "4.2", "CarPlay video and casting to a TV"],
            "best_for": "one app for the iPhone, an AirPlay TV and a CarPlay screen.",
            "facts": [
                "The listing says you browse playlists and channels on the CarPlay screen, and video plays only while the car is parked.",
                "It states that CarPlay video requires iOS 27 or later and a vehicle that supports video in CarPlay, and that many vehicles do not support it yet.",
                "You can cast to Apple TV and AirPlay-compatible smart TVs, and add M3U or M3U8 playlists by link or file, per the listing.",
                "The subscription options listed are weekly $9.99 and lifetime $29.99. Version 2.5.0 (2 Dec 2026), iOS 17.6 or later.",
            ],
            "limits": "the CarPlay part needs iOS 27 and a car that supports video, and the listing's weekly price is the highest in this list.",
        },
        {
            "name": "Car TV: Smart M3U IPTV Player", "id": 6818414002, "anchor": "car-tv-smart-m3u",
            "developer": "ALLEY 51 CO., LTD",
            "row": ["M3U and M3U8 playlists, local videos, Jellyfin, Emby and Plex", "Free; weekly $0.99 then $3.99, yearly $49.99, lifetime $59.99", "4.1", "Media servers and a landscape parked-mode layout"],
            "best_for": "people who keep their library on a Jellyfin, Emby or Plex server.",
            "facts": [
                "The listing says you import M3U and M3U8 URLs, save favorites, manage several playlists and resume where you stopped.",
                "You can browse movies and shows from Jellyfin, Emby or Plex, and play local videos offline, per the listing.",
                "It has a landscape layout for parked breaks, and the listing says car display playback depends on the device, the connection and the vehicle.",
                "Premium removes limits on playlists, servers, Car Mode and subtitles. Version 1.0.1 (23 Oct 2026), iOS 18.0 or later.",
            ],
            "limits": "it is the oldest listing here (1.0.1), and its lifetime plan costs $59.99 after a $23.99 launch offer for the first 7 days.",
        },
        {
            "name": "Car TV Player – Cast to Car", "id": 6833951195, "anchor": "car-tv-player", "ours": True,
            "developer": "Saga Ltd.",
            "row": ["Videos from Photos or Files, and your own M3U playlists", "Free; weekly or yearly subscription for full access", "No ratings yet", "Testing your car screen before you pay"],
            "best_for": "checking that your car's screen shows video before you pay for anything.",
            "facts": [
                "The listing says you park the car, pick a video from Photos or Files and play it on a compatible car screen, and that you can open your own M3U playlists.",
                "You can play a free five-second clip to check your parked car's screen, per the listing.",
                "Full access needs a weekly or yearly subscription; eligible new subscribers get the weekly plan free for three days, and earlier lifetime purchases can be restored.",
                "Version 1.1.4 (9 Dec 2026), iOS 26.0 or later.",
            ],
            "limits": "it is new and has no ratings yet, it needs iOS 26 or later, and its listing does not mention Xtream Codes or media servers.",
        },
    ],
    "who": [
        "<strong>You want to organize several playlists, including Xtream Codes:</strong> VHF.",
        "<strong>You want to cast your iPhone screen to the car display:</strong> Car TV - IPTV M3U Video Player.",
        "<strong>You want a widely used player for many file formats:</strong> Car TV - IPTV Smart Player.",
        "<strong>You want CarPlay video and AirPlay to a TV in one app:</strong> APTV.",
        "<strong>You keep your library on Jellyfin, Emby or Plex:</strong> Car TV: Smart M3U IPTV Player.",
        "<strong>You want to test your car screen with a free clip first:</strong> Car TV Player – Cast to Car.",
    ],
    "cases": [
        "Watching your own videos while the car charges or waits parked (Car TV Player – Cast to Car, Car TV - IPTV M3U Video Player).",
        "Keeping playlists organized on iPhone, iPad and Apple TV (VHF).",
        "Playing a media-server library in the car (Car TV: Smart M3U IPTV Player).",
        "Moving from the phone to a TV with AirPlay and to a CarPlay screen (APTV).",
    ],
    "method": [
        "On 10 December 2026 we searched the US App Store for M3U and car TV player apps, which are the searches the App Store suggests for \"car tv\", kept apps whose own description is about playing your own playlists or videos and that were updated in the last two months, and looked up six with Apple's lookup data for name, seller, price, rating, version, date, minimum iOS and description.",
        "We did not install or test the apps, and we did not test any car. What each one does is what its listing says. Apps are ordered by rating, highest first, and by number of ratings when the rounded rating is the same; the one with no ratings yet goes last. We left out other apps with similar names.",
        "Prices are only what a listing's text states. We do not compare features that a listing does not state. Whether video appears on a car screen depends on the car, the iPhone software and the app.",
        "None of these apps provides channels or playlists; you need content you have the right to play, and video should only be watched while the car is parked.",
    ],
    "faq": [
        ("What is the best M3U player for a car screen on iPhone?",
         "It depends on what you want. VHF (4.7) is the most complete playlist manager, with M3U, M3U8 and Xtream Codes, but its listing does not mention a car screen. Car TV - IPTV M3U Video Player (4.7) has a Cast to Car feature, and APTV (4.2) lists CarPlay video that needs iOS 27 and a supported car."),
        ("Do these apps include TV channels?",
         "No. Every listing says it provides no channels or playlists: you add your own M3U playlist or video files and need the right to play that content."),
        ("Can I watch video on my car screen while driving?",
         "No. APTV's listing says video plays only while the car is parked and stops when you start driving, and Car TV: Smart M3U IPTV Player says to use video features only when safely parked. Whether a car shows video at all depends on the car and the software."),
        ("Is there a free way to check that my car screen works?",
         "Car TV Player – Cast to Car lets you play a free five-second clip to check your parked car's screen before you subscribe. The other apps are free to download, but their listings do not describe a trial clip."),
        ("How much do these apps cost?",
         "All six are free to download. Where the listing states plan prices, APTV shows $9.99 a week and $29.99 lifetime, and Car TV: Smart M3U IPTV Player shows $0.99 for the first week then $3.99 a week, $49.99 a year and $59.99 lifetime. Check the payment sheet in each app before you subscribe."),
    ],
    "sources": src("us"),
}

PAGES = [EN]
