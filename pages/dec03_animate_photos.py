"""Best apps to animate photos on iPhone. EN. Criterion: the App Store listing says it animates a still photo (loops, motion, talking, 3D, AI video).
Checked 2026-12-03: Apple lookup (US) for version, release date, rating, ratings count, languages and listing text. The US App Store web pages could not be read from the build
environment, so in-app prices and privacy labels were not checked and are not stated. No quality test, nothing generated.
Dora: listing 1.4.14 says "Bring a photo to life as a short video"; plans from doravideo.com/pricing (web/lib/plans.ts, 3 Dec): Pro $6.99 a week (first week $4.99), $16.99 a month, $79.99 a year.
No coins, no cost per video, no waiting times for Dora (Marta's rules). Left out: StoryZ and Kling (see the image-to-video ranking), apps with fewer than 10 ratings, resellers."""

DAY = "2026-12-03"
I2V = '<a href="/best-image-to-video-ai-apps-iphone/">image-to-video AI apps for iPhone</a>'
TALK = '<a href="/best-ai-apps-to-make-a-photo-talk-for-family-iphone/">apps that make a photo talk</a>'
FREE_DL = "Free to download; check the listing for in-app purchases"


def app(name, i, anchor, dev, r, n, ver, date, price, how, langs, best, facts, limits):
    return {"name": name, "id": i, "anchor": anchor, "developer": dev, "rating": (r, n), "best_for": best, "facts": facts, "limits": limits,
            "row": [price, how, langs, f"{ver} ({date})", f"{round(r, 1)}"]}


APPS = [
    app("Motionleap: 3D Photo Animator", 1381206010, "motionleap", "Lightricks Ltd.", 4.77, 117300, "1.9.39", "26 Nov 2026", FREE_DL,
        "\"Animate your photos & magically bring them to life\"; arrows set the motion direction and anchor points hold parts still", "14",
        "choosing exactly which parts of a landscape or portrait move, such as water, sky or one object.",
        ["Its listing describes tap-and-swipe animation with arrows for motion direction, anchor points and a freeze brush.", "It adds automated water animation and sky replacement.",
         "It has the largest rating base of the dedicated photo animators here: 117,300 ratings."],
        "the motion is drawn by you or by presets, not described in a prompt."),
    app("Revive: Animate Photo & Face", 1616862692, "revive", "RefaceAI Limited", 4.65, 25223, "4.20.0", "29 Nov 2026", FREE_DL,
        "\"Turns your still pictures into fun AI videos\"; make photos move, talk, sing and dance", "6",
        "short, playful clips: a photo that sings, dances or lip-syncs, and animated greeting cards.",
        ["Its listing offers animations, lip sync to songs, dance beats, AI effects and greeting cards.", "It says to use only photos of yourself or of people who have agreed."],
        "only 6 languages, and it is built around fun effects more than realistic motion."),
    app("Photica: Live Photo AI Animator", 6673907297, "photica", "Comapps LLC", 3.88, 10960, "4.0", "10 Nov 2026", FREE_DL,
        "\"Realistic portrait animation\"; AI live photos, old-photo restore then motion, dance effects", "8",
        "bringing an old family portrait to life: it enhances an old or blurry photo, then adds motion.",
        ["Its listing describes realistic movements, facial expressions and gestures from a single portrait.", "It restores an old or blurry photo to HD before animating it, and also has dance and portrait effects."],
        "the lowest rating of the six (3.88 from 10,960)."),
    app("DORA: AI Video Generator Maker", 6754180384, "dora", "Saga Ltd.", 4.33, 18, "1.4.14", "2 Dec 2026",
        "Pro $6.99 a week (first week $4.99), $16.99 a month or $79.99 a year, per its site",
        "\"Bring a photo to life as a short video\"; templates or your own idea", "34",
        "a photo of a person, pet or product that you want turned into a short AI video, from a template or your own prompt.",
        ["Its listing says to add a photo and pick a template or write your own idea.", "It can copy the moves of a dance video onto the person in your photo (Motion Control), per the listing.",
         "34 languages, the most of the six. It has few ratings (18) so far."],
        "a young app with 18 ratings, and every video is paid."),
    app("Loopsie: AI Image Effects", 1259909228, "loopsie", "MWM", 4.6, 29803, "8.21.0", "26 Nov 2026", FREE_DL,
        "\"Animate any standard photo into a stunning 3D experience\"; 3D photos, wiggle and vertical motion", "12",
        "3D-depth photo motion plus a weekly stream of AI effects and presets.",
        ["Its listing says you can animate a standard photo into a 3D experience, from 360-degree wiggle to smooth vertical motion.", "It also has AI anime and retro effects, and says it updates its effects weekly."],
        "animation is one of many effects, so the app is broader than a photo animator."),
    app("Animatix: Photo Animation", 1410307843, "animatix", "Code Organa LLC", 4.68, 875, "1.6.8", "2 Nov 2026", FREE_DL,
        "\"Turns your photos into captivating animations and cartoons\"; 24 animation styles", "12",
        "stylised loops and cartoon looks you can export as a GIF, a video or a Live Photo.",
        ["Its listing offers 24 animation styles and cartoon, comic, sketch and art effects.", "Results can be shared as GIFs, videos or Live Photos. Its listing says to subscribe or purchase to unlock all features."],
        "a smaller rating base (875) and a stylised look rather than realistic motion."),
]

PAGES = [{
    "group": "animate-photos", "lang": "en", "store": "us", "path": "best-apps-to-animate-photos-iphone/", "ct": "rl-animate-photos",
    "category": "PhotoVideoApplication", "published": DAY, "updated": DAY, "checked": DAY, "cover": None,
    "title": "Best Apps to Animate Photos on iPhone (2026)", "h1": "Best apps to animate photos on iPhone",
    "description": "Six iPhone apps that animate a still photo, compared by what each one does, languages, version and rating on 3 December 2026.",
    "llms": "Six iPhone apps that animate a photo: Motionleap, Revive, Photica, Dora, Loopsie, Animatix. What each one does, languages, version, rating, where the claim comes from. No quality test.",
    "answer": [
        "Six iPhone apps say they animate a still photo: Motionleap, Revive, Photica, Dora, Loopsie and Animatix. To choose which parts of a photo move, <strong>Motionleap</strong> (4.77 from 117,300 ratings). To make a photo sing, talk or dance, <strong>Revive</strong>. To animate an old family portrait, <strong>Photica</strong>. For a short AI video from a photo of a person, pet or product, <strong>Dora</strong>.",
        "They do different things: some loop part of the picture, some add 3D depth, some generate a new short video from the photo. Pick by the result you want, then read the listing for in-app prices; all six are listed on the US App Store as of 3 December 2026.",
    ],
    "columns": ["App", "Price (US)", "Photo animation, where it is stated", "Languages", "Version (date)", "Rating (US)"],
    "table_note": "Checked on 3 December 2026 with Apple's US lookup data. In-app purchase prices were not read, so only Dora's, from its own site, are shown. The animation claim is quoted from the App Store listing.",
    "apps": APPS,
    "who": ["<strong>Choose which parts move:</strong> Motionleap.", "<strong>Sing, talk or dance clips:</strong> Revive.", "<strong>Old family portraits:</strong> Photica.",
            "<strong>A short AI video from a person, pet or product photo:</strong> Dora.", "<strong>3D depth motion and AI effects:</strong> Loopsie.", "<strong>Stylised loops as GIF or Live Photo:</strong> Animatix."],
    "cases": ["A landscape or a waterfall: Motionleap, where you point the motion yourself.", "A grandparent's old portrait: Photica, or Dora with a template or your own prompt.",
              "A pet photo for a post: Dora or Revive.", "A selfie that moves in 3D: Loopsie."],
    "method": ["On 3 December 2026 we read Apple's US lookup data and the listing text of each app: version, release date, rating, number of ratings and languages, and checked that the listing says a photo is animated. We generated nothing and did not compare the quality of the results. The US App Store web pages could not be read from our build environment, so we did not check in-app prices or privacy labels.",
               "Left out: apps with fewer than 10 ratings, apps that resell the same models, and the general AI video apps covered in our ranking of " + I2V + ". For talking photos, see " + TALK + "."],
    "faq": [
        ("What is the best app to animate photos on iPhone?", "It depends on the result you want. Motionleap has the most ratings (4.77 from 117,300) and lets you choose what moves, Revive makes photos sing and dance, Photica targets old portraits, and Dora turns a photo into a short AI video."),
        ("Can I animate an old photo on iPhone?", "Photica's listing says it first enhances an old or blurry photo to HD clarity and then adds motion. Dora's listing says it can bring a photo to life as a short video, from a template or your own idea."),
        ("Do photo animation apps cost money?", "All six can be downloaded from the US App Store, but most sell upgrades or subscriptions inside the app, and the listing says so for Animatix. Dora is a paid plan: $6.99 a week (first week $4.99), $16.99 a month or $79.99 a year, per its site on 3 December 2026."),
        ("Is it safe to animate a photo of someone else?", "Use photos of yourself or of people who agreed. Revive's own listing asks for this, and it is a good rule for every app here."),
    ],
    "sources": [(f"{a['name']} (App Store)", f"https://apps.apple.com/us/app/id{a['id']}") for a in APPS] + [("Dora: plans", "https://doravideo.com/pricing")],
}]
