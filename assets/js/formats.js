// Infinch business categories and uses. Edit here and every page updates.
// use: [key, name, typical size, one-line description, minimum outlet area (sq ft), flags]
// Sizes run from about 50 sq ft to 4,000 sq ft. Nothing that needs fire, welding or LPG cylinders is listed.
// flags: "flame" = cooking business: electric appliances only (induction, electric griddle, microwave), no LPG or open flame
//        "other" = the catch-all "Others" entry of a category (not counted as a business type)
window.CATEGORIES = [
  { key: "logistics", name: "Logistics & Warehousing", icon: "box", img: "/assets/img/c-logistics.jpg?v=3",
    blurb: "Storage, fulfilment and last-mile delivery from road-side sites with truck access.",
    gives: ["Wide entry and exit for vans and trucks", "Open paved land for loading and staging", "Round-the-clock staffed premises", "Highway and main-road frontage"],
    uses: [
      ["warehousing", "Warehousing", "1,000+ sq ft", "Store stock close to highways and towns.", 1000],
      ["dark-store", "Dark store", "500–1,000 sq ft", "Quick-commerce fulfilment minutes from homes."],
      ["logistics-hub", "Logistics hub", "1,000+ sq ft", "Sort, stage and dispatch parcels with truck access.", 1000],
      ["cross-dock", "Cross-dock & transit point", "1,000+ sq ft", "Move goods between vehicles without long storage.", 1000],
      ["parcel-pickup", "Parcel pickup point", "50–200 sq ft", "A staffed counter to collect and return orders."],
      ["parcel-lockers", "Smart parcel lockers", "20–60 sq ft", "Self-service lockers open round the clock."],
      ["fleet-parking", "Truck & fleet parking", "1,000+ sq ft", "Guarded parking for trucks, buses and vans.", 1000],
      ["container-yard", "Container & material yard", "500–1,000 sq ft", "Park a storage container or keep material in a secured yard.", 500],
      ["highway-hub", "Highway dark store & hub", "1,000–4,000 sq ft", "A large fulfilment or sorting hub on a highway outlet, with truck access.", 1000],
      ["returns-centre", "Returns & exchange centre", "200–500 sq ft", "Collect, check and repack e-commerce returns."],
      ["cold-room", "Cold room (electric)", "200–1,000 sq ft", "Plug-in cold storage for dairy, pharma and fresh produce.", 200],
      ["mini-godown", "Distributor mini-godown", "300–1,000 sq ft", "Stock point for FMCG, beverage and packaged-goods distributors.", 300],
      ["logistics-other", "Others", "Any size", "Business not listed here? Tell us what you need and we will match a space.", 0, "other"]
    ] },
  { key: "ev", name: "EV & Clean Mobility", icon: "bolt", img: "/assets/img/c-ev.jpg?v=3",
    blurb: "Charging and battery swapping where riders and drivers already stop.",
    gives: ["Dedicated power supply with room for a load upgrade", "Canopy cover and CCTV", "Delivery riders already stop at fuel stations", "Equipment sited away from the dispensing area as per norms"],
    uses: [
      ["ev-charging", "EV charging bay", "2–10 bays", "Fast chargers for cars, autos and fleets."],
      ["battery-swap", "Battery swap cabinet", "10–30 sq ft per cabinet", "Compact cabinets where e-bike riders swap batteries in a minute."],
      ["swap-station", "Battery swap station", "100–300 sq ft", "A larger swap point for e-rickshaw and delivery fleets."],
      ["ev-rental", "E-bike rental & service point", "100–300 sq ft", "Rent, park and service electric two-wheelers."],
      ["ev-other", "Others", "Any size", "Business not listed here? Tell us what you need and we will match a space.", 0, "other"]
    ] },
  { key: "food", name: "Food & Beverage", icon: "cup", img: "/assets/img/c-food.jpg?v=3",
    blurb: "Feed the steady stream of travellers, drivers and locals who stop every day.",
    gives: ["Steady footfall from refuelling customers", "Drinking water and restrooms on site", "Parking right at the door", "Visibility from the main road"],
    uses: [
      ["cafe", "Café & coffee bar", "150–500 sq ft", "Coffee, tea and light bites for people on the move."],
      ["tea-snacks", "Tea & snack counter", "50–150 sq ft", "A quick counter for tea, coffee and packaged snacks."],
      ["qsr", "Quick-service restaurant", "300–1,000 sq ft", "Branded fast food with seating or takeaway.", 0, "flame"],
      ["dhaba", "Highway dhaba", "500–1,000 sq ft", "A sit-down meal stop for drivers and families.", 500, "flame"],
      ["bakery", "Bakery & sweet shop", "150–500 sq ft", "Fresh bakes, sweets and gift boxes."],
      ["dessert", "Ice-cream & dessert parlour", "100–300 sq ft", "Ice-cream, shakes and desserts."],
      ["juice-bar", "Juice & beverage bar", "50–200 sq ft", "Fresh juices, shakes and cold drinks."],
      ["cloud-kitchen", "Cloud kitchen", "300–1,000 sq ft", "A delivery-only kitchen close to customers.", 300, "flame"],
      ["sweet-shop", "Sweet shop (mithai)", "150–500 sq ft", "Sweets, namkeen and gift boxes made off site and sold here."],
      ["namkeen", "Namkeen & packaged snacks store", "100–300 sq ft", "Branded snacks, biscuits and cold drinks."],
      ["food-court", "Food court", "1,000–3,000 sq ft", "Several food counters with shared seating on a large outlet.", 1000, "flame"],
      ["water-point", "Packaged water & beverage point", "50–150 sq ft", "Water jars, bottles and beverage crates for homes and offices."],
      ["food-other", "Others", "Any size", "Business not listed here? Tell us what you need and we will match a space.", 0, "other"]
    ] },
  { key: "retail", name: "Retail", icon: "bag", img: "/assets/img/c-retail.jpg?v=3",
    blurb: "Shops and counters that face every customer who pulls in.",
    gives: ["Daily footfall without spending on marketing", "Dedicated power supply and lighting", "Road-facing visibility", "Short setup time on ready land"],
    uses: [
      ["convenience-store", "Convenience store", "300–1,000 sq ft", "Daily needs, snacks and travel essentials."],
      ["retail-kiosk", "Retail kiosk", "100–500 sq ft", "A shop-in-shop counter for any brand."],
      ["pharmacy", "Pharmacy", "150–400 sq ft", "Medicines and health products, open long hours."],
      ["mobile-store", "Mobile & electronics store", "100–400 sq ft", "Phones, accessories, chargers and repairs."],
      ["agri-store", "Agri-input store", "200–750 sq ft", "Seeds, fertiliser and farm tools for villages."],
      ["dairy-booth", "Dairy & milk booth", "50–150 sq ft", "Milk, curd and dairy products from a trusted brand."],
      ["fresh-produce", "Fruit & vegetable kiosk", "100–300 sq ft", "Fresh produce for evening shoppers."],
      ["florist", "Florist & gift store", "100–300 sq ft", "Flowers, gifts and greeting cards."],
      ["brand-display", "Brand display & sampling", "50–300 sq ft", "Show, demo and sample new products."],
      ["kirana", "Kirana & grocery store", "150–500 sq ft", "Daily grocery for nearby homes and villages."],
      ["stationery", "Stationery & book store", "100–300 sq ft", "Books, stationery, printing and school supplies."],
      ["toys-gifts", "Toys & gift store", "100–400 sq ft", "Toys, games and gift items."],
      ["pet-store", "Pet food & supplies", "100–300 sq ft", "Pet food, accessories and grooming products."],
      ["optical", "Optical store", "100–300 sq ft", "Spectacles, sunglasses and eye testing."],
      ["retail-other", "Others", "Any size", "Business not listed here? Tell us what you need and we will match a space.", 0, "other"]
    ] },
  { key: "office", name: "Office & Business Services", icon: "brief", img: "/assets/img/c-office.jpg?v=3",
    blurb: "A professional address on the main road, easy for staff and customers to find.",
    gives: ["Well-known local landmark that customers can find", "Parking for staff and visitors", "Dedicated power supply", "Staffed and monitored premises after hours"],
    uses: [
      ["site-office", "Site office", "100–500 sq ft", "A compact base for field teams and projects."],
      ["branch-office", "Branch office", "300–1,000 sq ft", "A regional office in towns and on highways."],
      ["sales-service", "Sales & service point", "100–300 sq ft", "Sales desk for SIM, DTH, broadband and similar."],
      ["finance-desk", "Insurance & finance desk", "100–300 sq ft", "Insurance, loans and investment services."],
      ["training-desk", "Recruitment & training desk", "200–750 sq ft", "Hiring drives and skill training."],
      ["realty-office", "Real-estate site office", "100–500 sq ft", "A sales office near the project site."],
      ["coworking", "Co-working cabin", "100–300 sq ft", "Shared desks for freelancers and small teams."],
      ["office-other", "Others", "Any size", "Business not listed here? Tell us what you need and we will match a space.", 0, "other"]
    ] },
  { key: "personal", name: "Personal Services", icon: "scissors", img: "/assets/img/c-personal.jpg?v=3",
    blurb: "Everyday services people prefer to finish while they are out.",
    gives: ["Steady footfall all day", "Water and restrooms on site", "Parking at the door", "Lit and staffed until late"],
    uses: [
      ["grooming", "Grooming studio", "100–300 sq ft", "A barber and salon for quick, quality grooming."],
      ["laundry", "Laundry & ironing point", "50–200 sq ft", "Drop-off laundry, dry-cleaning and ironing."],
      ["tailoring", "Tailoring studio", "50–150 sq ft", "Alterations and stitching while you wait."],
      ["photo-studio", "Photo & print studio", "100–300 sq ft", "Passport photos, printing and photocopies."],
      ["repair-counter", "Key, shoe & watch repair", "30–100 sq ft", "Small repairs done on the spot."],
      ["courier-counter", "Courier counter", "50–150 sq ft", "Book and send parcels and documents."],
      ["travel-desk", "Travel & ticketing desk", "50–150 sq ft", "Bus, train and flight tickets, taxi booking."],
      ["dry-clean", "Dry-cleaning pickup point", "50–150 sq ft", "Drop and collect counter; cleaning is done off site."],
      ["personal-other", "Others", "Any size", "Business not listed here? Tell us what you need and we will match a space.", 0, "other"]
    ] },
  { key: "vehicle", name: "Vehicle Services", icon: "car", img: "/assets/img/c-vehicle.jpg?v=3",
    blurb: "Services drivers need, at the place their vehicle already stops.",
    gives: ["Vehicles pass all day", "Water, air and dedicated power supply", "Open or covered bay beside the forecourt", "Easy entry and exit"],
    uses: [
      ["quick-service", "Quick service hub", "Covered bay", "Fast checks, top-ups and small repairs."],
      ["tyre-service", "Tyre & puncture service", "100–300 sq ft", "Tyre sales, puncture repair and alignment."],
      ["battery-service", "Vehicle battery sales & service", "100–200 sq ft", "Batteries for cars, bikes and trucks."],
      ["car-wash", "Car wash & detailing", "300–1,000 sq ft", "Washing, polishing and interior cleaning.", 300],
      ["two-wheeler-service", "Two-wheeler service", "200–500 sq ft", "Servicing and repairs for bikes and scooters."],
      ["lube-bay", "Lube & oil-change bay", "200–500 sq ft", "Quick oil and filter changes."],
      ["puc-centre", "Pollution check (PUC) centre", "50–150 sq ft", "Emission tests and PUC certificates."],
      ["fastag-accessories", "FASTag & accessories counter", "50–200 sq ft", "FASTag, car accessories and fitments."],
      ["driving-school", "Driving school office", "100–300 sq ft", "Admissions desk and practice-car base."],
      ["accessories", "Car & bike accessories shop", "100–400 sq ft", "Seat covers, helmets, audio and styling accessories."],
      ["spares", "Spare parts counter", "100–400 sq ft", "Fast-moving spares for two-wheelers, cars and trucks."],
      ["used-cars", "Used vehicle display yard", "500–3,000 sq ft", "Display and sale of pre-owned cars and bikes.", 500],
      ["rental", "Car & bike rental point", "200–1,000 sq ft", "Self-drive and chauffeur rental pickup point.", 200],
      ["vehicle-other", "Others", "Any size", "Business not listed here? Tell us what you need and we will match a space.", 0, "other"]
    ] },
  { key: "health", name: "Health & Public Services", icon: "plus", img: "/assets/img/c-health.jpg?v=3",
    blurb: "Essential services closer to towns and villages.",
    gives: ["Known landmark that people trust", "Open long hours", "Parking and restrooms", "Dedicated power supply"],
    uses: [
      ["clinic", "Clinic & first aid", "150–500 sq ft", "A doctor's chamber or first-aid point on the highway."],
      ["sample-collection", "Diagnostic sample collection", "50–200 sq ft", "Blood and lab sample collection for nearby labs."],
      ["csc-centre", "Citizen service centre", "100–300 sq ft", "CSC, Aadhaar, e-Mitra and government services."],
      ["bank-point", "Banking correspondent & ATM", "50–200 sq ft", "Cash, deposits and banking in villages."],
      ["physio", "Physiotherapy clinic", "200–500 sq ft", "Physiotherapy and pain-relief sessions."],
      ["dental", "Dental clinic", "200–500 sq ft", "A compact dental chair and consultation room."],
      ["vet", "Veterinary clinic", "150–400 sq ft", "Consultation and medicines for pets and cattle."],
      ["eye-camp", "Eye & health check-up point", "100–300 sq ft", "Driver eye tests and basic health check-ups."],
      ["health-other", "Others", "Any size", "Business not listed here? Tell us what you need and we will match a space.", 0, "other"]
    ] },
  { key: "media", name: "Advertising, Telecom & Utilities", icon: "screen", img: "/assets/img/c-media.jpg?v=3",
    blurb: "Space for brands, telecom networks and utility equipment, from a few square feet up.",
    gives: ["High visibility from the main road", "Dedicated power supply", "Monitored premises", "Small footprint, quick installation"],
    uses: [
      ["hoarding", "Hoarding & digital screen", "Frontage", "Advertising space facing passing traffic."],
      ["vending", "Vending machines", "10–30 sq ft", "Snacks, drinks and essentials, self-service."],
      ["water-atm", "Water ATM", "30–100 sq ft", "Purified drinking water by the litre."],
      ["telecom-cell", "Telecom small cell", "20–100 sq ft", "Boost mobile coverage on highways and in villages."],
      ["telecom-cabinet", "Telecom equipment cabinet & fibre node", "20–150 sq ft", "Space for Airtel, Jio, BSNL and ISP cabinets, fibre joints and batteries."],
      ["telecom-tower", "Telecom tower & equipment shelter", "300–1,000 sq ft", "Ground-based tower or shelter, placed as per oil company and PESO safety distances.", 300],
      ["power-equipment", "Solar & power equipment", "50–500 sq ft", "Solar panels, battery storage and power-company equipment."],
      ["wifi-hotspot", "Public Wi-Fi hotspot", "5–20 sq ft", "Wi-Fi access points and network boxes for travellers."],
      ["signage", "Signage & directional boards", "Frontage", "Brand, highway and directional signboards."],
      ["media-other", "Others", "Any size", "Business not listed here? Tell us what you need and we will match a space.", 0, "other"]
    ] },
  { key: "mobile", name: "Mobile, Telecom & Electronics", icon: "screen", img: "/assets/img/c-mobile.jpg?v=3",
    blurb: "Phones, covers, recharge and gadgets for the customers who already stop here.",
    gives: ["Daily footfall from refuelling customers", "Main-road visibility for signage", "Parking at the door", "Lit, staffed premises with CCTV"],
    uses: [
      ["mobile-shop", "Mobile phone shop", "100–400 sq ft", "New phones, exchange and finance offers."],
      ["mobile-covers", "Mobile covers & accessories", "50–150 sq ft", "Covers, chargers, earphones and screen guards."],
      ["telecom-shop", "Telecom store (SIM & recharge)", "50–200 sq ft", "SIM cards, recharge, broadband and DTH connections."],
      ["mobile-repair", "Mobile & laptop repair", "50–200 sq ft", "Screen, battery and software repair while customers wait."],
      ["electronics", "Electronics & appliance showroom", "500–3,000 sq ft", "TVs, coolers, kitchen and home appliances.", 500],
      ["computer-store", "Computer & CCTV store", "150–500 sq ft", "Laptops, printers, CCTV and networking."],
      ["mobile-other", "Others", "Any size", "Business not listed here? Tell us what you need and we will match a space.", 0, "other"]
    ] },
  { key: "showroom", name: "Showrooms & Lifestyle", icon: "bag", img: "/assets/img/c-showroom.jpg?v=3",
    blurb: "Market-style showrooms on large outlets, from 500 to 4,000 sq ft.",
    gives: ["Large open land on main roads and highways", "Space for customer parking", "Frontage for a branded facade and signboard", "Catchment of city traffic and nearby colonies"],
    uses: [
      ["garments", "Garments & fashion store", "300–2,000 sq ft", "Ready-made clothing for men, women and children.", 300],
      ["footwear", "Footwear store", "200–1,000 sq ft", "Shoes, sandals and sports footwear.", 200],
      ["furniture", "Furniture & mattress showroom", "1,000–4,000 sq ft", "Furniture, mattresses and home furnishing.", 1000],
      ["home-decor", "Home décor & kitchenware", "300–1,500 sq ft", "Crockery, kitchenware, lighting and décor.", 300],
      ["two-wheeler-showroom", "Two-wheeler showroom", "1,000–3,000 sq ft", "Display, sales and booking of scooters and bikes.", 1000],
      ["car-display", "Car display & booking point", "1,000–4,000 sq ft", "Display cars with a sales and test-drive desk.", 1000],
      ["bicycle", "Bicycle & e-cycle store", "300–1,000 sq ft", "Bicycles, e-cycles, parts and service.", 300],
      ["jewellery", "Fashion jewellery & watches", "100–400 sq ft", "Imitation jewellery, watches and accessories."],
      ["cosmetics", "Cosmetics & personal care store", "100–400 sq ft", "Beauty, skincare and personal care brands."],
      ["factory-outlet", "Brand factory outlet", "1,000–4,000 sq ft", "Large-format discount outlet for a single brand.", 1000],
      ["showroom-other", "Others", "Any size", "Business not listed here? Tell us what you need and we will match a space.", 0, "other"]
    ] },
  { key: "beauty", name: "Beauty, Fitness & Wellness", icon: "scissors", img: "/assets/img/c-beauty.jpg?v=3",
    blurb: "Parlours, small gyms and wellness studios close to homes and offices.",
    gives: ["Water and power on site", "Parking for members and clients", "Safe, lit premises open till late", "Separate cabin or portacabin possible"],
    uses: [
      ["parlour", "Beauty parlour", "150–500 sq ft", "Hair, skin and bridal services."],
      ["mens-salon", "Men's salon", "100–300 sq ft", "Haircut, shave and grooming."],
      ["small-gym", "Small gym", "500–2,000 sq ft", "A compact gym with cardio and strength equipment.", 500],
      ["yoga-studio", "Yoga & fitness studio", "400–1,500 sq ft", "Yoga, zumba and group fitness classes.", 400],
      ["wellness", "Massage chair & wellness lounge", "100–400 sq ft", "Massage chairs and rest lounge for drivers and travellers."],
      ["nutrition", "Nutrition & supplement store", "100–300 sq ft", "Health foods, protein and supplements."],
      ["beauty-other", "Others", "Any size", "Business not listed here? Tell us what you need and we will match a space.", 0, "other"]
    ] },
  { key: "village", name: "Village & Farm Services", icon: "sprout", img: "/assets/img/c-village.jpg?v=3",
    blurb: "Shops and services that farmers and village families need, at rural outlets.",
    gives: ["The busiest stop in most villages", "Tractor and trolley access", "Open land for stock and display", "Trusted, staffed premises"],
    uses: [
      ["seed-fertiliser", "Seeds & fertiliser shop", "200–800 sq ft", "Seeds, fertiliser and crop-care products.", 200],
      ["cattle-feed", "Cattle feed store", "200–800 sq ft", "Cattle feed, mineral mix and veterinary supplies.", 200],
      ["milk-collection", "Milk collection centre", "150–500 sq ft", "Collection, testing and chilling of milk from farmers."],
      ["farm-equipment", "Farm equipment sales & rental", "1,000–4,000 sq ft", "Tractors, implements and custom hiring.", 1000],
      ["tractor-spares", "Tractor & pump spares", "150–500 sq ft", "Spares for tractors, pump sets and sprayers."],
      ["hardware", "Hardware & building material", "500–3,000 sq ft", "Cement, pipes, tools and fittings. No paints, thinners or other flammable stock.", 500],
      ["procurement", "Crop procurement point", "1,000–4,000 sq ft", "Weighing and collection point for grain, vegetables or milk.", 1000],
      ["rural-store", "Rural general store", "150–500 sq ft", "Grocery, clothing and daily needs for the village."],
      ["solar-shop", "Solar pump & inverter shop", "150–500 sq ft", "Solar panels, pumps, inverters and batteries."],
      ["village-other", "Others", "Any size", "Business not listed here? Tell us what you need and we will match a space.", 0, "other"]
    ] },
  { key: "education", name: "Education & Training", icon: "brief", img: "/assets/img/c-education.jpg?v=3",
    blurb: "Classes and skill centres in a cabin on the outlet.",
    gives: ["Easy to reach by road", "Parking for students and parents", "Power and lighting", "Quiet cabin away from the forecourt"],
    uses: [
      ["coaching", "Coaching & tuition centre", "300–1,000 sq ft", "School tuition and exam coaching.", 300],
      ["computer-training", "Computer training centre", "300–1,000 sq ft", "Computer, typing and digital-skills courses.", 300],
      ["skill-centre", "Skill & driver training centre", "500–2,000 sq ft", "Classroom training for drivers, technicians and delivery staff.", 500],
      ["library", "Reading room & library", "300–1,000 sq ft", "Paid study seats for students.", 300],
      ["education-other", "Others", "Any size", "Business not listed here? Tell us what you need and we will match a space.", 0, "other"]
    ] }
];

// Flat lookup: FORMATS[key] = { name, size, short, min, flame, cat }
window.FORMATS = {};
window.CATEGORIES.forEach(c => c.uses.forEach(u => {
  window.FORMATS[u[0]] = { key: u[0], name: u[1], size: u[2], short: u[3], min: u[4] || 0, flame: u[5] === "flame", other: u[5] === "other", cat: c.key };
}));
window.CAT = Object.fromEntries(window.CATEGORIES.map(c => [c.key, c]));
window.USE_COUNT = Object.values(window.FORMATS).filter(f => !f.other).length;
window.CATEGORIES.forEach(c => { c.count = c.uses.filter(u => u[5] !== "other").length; });
