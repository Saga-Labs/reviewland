"""Best rain sound apps for iPhone. EN. Demand: "rain sounds" is an App Store search suggestion (order 2, Saga growth data/aso/kw-diario/2026-12-03-Drop.md, read 5 Dec 2026).
Criterion: the US listing names rain sounds and the app was updated since August 2026.
Checked 2026-12-05: Apple lookup (US) for version, release date, rating, ratings count, languages and listing text. The US App Store web pages could not be read from the build
environment, so in-app prices and privacy labels were not checked and are not stated. Nothing was listened to or tested.
Drop: listing 2.19 (17 Nov 2026) says "Gentle rain for deep sleep (Pro)", mixes of up to 3 sounds, works offline, no ads. Left out: rain apps not updated since August 2026 (e.g. Rain Rain, 22 Jan 2025),
BetterSleep (its listing does not name rain), apps with fewer than 10 ratings."""

DAY = "2026-12-05"
SLEEP = '<a href="/best-free-sleep-sound-apps-iphone/">sleep sound apps</a>'
BINAURAL = '<a href="/best-binaural-beats-apps-iphone/">binaural beats apps</a>'
FREE_DL = "Free to download; check the listing for in-app purchases"


def app(name, i, anchor, dev, r, n, ver, date, price, how, langs, best, facts, limits):
    return {"name": name, "id": i, "anchor": anchor, "developer": dev, "rating": (r, n), "best_for": best, "facts": facts, "limits": limits,
            "row": [price, how, langs, f"{ver} ({date})", f"{round(r, 1)}"]}


APPS = [
    app("Rain Sounds HQ: sleep aid", 888786749, "rainsoundshq", "Phase4 Mobile, Inc.", 4.78, 27670, "5.3", "14 Nov 2026", FREE_DL,
        "Rainstorms recorded in cities and countries, rain on tents, roofs, skylights and windshields, hail and blizzards; over 75 sounds free, over 300 with a subscription", "11",
        "the widest choice of rain, with the most ratings of the rain-only apps here.",
        ["Its listing says it blends up to 6 sounds at a time, with an auto-shutoff timer and slow fade-out.", "The free tier has over 75 stereo recordings, unlimited 6-sound mixes and monthly bonus sounds, per the listing."],
        "the full library of over 300 sounds needs a subscription, which per its listing also removes ads."),
    app("White Noise Lite", 292987597, "whitenoiselite", "TMSOFT", 4.82, 280487, "9.0.10", "19 Nov 2026", FREE_DL,
        "Light Rain Pouring, Heavy Rain Pouring, Extreme Rain Pouring, Rain on Car Roof and Rain Storm, among 50+ looped sounds", "3",
        "rain as one choice among many sounds, from the app with the most ratings here (280,487).",
        ["Its listing names five rain sounds and a Mix Pad editor to build your own soundscape.", "Background audio and an alarm and timer that fade in and out are listed."],
        "only 3 languages, and rain is a small part of a 50-sound catalog."),
    app("Rain Sounds - Sleep Better", 803612477, "rainsleepbetter", "Zipo Apps Ltd.", 4.69, 2225, "6.1.3", "19 Aug 2026", FREE_DL,
        "Rain separated into light, medium and heavy, which can be mixed with other nature sounds and music", "1",
        "choosing the strength of the rain: light, medium or heavy.",
        ["Its listing says optional ambient sounds and music play together with the rain you choose.", "A subscription unlocks more sounds, per the listing."],
        "English only, and its last update on the listing is from August."),
    app("White Noise Sleep Sounds: Drop", 1462269642, "drop", "Saga Ltd.", 4.42, 12, "2.19", "17 Nov 2026", FREE_DL,
        "\"Gentle rain for deep sleep\" (Drop Pro), next to a forest, a campfire, ocean waves and dewdrops", "33",
        "a rain sound inside a calm, ad-free app with breathing sessions, in 33 languages.",
        ["Its listing says you can layer up to 3 sounds with a volume each and save your mix, or record or import your own sound as a seamless loop.", "It works offline and lists no ads."],
        "the gentle rain is part of Drop Pro, it has a short list of nature sounds, and it has only 12 ratings."),
    app("Rainfall: Sleep Sounds", 6792220522, "rainfall", "Sky Foundry Pty Ltd", 4.78, 23, "1.1", "28 Aug 2026", "Free; its listing says no purchases",
        "One weather dial from drizzle to steady rain, storm and thunder; the sound and the animated sky change together", "1",
        "one tap and one dial, with nothing to set up.",
        ["Its listing says it plays on the lock screen, has a sleep timer with a fade-out, works offline and has no account, advertising or tracking.", "No sound library or mixer, by design."],
        "only rain and thunder, English only, and just 23 ratings."),
]

PAGES = [{
    "group": "rain-sounds", "lang": "en", "store": "us", "path": "best-rain-sound-apps-iphone/", "ct": "rl-rain-sounds",
    "category": "HealthApplication", "cover": "sleep-sounds", "hide_from_related": True,
    "published": DAY, "updated": DAY, "checked": DAY,
    "title": "Best Rain Sound Apps for iPhone (2026)", "h1": "Rain sound apps for iPhone",
    "description": "Five iPhone apps with rain sounds for sleep and focus, compared by which rain they offer, languages, version and rating on 5 December 2026.",
    "llms": "Five iPhone apps with rain sounds: Rain Sounds HQ, White Noise Lite, Rain Sounds - Sleep Better, Drop, Rainfall. Which rain each one lists, languages, version and rating on 5 December 2026. No listening test.",
    "llms_note": "Drop, one of the five, is made by Saga Labs, which runs Reviewland.",
    "answer": [
        "Five iPhone apps list rain sounds and were updated since August 2026: Rain Sounds HQ, White Noise Lite, Rain Sounds - Sleep Better, Drop and Rainfall. For the widest choice of rain, <strong>Rain Sounds HQ</strong> (4.78 from 27,670 ratings). For rain as one of 50+ sounds, <strong>White Noise Lite</strong>. For one dial and nothing else, <strong>Rainfall</strong>. For light, medium or heavy rain, <strong>Rain Sounds - Sleep Better</strong>. For a gentle rain inside a calm app with breathing sessions, <strong>Drop</strong>.",
        "We compare what each listing says it offers, not how the rain sounds: all five can be downloaded from the US App Store, most sell more sounds inside the app, and we did not listen to or test any of them.",
    ],
    "columns": ["App", "Price (US)", "Rain, per listing", "Languages", "Version (date)", "Rating (US)"],
    "table_note": "Checked on 5 December 2026 with Apple's US lookup data. In-app purchase prices and privacy labels were not read, so they are not shown. The rain claim is quoted or summarised from each App Store listing.",
    "apps": APPS,
    "who": ["<strong>Widest choice of rain:</strong> Rain Sounds HQ.", "<strong>Rain among many sounds:</strong> White Noise Lite.", "<strong>Pick the strength:</strong> Rain Sounds - Sleep Better.",
            "<strong>A rain sound in a calm app with breathing:</strong> Drop.", "<strong>One dial, no setup:</strong> Rainfall."],
    "cases": ["Falling asleep: Rain Sounds HQ, White Noise Lite and Rainfall list a timer with a fade-out; Drop's listing names layered mixes and offline play but no timer.",
              "Mixing rain with other sounds: Rain Sounds HQ (up to 6), Drop (up to 3) or White Noise Lite (Mix Pad).",
              "Only want a steady background for work: Rainfall or White Noise Lite.",
              "Want beats or tones instead of rain: see " + BINAURAL + ". For more " + SLEEP + ", see our ranking."],
    "method": ["On 5 December 2026 we read Apple's US lookup data and the listing text of each app: version, release date, rating, number of ratings and languages, and checked that the listing names rain sounds. An app is here only if it was updated since August 2026. We did not listen to any of them, and the US App Store web pages could not be read from the build environment, so in-app prices and privacy labels were not checked.",
               "Left out: rain apps not updated since August 2026, BetterSleep (its listing does not name rain), apps with fewer than 10 ratings. Order: the rain-only libraries first, then the broader sound apps."],
    "faq": [
        ("What is the best rain sound app for iPhone?", "Rain Sounds HQ has the widest choice of rain in this list, with 4.78 from 27,670 ratings. White Noise Lite has the most ratings (280,487) but rain is one of 50+ sounds. Rainfall is the simplest, with one dial."),
        ("Is there a free rain sounds app for iPhone?", "All five can be downloaded for free from the US App Store. Rain Sounds HQ lists over 75 free sounds, Rainfall lists no purchases, and the others sell extra sounds in the app: Drop's gentle rain is part of Drop Pro, per its listing."),
        ("Can I play rain sounds with the screen locked?", "Rainfall's listing says it keeps playing on the lock screen, and White Noise Lite's lists background audio. Check the listing of the app you pick."),
        ("Can I mix rain with other sounds?", "Yes in Rain Sounds HQ (up to 6 sounds), Drop (up to 3), White Noise Lite (Mix Pad) and Rain Sounds - Sleep Better (rain plus optional sounds), per their listings."),
    ],
    "sources": [(f"{a['name']} (App Store)", f"https://apps.apple.com/us/app/id{a['id']}") for a in APPS],
}]
