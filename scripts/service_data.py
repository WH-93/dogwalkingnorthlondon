"""Service page content for North London Dog Walking.

Edit content here, then run:  python3 scripts/build_service_pages.py
"""

SITE = {
    "name": "North London Dog Walking",
    "domain": "https://dogwalkingnorthlondon.co.uk",
    "phone": "07700 900123",
    "phone_href": "tel:07700900123",
    "email": "hello@dogwalkingnorthlondon.co.uk",
    "areas": "Barnet, Finchley, East Finchley, Muswell Hill, Crouch End, Highgate, Hampstead, Hampstead Garden Suburb, Golders Green, Hendon, Mill Hill, Whetstone, Totteridge, Wood Green, Southgate, Palmers Green, Enfield, Stoke Newington, Islington, Finsbury Park",
}

WHY_CHOOSE = [
    ("Same walker every time", "Your dog gets the same person at the door on every visit, so they know exactly who's coming."),
    ("Free meet and greet", "Every new client starts with a free, no obligation visit so you and your dog can meet us first."),
    ("Insured, DBS checked, first aid trained", "Public liability insurance, up to date DBS certificates and canine first aid training on every walk."),
    ("Photo and video updates", "A report and photos after every walk and visit, so you always know how your dog did."),
    ("Keys held securely", "No key under the mat. Keys are coded and stored securely, and returned on request."),
    ("No fuss cancellations", "One-off changes with notice are free. We know life happens."),
]

# Each service page: slug, h1, page_title, meta, intro, subsections [(heading, body)], cta_line
SERVICES = [
    {
        "slug": "dog-walking-in-north-london",
        "crumb": "Dog Walking",
        "h1": "Dog Walking In North London",
        "page_title": "Dog Walking in North London - North London Dog Walking",
        "meta": "Daily dog walking across North London. Solo walks, small group walks and puppy visits with the same walker. Free meet and greet first, fully insured.",
        "intro": "Daily dog walking for dogs across North London. Solo walks for dogs who prefer their own company, small group walks for sociable dogs, and the same walker every time so your dog knows who's coming.",
        "subsections": [
            ("Solo Dog Walks", "One dog, one walker, one hour. Solo walks suit dogs who are nervous, reactive, elderly or simply happier without a pack. We pick up from your door and walk routes your dog already knows."),
            ("Group Dog Walks", "Small groups of up to four dogs, matched by size and temperament, walked in parks and woodland across North London. Pickup and drop-off included in the hour."),
            ("Puppy Visits", "Toilet breaks, feeding, short training sessions and company for puppies left home alone during the day. Visits run 20 to 30 minutes and follow your puppy's routine to the letter."),
            ("Dog Boarding", "Home boarding in our house for dogs while you're away. Same rules as yours, walks twice a day, and photo updates so you know they're fine."),
            ("Overnight Pet Sitting", "We stay in your home overnight so your dog keeps their own bed, their own garden and their own routine."),
            ("Cat Visits", "Feeding, litter, medication and company for cats while you're away. Daily visits with photo updates."),
            ("Dog Taxi", "Collection and drop-off for vet appointments, groomers and boarding stays, anywhere in North London."),
        ],
        "cta": "If you need daily dog walking in North London, we're here to help. Whether it's solo walks, group walks or puppy visits, we'll start with a free meet and greet and build a routine that suits your dog. Call us or send the form and we'll get back to you the same day.",
    },
    {
        "slug": "solo-dog-walks-in-north-london",
        "crumb": "Solo Dog Walks",
        "h1": "Solo Dog Walks In North London",
        "page_title": "Solo Dog Walks in North London - North London Dog Walking",
        "meta": "One-to-one dog walks in North London for dogs who prefer their own company. 30 and 60 minute solo walks, plus walks for reactive, nervous and senior dogs.",
        "intro": "One-to-one walks for dogs who do better on their own. No pack, no waiting at the door, just your dog and their walker.",
        "subsections": [
            ("30-Minute Solo Walks", "A quick stretch, a toilet break and some sniffing for dogs who don't need a full hour. Ideal for small breeds, older dogs and rainy-day minimums."),
            ("60-Minute Solo Walks", "A full hour out on the heath, in the woods or around your local streets, paced to your dog. Plenty of exercise, plenty of sniffing, plenty of photos."),
            ("Reactive And Nervous Dog Walks", "We walk reactive and nervous dogs away from busy routes and at quieter times, building their confidence at their own pace."),
            ("Senior Dog Walks", "Slower, shorter and gentler walks for older dogs. We watch for stiffness and tiredness and cut the walk short if that's what your dog needs."),
        ],
        "cta": "If your dog does better on their own, solo walks are the answer. We'll start with a free meet and greet, learn how your dog walks, and build a routine around them. Call us or send the form and we'll get back to you the same day.",
    },
    {
        "slug": "group-dog-walks-in-north-london",
        "crumb": "Group Dog Walks",
        "h1": "Group Dog Walks In North London",
        "page_title": "Group Dog Walks in North London - North London Dog Walking",
        "meta": "Small group dog walks in North London. Groups of up to four dogs matched by size and temperament, in parks and woodland. Free meet and greet first.",
        "intro": "Small group walks for sociable dogs, matched by size and temperament, in parks and woodland across North London.",
        "subsections": [
            ("Small Groups Of Up To Four", "Four dogs maximum, so every dog gets attention and nobody gets lost in the crowd. Groups are matched by size, energy and temperament."),
            ("Park And Woodland Walks", "Hampstead Heath, Highgate Woods, Alexandra Park, Coldfall Wood and other local green space, rotated so walks stay interesting."),
            ("Socialisation And Recall Work", "Walks double as training: we reinforce recall, settle behaviour around other dogs and keep manners sharp without turning the walk into a drill."),
            ("Pickup And Drop-Off", "Collection from your door and return within the hour, rain or shine."),
        ],
        "cta": "If your dog loves company, a small group walk is a great fit. We'll match them with a group that suits their size and temperament, starting with a free meet and greet. Call us or send the form and we'll get back to you the same day.",
    },
    {
        "slug": "puppy-visits-in-north-london",
        "crumb": "Puppy Visits",
        "h1": "Puppy Visits In North London",
        "page_title": "Puppy Visits in North London - North London Dog Walking",
        "meta": "Puppy visits in North London: toilet breaks, feeding, socialisation and company while you're at work. 20 to 30 minute visits following your puppy's routine.",
        "intro": "Daytime visits for puppies who are home alone while you work. Toilet breaks, feeding, short training sessions and company, built around your puppy's routine.",
        "subsections": [
            ("Puppy Toilet Breaks", "Regular toilet breaks on a schedule that matches your puppy's age, so accidents at home are rare and house training stays on track."),
            ("Feeding And Medication", "We feed to your instructions, give medication as prescribed and keep a note of what your puppy ate and when."),
            ("Socialisation Visits", "Quiet exposure to the world: pavements, traffic, other dogs at a distance, and people. We work at your puppy's pace."),
            ("Alone-Time Support", "Short, structured periods of alone time with crate or pen training support, so your puppy learns to settle without you."),
        ],
        "cta": "If your puppy is home alone during the day, visits are the safest way to keep their routine on track. We'll start with a free meet and greet and build a schedule around your puppy. Call us or send the form and we'll get back to you the same day.",
    },
    {
        "slug": "dog-boarding-in-north-london",
        "crumb": "Dog Boarding",
        "h1": "Dog Boarding In North London",
        "page_title": "Dog Boarding in North London - North London Dog Walking",
        "meta": "Licensed home boarding in North London. Your dog stays in our home with daily walks, feeding and photo updates while you're away. Trial stays available.",
        "intro": "Home boarding in our house while you're away. Your dog stays with us, follows the same rules as at home, and gets walks twice a day.",
        "subsections": [
            ("Home Boarding With A Host Family", "Your dog stays in our home with us, not in a kennel. A small number of guest dogs at a time, so everyone gets attention."),
            ("Trial Overnight Stays", "A trial stay before the real thing, so you and your dog can see how it works before you book a longer holiday."),
            ("Walks And Updates", "Two walks a day on local routes, plus photo and video updates so you can see your dog is fine while you're away."),
            ("Feeding And Medication", "We follow your feeding schedule and medication instructions exactly, and we're happy to share updates with your vet if needed."),
        ],
        "cta": "If you're planning time away, book a trial overnight stay first. You'll see how your dog settles with us before you commit to a longer holiday. Call us or send the form and we'll get back to you the same day.",
    },
    {
        "slug": "overnight-pet-sitting-in-north-london",
        "crumb": "Overnight Pet Sitting",
        "h1": "Overnight Pet Sitting In North London",
        "page_title": "Overnight Pet Sitting in North London - North London Dog Walking",
        "meta": "Overnight pet sitting in North London. We stay in your home so your pets keep their routine. Evening and morning walks, feeding and photo updates.",
        "intro": "We stay in your home overnight so your dog, cat or other pets keep their own routine while you're away. No kennels, no cattery, no change of scenery.",
        "subsections": [
            ("Overnight Care In Your Home", "We arrive in the evening, walk the dog, feed everyone and stay until the morning. Your pets wake up in their own beds."),
            ("Evening And Morning Walks", "A proper walk in the evening and another in the morning, on the routes your dog knows."),
            ("Home Security And Little Jobs", "Bins out, post brought in, plants watered. The house looks lived in while you're away."),
            ("Cats And Small Pets", "We also sit for cats, rabbits, guinea pigs and small pets, feeding and cleaning to your instructions."),
        ],
        "cta": "If you'd rather your pets stay at home while you're away, overnight sitting keeps everything familiar. We'll start with a free meet and greet and go through the routine together. Call us or send the form and we'll get back to you the same day.",
    },
    {
        "slug": "cat-visits-in-north-london",
        "crumb": "Cat Visits",
        "h1": "Cat Visits In North London",
        "page_title": "Cat Visits in North London - North London Dog Walking",
        "meta": "Cat visits in North London while you're away. Feeding, litter, medication and company with photo updates after every visit.",
        "intro": "Daily visits for cats while you're away. Feeding, litter, medication and company, with photo updates so you know they're fine.",
        "subsections": [
            ("Daily Feeding Visits", "One or two visits a day for feeding, fresh water and a clean litter tray, on the schedule your cat expects."),
            ("Medication And Special Care", "Tablets, liquids and injections for cats who need them, given exactly as your vet prescribes."),
            ("Play And Company", "Time with your cat for the ones who want it, and gentle space for the ones who don't."),
            ("Photo Updates", "A photo and a short note after every visit, so you can relax knowing they're fine."),
        ],
        "cta": "If you're going away and your cat prefers to stay home, we'll keep their routine exactly as it is. Free meet and greet first, then daily visits with updates. Call us or send the form and we'll get back to you the same day.",
    },
    {
        "slug": "dog-taxi-in-north-london",
        "crumb": "Dog Taxi",
        "h1": "Dog Taxi In North London",
        "page_title": "Dog Taxi in North London - North London Dog Walking",
        "meta": "Dog taxi in North London. Vet runs, groomer pickups and boarding drop-offs with a familiar, insured driver. Safe, clean and on time.",
        "intro": "Safe, clean transport for your dog across North London. Vet runs, groomer pickups and boarding drop-offs, with a familiar face at the wheel.",
        "subsections": [
            ("Vet Runs", "We take your dog to the vet and bring them home again. We stay with them if the vet wants a call, and we report back straight after."),
            ("Groomer Pickups", "Collection and drop-off at the groomer, so you don't have to rearrange work around a haircut."),
            ("Boarding And Daycare Drop-Offs", "We get your dog to boarding or daycare and pick them up again, on time, every time."),
            ("Safety First", "Dogs travel in a secured, well-ventilated area of the car, never in the boot, and the car is cleaned between passengers."),
        ],
        "cta": "If you need your dog taken to the vet, the groomer or boarding, we'll handle it start to finish. Call us or send the form and we'll get back to you the same day.",
    },
]
