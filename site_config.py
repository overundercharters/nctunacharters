"""Site settings and content for nctunacharters.com.

Edit this file (plus index.html and img/), then run:  python3 tools/build_pages.py
House rules: never show prices (link to the rates page); don't name the captain on this site;
never claim Over Under owns LOW PROFILE ("booked through Over Under Charters");
no specific open dates ("a few dates left", point to the calendar).
"""
DOMAIN = "nctunacharters.com"
SITE = "https://" + DOMAIN
SITE_NAME = "NC Tuna Charters"
LOGO_HTML = '<img src="/img/ou-mark.svg" alt="Over Under Charters" width="44" height="44">NC <span>TUNA</span> CHARTERS'
NAV = [("/#run", "The run"), ("/#trip", "The trip"), ("/#plan", "Plan your trip"), ("/#catch", "Catch"), ("/#faq", "FAQ"), ("/#book", "Book")]
SMS_BODY = "Hi%2C%20I%27m%20interested%20in%20an%20NC%20giant%20bluefin%20trip.%20Dates%3A%20%20Group%20size%3A%20"
OTHERS_HEADING = "After the NC season"
LOCATION_SUFFIX = "out of Oregon Inlet, NC"
DEFAULT_BOOK = "bahamas"              # NC & Bahamas share one calendar (book.overundercharters.com/bahamas)
BOATS_LINE = ("Every trip is a private charter for your group of up to 6 aboard LOW PROFILE, a 55' Gwaltney custom "
              "Carolina sportfish, booked through Over Under Charters. LOW PROFILE is commercially insured and fully licensed.")
DEPOSIT = {"offshore": "$500", "inshore": "$150", "bahamas": "$500 per day"}

RATES = "https://overundercharters.com/fishing-charters/daily-rates/"
BOOK_BASE = "https://book.overundercharters.com/"
TEL = "tel:+18666828862"
TEL_SHOW = "866-682-8862"
SMS_NUMBER = "+16097809890"
SMS_SHOW = "609-780-9890"
ADDRESS = "Avalon Marine Center, 701 Old Avalon Blvd, Avalon, NJ 08202"
GHL_CHAT_WIDGET = "686254b581758b27dd3bfa13"
SOCIAL = [("https://www.overundercharters.com", "overundercharters.com"),
          ("https://www.facebook.com/fishOverUnder", "Facebook"),
          ("https://www.instagram.com/fishoverunder/", "Instagram")]
PRIVACY_UPDATED = "December 12, 2026"

# Shown instead of "more trips" on this one-trip site: where LOW PROFILE goes next.
CROSS = [
    {"href": "https://catislandfishing.com/", "img": "low-profile-bahamas",
     "alt": "LOW PROFILE in the Bahamas", "hrs": "Feb", "unit": "&ndash;MAY", "name": "Bahamas, Cat Island",
     "text": "After NC, LOW PROFILE heads to Hawks Nest on Cat Island for blue marlin, wahoo, yellowfin and mahi."},
    {"href": "https://njtunacharters.com/", "img": "tuna-pair",
     "alt": "Two anglers with tuna offshore of New Jersey", "hrs": "12-22", "unit": "HRS", "name": "NJ canyon tuna",
     "text": "Summer and fall canyon trips from Avalon, NJ for bluefin, yellowfin and bigeye."},
]

TRIPS = [
    {
        "slug": "oregon-inlet-giant-bluefin-charter",
        "short": "Giant bluefin charter", "book": "bahamas",
        "hrs": "Jan", "unit": "&ndash;FEB",
        "eyebrow": "A few winter dates left",
        "depart": "Pirate's Cove Marina, Manteo, NC (Oregon Inlet)",
        "name": "Oregon Inlet Giant Bluefin Charter",
        "title": "Oregon Inlet Giant Bluefin Tuna Charter, Outer Banks NC | NC Tuna Charters",
        "desc": "Book a private giant bluefin tuna charter out of Oregon Inlet on the Outer Banks, January to February, aboard LOW PROFILE, a 55' custom Carolina, for up to 6. Departs Pirate's Cove Marina, Manteo.",
        "h1": "Oregon Inlet <em>giant</em> bluefin",
        "lede": "One full winter day on the Outer Banks, a private boat for your group, and a real shot at a bluefin bigger than anything you've caught.",
        "img": "nc-bluefin-boatside", "alt": "Giant bluefin tuna alongside the boat off the Outer Banks",
        "facts": [("Season", "January to February"), ("Departs", "Pirate's Cove, Manteo"), ("Inlet", "Oregon Inlet, NC"),
                  ("Target", "Giant bluefin tuna"), ("Group", "Private, up to 6"), ("Boat", "55' custom Carolina")],
        "intro": [
            "This is a full-day private charter for up to 6 anglers aboard LOW PROFILE, a 55' Gwaltney custom Carolina with twin 800 hp CATs. She spends the winter at Pirate's Cove Marina in Manteo, a short ride from Oregon Inlet, so most of your day goes to fishing, not running.",
            "The crew reads the conditions each morning and picks the method: trolling spreads, casting to fish feeding on top, or setting up a chunk slick. When a giant eats, everyone takes a turn. Fights on stand-up and chair gear often run an hour or longer.",
        ],
        "timeline": [("Around 7 AM", "Meet the crew on charter boat row at Pirate's Cove Marina; the captain confirms the time the evening before."),
                     ("Leaving the dock", "Cross Roanoke Sound and run out Oregon Inlet."),
                     ("On the grounds", "Look for birds, bait and fish on the sounder, then set the spread."),
                     ("Fish on", "Rotate anglers through the fight; the crew handles the leader and the release."),
                     ("About 3 to 4 PM", "Back through the inlet and at the dock, with photos of your fish.")],
        "species": ["Giant bluefin tuna", "Medium and school bluefin"],
        "fit": [
            "Anglers who want to hook the biggest fish of their life.",
            "Groups who can handle cold, raw winter days on the Atlantic.",
            "Tuna fishermen who've done the summer canyons and want the winter giants.",
        ],
        "season": "The Oregon Inlet giant bluefin season for LOW PROFILE runs from January into February, then the boat heads to the Bahamas. Winter dates are limited, so check the calendar for what's still open, or text us your flexible dates.",
        "faq": [
            ("How long is the trip?", "It's a full day. Trips usually leave around 7 AM and are back about 3 to 4 PM. The captain confirms the time the evening before based on weather and where the fish are."),
            ("Can we keep a giant?", "Bluefin rules and quotas change from season to season. Most giants are released; the captain will explain what's allowed on your date."),
            ("What if the weather is bad?", "Winter weather on the Outer Banks can change fast. The captain makes the call, usually the day before. If we cancel for weather, you can move to another date or get your deposit back."),
            ("Is there a cabin and a bathroom?", "Yes. LOW PROFILE has an enclosed salon and a head, so there's somewhere to get out of the wind between bites."),
        ],
    },
]
