"""Best AI funny video apps for iPhone. EN. Dora (ours, Saga Ltd.) is 4th of 6: it is the only one built around
writing your own scene, and it has far fewer ratings than the others.

Search term: "ai funny videos" (App Store search hints, US, 23 Dec 2026, from "ai funny video"); no page on
reviewland, doravideo.com or aisagalab.com covers it (sitemaps checked 23 Dec 2026).
Checked 2026-12-23 (UTC): iTunes lookup (US) for the six apps (name, seller, rating, version, date, languages,
size, description) and each US App Store page for the privacy label. The new App Store pages list
"In-App Purchases: Yes" without prices, so no plan prices are given here. What each app does comes only from
its own listing text. Dora: no coins, prices per video or waiting times (rutinas/aeo-diario.md).
"""

DAY = "2026-12-23"
TRACK = "Data Used to Track You"
LINKED = "Data Linked to You"
NOTLINKED = "Data Not Linked to You"
TREND = '<a href="/best-ai-trend-video-apps-iphone/">AI trend video apps</a>'
ANIMATE = '<a href="/best-apps-to-animate-photos-iphone/">apps to animate photos</a>'


def label(*x):
    return "; ".join(x)


def app(name, i, anchor, dev, r, n, ver, date, langs, labels, how, you, best, facts, limits, ours=False):
    d = {"name": name, "id": i, "anchor": anchor, "developer": dev, "rating": (r, n), "best_for": best, "facts": facts, "limits": limits,
         "row": ["Free download, in-app purchases", how, you, str(langs), labels, f"{ver} ({date})", f"{round(r, 1)}"]}
    if ours:
        d["ours"] = True
    return d


APPS = [
    app("Parrot: AI Video & Photo", 6443546763, "parrot", "Lesto Labs LLC", 4.61, 139515, "3.0.2", "26 Oct 2026", 10, label(TRACK, NOTLINKED),
        "Templates or your own idea, with names, photos and AI voices", "An idea, a photo or a name",
        "funny videos for the group chat: birthday shout-outs, reaction memes and inside jokes.",
        ["Its listing has a section called \"Make funny AI videos\": turn any idea or sentence into a short, shareable video.",
         "Talking videos with expressive AI voices, personalised with your friends' names and photos.",
         "Animates photos into motion memes and makes voiceovers from a typed line. The most-rated app here."],
        "its privacy label includes Data Used to Track You, and the App Store page does not list plan prices."),
    app("Viggle AI: Meme & Dance Maker", 6503272013, "viggle", "WarpEngine Canada Inc.", 4.75, 32822, "2.1.1", "2 Nov 2026", 1, label(TRACK, LINKED, NOTLINKED),
        "Your photo put into a video: 8,000+ templates or your own clip", "One photo, plus a video if you want",
        "putting yourself into a meme, a dance or a sports moment.",
        ["Its listing says you can drop your photo into any video clip: a game-winning goal, an NBA dunk, a famous movie scene or a dance challenge.",
         "8,000+ templates for dances, lip-syncs and meme videos, or bring your own clip.",
         "Built on its own motion model; the highest rating here, 4.8."],
        "English only, and it is about moving a person, not about inventing a new scene."),
    app("Revive: Animate Photo & Face", 1616862692, "revive", "RefaceAI Limited", 4.65, 25220, "5.0.0", "21 Dec 2026", 6, label(TRACK, NOTLINKED),
        "Animations, funny filters, lip-sync to songs and greeting cards", "A photo",
        "making a photo dance, sing or talk, and funny animated cards.",
        ["Its listing says it turns still pictures into fun AI videos: make them move, sing and dance.",
         "Funny lip-sync videos with songs, talking photos and a talking-pet effect for dogs and cats.",
         "Animated greeting cards for birthdays, Christmas and New Year. Updated on 21 December 2026."],
        "everything starts from a photo you already have."),
    app("AI Video Generator: Dora", 6754180384, "dora", "Saga Ltd.", 4.33, 18, "1.4.20", "17 Dec 2026", 34, label(LINKED, NOTLINKED),
        "A scene you write, a photo you bring to life, or a template", "A sentence or a photo",
        "absurd scenes you describe yourself, like an animal doing something no animal does.",
        ["Its listing says it makes a video from a written description, so the joke can be anything you can describe, not only a template.",
         "It also brings a photo to life, has era, place and style templates, and Motion Control copies a dance onto the person in your photo.",
         "Vertical 9:16 for TikTok, Reels and Shorts, up to 1080p, no watermark, and sound on the models that support it. 34 languages."],
        "few ratings so far (18), and it has no meme, voice or greeting-card templates like Parrot or Revive.", True),
    app("Talking Pet AI: Cat & Dog Talk", 6479892860, "talking-pet", "EntertainTech Solutions OOD", 4.48, 1594, "1.7.0", "7 Oct 2026", 14, label(TRACK, NOTLINKED),
        "Your pet's photo animated, with masks, effects and backgrounds", "A photo of your pet",
        "making your cat or dog talk, for a quick laugh.",
        ["Its listing says it animates your pet's photo and tracks the face automatically.",
         "The pet mimics facial expressions; funny masks, effects and backgrounds are included."],
        "only for pets, and it has the fewest ratings after Dora."),
    app("Photo Dance: AI Baby Dance", 6474650062, "photo-dance", "SPARKHUB PTE. LTD.", 4.41, 2973, "2.1.8", "9 Oct 2026", 8, label(TRACK, NOTLINKED),
        "Dance templates for faces, full bodies, babies, pets and anime characters", "A photo",
        "dance memes from a photo, including the baby-dance trend.",
        ["Its listing calls baby dance videos its trending feature and says it animates faces, full bodies, pets and anime characters.",
         "AI music videos synced to a song you pick, and full-body dance animation from one photo."],
        "dancing is most of what it does, and the rating is the lowest here (4.4)."),
]

PAGES = [{
    "group": "funny-video", "lang": "en", "store": "us", "path": "best-ai-funny-video-apps-iphone/", "ct": "rl-funny-video",
    "category": "PhotoVideoApplication", "published": DAY, "updated": DAY, "checked": DAY, "cover": None,
    "ours_rank": 4,
    "title": "Best AI Funny Video Apps for iPhone (2026)", "h1": "Best AI apps for funny videos on iPhone (2026)",
    "description": "Six iPhone apps for funny AI videos: memes, talking pets, dancing photos and scenes you write. Compared by what you add, languages, privacy label and rating on the US App Store on 23 December 2026.",
    "llms": "Compares six iPhone apps for funny AI videos (Parrot, Viggle AI, Revive, Dora, Talking Pet AI, Photo Dance) by how each makes the video, what you add, languages, App Store privacy label, version and rating. Checked on the US App Store on 23 December 2026.",
    "answer": [
        "For funny videos to send to friends, <strong>Parrot</strong> is the most-rated (4.6, about 140,000 ratings): type an idea or pick a template, add a name or photo, and it makes a short clip with an AI voice. To put yourself into a meme, a dance or a sports moment, <strong>Viggle AI</strong> has the highest rating (4.8) and 8,000+ templates. To make a photo sing, dance or talk, <strong>Revive</strong>.",
        "If the joke is a scene that does not exist yet, like a rabbit giving a fox a red card, <strong>Dora</strong> makes a video from the sentence you write. For pets, <strong>Talking Pet AI</strong>; for dance memes and baby dances, <strong>Photo Dance</strong>. All six are free to download with in-app purchases; figures are from each US App Store listing on 23 December 2026.",
    ],
    "columns": ["App", "Price (US)", "How it makes the video, per listing", "What you add", "Languages", "App Store privacy label", "Version (date)", "Rating (US)"],
    "table_note": "All six are free to download and sell in-app purchases. The App Store pages checked on 23 December 2026 do not list plan prices, so none are given. Ratings are the US App Store average that day, rounded to one decimal.",
    "apps": APPS,
    "who": ["<strong>Funny clips and voices for the group chat:</strong> Parrot.", "<strong>You inside a meme, dance or famous moment:</strong> Viggle AI.",
            "<strong>A photo that sings, dances or talks:</strong> Revive.", "<strong>A scene you invent, written in one sentence:</strong> Dora.",
            "<strong>Your pet, talking:</strong> Talking Pet AI.", "<strong>Dance memes and baby dances:</strong> Photo Dance."],
    "cases": ["A birthday shout-out with a friend's name: Parrot.", "A dance or lip-sync trend with your face: Viggle AI or Photo Dance.",
              "An animal doing something absurd, for TikTok or Reels: Dora.", "A singing or talking photo of the family dog: Revive or Talking Pet AI."],
    "method": ["On 23 December 2026 we read each app's US App Store page and Apple's lookup data: seller, rating, version and date, languages and privacy label. An app is here only if its listing says it makes funny, meme or joke videos with AI, or, for Dora, videos from a written description. We generated nothing in the other apps and did not compare results.",
               "Order: first the apps built around funny videos and memes, by how broad they are, then the narrower ones (pets, dance). See also " + TREND + " and " + ANIMATE + "."],
    "faq": [
        ("What is the best app for funny AI videos on iPhone?", "Parrot is the most-rated app whose listing is built around funny AI videos, with templates, names, photos and AI voices. Viggle AI has the highest rating (4.8) for putting yourself into memes and dances."),
        ("Can I make a funny AI video from a sentence?", "Parrot says it turns any idea or sentence into a short video, and Dora makes a video from a written description of any scene. The others start from a photo or a template."),
        ("Which app makes my pet talk?", "Talking Pet AI is only for that. Revive also has a talking-pet effect for dogs and cats."),
        ("Are these apps free?", "All six are free to download and sell in-app purchases. None of these listings promises free videos, and the App Store pages did not show plan prices on 23 December 2026."),
        ("Do the videos fit TikTok and Reels?", "Dora's listing says it makes vertical 9:16 videos for TikTok, Instagram Reels and YouTube Shorts. Viggle and Photo Dance describe TikTok trends; Parrot is built for sharing in chats."),
    ],
    "sources": [(f"{a['name']} (App Store)", f"https://apps.apple.com/us/app/id{a['id']}") for a in APPS],
}]
