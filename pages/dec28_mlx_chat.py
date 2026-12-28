"""Best MLX AI chat apps for iPhone. EN. Pinku (Saga Ltd.) is one entry among six, placed by place_ours().

Search term: "mlx" (App Store search hints, US, 28 Dec 2026: "mlx chat", "mlx studio: local ai chat").
Checked 2026-12-28: iTunes lookup (US) for the six apps (name, seller, price, rating, version, date, minimum iOS
and description). Only apps whose own listing names Apple MLX are included. What each app does comes only from
each listing's own text.
"""

DAY = "2026-12-28"


def src(cc="us"):
    return [
        ("Locally AI by LM Studio (App Store)", f"https://apps.apple.com/{cc}/app/id6741426692"),
        ("Local AI Chat Private LLM (App Store)", f"https://apps.apple.com/{cc}/app/id6754878073"),
        ("MLX-Serve (App Store)", f"https://apps.apple.com/{cc}/app/id6787603518"),
        ("MLXHub: Local AI & LLM Server (App Store)", f"https://apps.apple.com/{cc}/app/id6766485144"),
        ("MLX Studio: Local AI Chat (App Store)", f"https://apps.apple.com/{cc}/app/id6757399038"),
        ("MLX Workbench: Local LLM Chat (App Store)", f"https://apps.apple.com/{cc}/app/id6755789186"),
    ]


EN = {
    "group": "mlx-chat", "lang": "en", "store": "us", "cover": None,
    "path": "best-mlx-ai-chat-apps-iphone/",
    "ct": "rl-mlx-chat",
    "category": "Productivity",
    "published": DAY, "updated": DAY, "checked": DAY,
    "title": "Best MLX AI Chat Apps for iPhone (2026)",
    "h1": "Best MLX AI chat apps for iPhone (2026)",
    "description": "Six iPhone apps whose listings say they run AI chat with Apple's MLX framework on the device: models, offline use, price and ratings. Checked on the App Store on 28 December 2026.",
    "llms": "Compares six iPhone AI chat apps whose listings name Apple MLX (Locally AI, Pinku, MLX-Serve, MLXHub, MLX Studio and MLX Workbench) by models, offline use, price, rating and version. Checked on the US App Store on 28 December 2026.",
    "answer": [
        "Locally AI by LM Studio is the most-rated iPhone chat app whose listing says it is powered by Apple MLX, with about 2,230 ratings at 4.7 and models such as Llama, Gemma, Qwen and DeepSeek, offline and with no login. The other five are far smaller: MLX-Serve (4.6, 11 ratings), MLXHub (4.3, 15), Pinku (4.7, 13), MLX Studio (3.0, 3) and MLX Workbench (no ratings yet).",
        "MLX is Apple's open-source machine-learning framework for Apple silicon, so these apps run the model on your phone's GPU instead of a server. Every figure below is from each app's own US App Store listing on 28 December 2026.",
    ],
    "columns": ["App", "What the listing says about MLX and models", "Price (US)", "Rating (US)", "Best for"],
    "table_note": "Price and rating are from the US App Store as of Dec 28, 2026. \"Free\" means free to download; plan prices are shown only where the listing text states them. What each app offers comes from each app's own description, and we did not test the apps. Ratings are rounded to one decimal.",
    "apps": [
        {
            "name": "Pinku: Local AI Chat Private LLM", "id": 6754878073, "anchor": "pinku", "ours": True,
            "developer": "Saga Ltd.",
            "row": ["Runs 12 open models (Qwen3, Llama 3.2, Gemma, SmolLM3, LFM2.5) with Apple MLX on the device's GPU", "Free to download; the AI models need Pinku Pro (yearly with a free trial, or one-time lifetime)", "4.7 (13 ratings)", "A model list sized for phones, with offline chat on iPhone and Mac"],
            "best_for": "a fixed list of small open models with no account.",
            "facts": [
                "The listing says inference happens on your device's GPU with Apple MLX, with no account, no server and no telemetry on your chats, and that chat works offline once a model is downloaded.",
                "It lists 12 open models, 4-bit or 8-bit, from Qwen3 0.6B (0.4 GB) to Qwen3 8B (4.7 GB), including Llama 3.2, Gemma 3n and Gemma 4 E2B, SmolLM3 and LFM2.5, and says it only lists the models your device has enough memory for.",
                "It lists attaching a PDF or text file, editing a sent message, regenerating answers, Siri and Shortcuts, 34 app languages, and in Pro, photos read by Gemma 4 E2B, on-device voice dictation and read aloud.",
                "It says using the AI models requires Pinku Pro. Version 1.5.12 (24 Dec 2026), iOS 18.6 or later with Metal 3, or a Mac with Apple silicon, rated 17+.",
            ],
            "limits": "the models are small, and chat needs a Pro purchase.",
        },
        {
            "name": "Locally AI by LM Studio", "id": 6741426692, "anchor": "locally-ai",
            "developer": "Element Labs Inc",
            "row": ["Powered by Apple MLX; runs Llama 3.2, Gemma 2 and 3, Qwen 3, DeepSeek and more", "Free to download; plan prices not in the listing", "4.7 (2,228 ratings)", "The best-known option, with image analysis"],
            "best_for": "the most-reviewed MLX chat app, with a wide choice of models.",
            "facts": [
                "The listing says it runs AI models like Llama, Gemma, Qwen and more on iPhone and iPad, offline, with no login and no data collection, and that it is powered by Apple MLX.",
                "It names Llama 3.2, Google Gemma 2 and 3, Qwen 3 and DeepSeek among the supported models and lists chat, analyzing images and creating text.",
                "Version 1.67.0 (4 Nov 2026), iOS 18.1 or later, rated 12+.",
            ],
            "limits": "the listing is short and does not state plan prices.",
        },
        {
            "name": "MLX-Serve", "id": 6787603518, "anchor": "mlx-serve",
            "developer": "David Dalcu",
            "row": ["Runs on the iPhone with Apple MLX and the Metal GPU; chat with Gemma 4", "Free to download; plan prices not in the listing", "4.6 (11 ratings)", "An on-device studio with calls, images and music"],
            "best_for": "one app that chats, calls, draws and generates music on the phone.",
            "facts": [
                "The listing calls it a private AI studio that runs entirely on your iPhone, with no account, no subscription and no tracking, running 100% on-device with Apple MLX and the Metal GPU.",
                "It lists chat with open language models (Google Gemma 4), some that understand photos, a Call mode that is transcribed on the device and read back aloud, image generation with FLUX.2, voice cloning from about eight seconds of your voice, and locally generated music.",
                "It says the network is used only to download the models you choose from Hugging Face. Version 1.4.0 (27 Nov 2026), iOS 26.2 or later, rated 12+.",
            ],
            "limits": "it needs iOS 26.2 and a large download (about 277 MB for the app alone).",
        },
        {
            "name": "MLXHub: Local AI & LLM Server", "id": 6766485144, "anchor": "mlxhub",
            "developer": "Juan Colilla",
            "row": ["Local chat on iPhone and iPad; open-weight language and vision models, and a local network server", "Free to download; MLXHub Plus adds features, price not in the listing", "4.3 (15 ratings)", "Voice, tools and bigger models on newer devices"],
            "best_for": "voice mode, tools and an iPhone that doubles as a local server.",
            "facts": [
                "The listing says the AI lives on your iPhone and iPad even without internet, with voice mode transcribed on the device, memory you control and image creation on the device, free up to 512 px and up to 1280 px with Plus.",
                "It says you can download open-weight language and vision models, that supported MoE models load their experts from storage so a 35B MoE runs on an iPhone 17 Pro Max, and that capacity depends on your device.",
                "It lists tools for your calendar, reminders, Health data, photos and music that you authorize, and turning the phone into a server for your local network.",
                "Version 2.4.1 (22 Dec 2026), iOS 26.0 or later, rated 9+.",
            ],
            "limits": "it needs iOS 26, and some features need MLXHub Plus.",
        },
        {
            "name": "MLX Studio: Local AI Chat", "id": 6757399038, "anchor": "mlx-studio",
            "developer": "Aleonis Teknoloji Limited Sirketi",
            "row": ["15+ pre-configured MLX models, plus Apple Intelligence on iOS 26", "Free to download; plan prices not in the listing", "3.0 (3 ratings)", "iPhone, iPad and Mac, with models you can import on Mac"],
            "best_for": "a Mac and iPhone app that can also use Apple Intelligence.",
            "facts": [
                "The listing says the AI runs entirely on your device, with no account and no cloud AI, and that you can choose from 15+ pre-configured MLX models or import a compatible model from Hugging Face on a Mac.",
                "On iOS 26 or later it can use Apple Intelligence with no download and switch between it and MLX models.",
                "It lists voice mode, image questions with vision models, image generation (SD Turbo on iPhone and iPad with 6 GB RAM or more, FLUX on Mac) and memory.",
                "Version 1.1.1 (12 Dec 2026), iOS 17.0 or later, rated 9+.",
            ],
            "limits": "only 3 ratings, so treat the score as early.",
        },
        {
            "name": "MLX Workbench: Local LLM Chat", "id": 6755789186, "anchor": "mlx-workbench",
            "developer": "Costantino Pistagna",
            "row": ["Open models (Qwen, Llama, Gemma, Mistral, Phi) with Apple's MLX; can also use your Mac's models", "Free to download; the listing mentions MLX Workbench Pro, price not stated", "No ratings yet", "Using your Mac's bigger models from the iPhone"],
            "best_for": "reaching the large models on your own Mac from your iPhone.",
            "facts": [
                "The listing says it is a private AI chat on your own devices with open models and Apple's MLX framework, with no cloud AI, no account and no subscription, working offline once a model is on the device.",
                "It lists using your Mac's models on iPhone and iPad, paired once with a QR code and encrypted with no server in between.",
                "It lists PDFs and text files, photos, links and voice, editing and regenerating replies, and exporting a chat as Markdown, JSON or a ChatGPT-style archive.",
                "Version 1.2.3 (22 Dec 2026), iOS 18.6 or later, rated 4+.",
            ],
            "limits": "it has no ratings yet, and the full experience assumes you own a Mac.",
        },
    ],
    "who": [
        "<strong>You want the most-reviewed MLX chat app:</strong> Locally AI by LM Studio.",
        "<strong>You want a short list of small models on iPhone and Mac:</strong> Pinku.",
        "<strong>You want chat, calls, images and music in one app:</strong> MLX-Serve.",
        "<strong>You want voice, tools and a local server:</strong> MLXHub.",
        "<strong>You want Apple Intelligence and MLX models together:</strong> MLX Studio.",
        "<strong>You want your Mac's big models on the iPhone:</strong> MLX Workbench.",
    ],
    "cases": [
        "Chatting offline on a plane (every app here says it works offline once a model is downloaded).",
        "Keeping chats off a server (all six say the model runs on the device).",
        "Asking about a photo (Pinku in Pro, Locally AI, MLX-Serve, MLXHub, MLX Studio, MLX Workbench).",
        "Using a bigger model than the phone can hold (MLX Workbench through your Mac).",
    ],
    "method": [
        "On 28 December 2026 we searched the US App Store for the phrases the App Store suggests for \"mlx\", kept apps whose own description names Apple MLX for running a chat model on the device, and looked up six with Apple's lookup data (name, seller, price, rating, version, date, minimum iOS and description).",
        "We did not install or test the apps. What each one does is what its listing says. Apps are ordered by rating, highest first, and by number of ratings when the rounded rating is the same; apps with fewer than 10 ratings and apps with none go last.",
        "Prices are only what a listing's text states. Content and availability change by country and can change after the checked date.",
    ],
    "faq": [
        ("What is MLX?",
         "MLX is Apple's open-source machine-learning framework for Apple silicon. Apps that use it run a language model on the phone's GPU, which is why their listings say chat works offline after the model is downloaded."),
        ("What is the best MLX AI chat app for iPhone?",
         "Locally AI by LM Studio has by far the most ratings, about 2,230 at 4.7, and its listing says it is powered by Apple MLX. The others are newer: MLX-Serve (4.6, 11 ratings), Pinku (4.7, 13), MLXHub (4.3, 15), MLX Studio (3.0, 3) and MLX Workbench (no ratings)."),
        ("Do MLX chat apps work without internet?",
         "Their listings say so once a model is downloaded. You need a connection to download a model, and MLX-Serve and Pinku say they use the network for downloads and, in Pinku's case, purchases, not for your chats."),
        ("Which iPhone do I need?",
         "It varies: MLX Studio lists iOS 17 or later, Locally AI iOS 18.1, MLX Workbench and Pinku iOS 18.6, MLXHub iOS 26.0 and MLX-Serve iOS 26.2. Larger models need more memory, and Pinku says it only lists models your device can run."),
        ("Are MLX chat apps free?",
         "All six are free to download. Some, such as Pinku, require a paid plan to use the models, and several others mention paid extras without stating a price, so check each payment sheet."),
    ],
    "sources": src("us"),
}

PAGES = [EN]
