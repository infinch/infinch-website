// Infinch business categories and uses. Edit here and every page updates.
// use: [key, name, typical size, one-line description, minimum outlet area (sq ft), flags]
// flags: "flame" = cooking business: electric appliances only (induction, electric griddle, microwave), no LPG or open flame
//        "other" = the catch-all "Others" entry of a category (not counted as a business type)
window.CATEGORIES = [
  { key: "logistics", name: "Logistics & Warehousing", icon: "box", img: "/assets/img/f-logistics.jpg",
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
      ["logistics-other", "Others", "Any size", "Business not listed here? Tell us what you need and we will match a space.", 0, "other"]
    ] },
  { key: "ev", name: "EV & Clean Mobility", icon: "bolt", img: "/assets/img/f-ev.jpg",
    blurb: "Charging and battery swapping where riders and drivers already stop.",
    gives: ["Dedicated power supply with room for a load upgrade", "Canopy cover and CCTV", "Delivery riders already stop at fuel stations", "Equipment sited away from the dispensing area as per norms"],
    uses: [
      ["ev-charging", "EV charging bay", "2–10 bays", "Fast chargers for cars, autos and fleets."],
      ["battery-swap", "Battery swap cabinet", "10–30 sq ft per cabinet", "Compact cabinets where e-bike riders swap batteries in a minute."],
      ["swap-station", "Battery swap station", "100–300 sq ft", "A larger swap point for e-rickshaw and delivery fleets."],
      ["ev-rental", "E-bike rental & service point", "100–300 sq ft", "Rent, park and service electric two-wheelers."],
      ["ev-other", "Others", "Any size", "Business not listed here? Tell us what you need and we will match a space.", 0, "other"]
    ] },
  { key: "food", name: "Food & Beverage", icon: "cup", img: "/assets/img/f-retail.jpg",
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
      ["food-other", "Others", "Any size", "Business not listed here? Tell us what you need and we will match a space.", 0, "other"]
    ] },
  { key: "retail", name: "Retail", icon: "bag", img: "/assets/img/f-retail.jpg",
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
      ["retail-other", "Others", "Any size", "Business not listed here? Tell us what you need and we will match a space.", 0, "other"]
    ] },
  { key: "office", name: "Office & Business Services", icon: "brief", img: "/assets/img/f-forecourt.jpg",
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
  { key: "personal", name: "Personal Services", icon: "scissors", img: "/assets/img/f-pickup.jpg",
    blurb: "Everyday services people prefer to finish while they are out.",
    gives: ["Steady footfall all day", "Water and restrooms on site", "Parking at the door", "Lit and staffed until late"],
    uses: [
      ["grooming", "Grooming studio", "100–300 sq ft", "A barber and salon for quick, quality grooming."],
      ["laundry", "Laundry & ironing point", "50–200 sq ft", "Drop-off laundry, dry-cleaning and ironing."],
      ["tailoring", "Tailoring studio", "50–150 sq ft", "Alterations and stitching while you wait."],
      ["photo-studio", "Photo & print studio", "100–300 sq ft", "Passport photos, printing and photocopies."],
      ["repair-counter", "Key, shoe & watch repair", "30–100 sq ft", "Small repairs done on the spot."],
      ["courier-counter", "Courier counter", "50–150 sq ft", "Book and send parcels and documents."],
      ["personal-other", "Others", "Any size", "Business not listed here? Tell us what you need and we will match a space.", 0, "other"]
    ] },
  { key: "vehicle", name: "Vehicle Services", icon: "car", img: "/assets/img/f-service.jpg",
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
      ["vehicle-other", "Others", "Any size", "Business not listed here? Tell us what you need and we will match a space.", 0, "other"]
    ] },
  { key: "health", name: "Health & Public Services", icon: "plus", img: "/assets/img/f-forecourt.jpg",
    blurb: "Essential services closer to towns and villages.",
    gives: ["Known landmark that people trust", "Open long hours", "Parking and restrooms", "Dedicated power supply"],
    uses: [
      ["clinic", "Clinic & first aid", "150–500 sq ft", "A doctor's chamber or first-aid point on the highway."],
      ["sample-collection", "Diagnostic sample collection", "50–200 sq ft", "Blood and lab sample collection for nearby labs."],
      ["csc-centre", "Citizen service centre", "100–300 sq ft", "CSC, Aadhaar, e-Mitra and government services."],
      ["bank-point", "Banking correspondent & ATM", "50–200 sq ft", "Cash, deposits and banking in villages."],
      ["health-other", "Others", "Any size", "Business not listed here? Tell us what you need and we will match a space.", 0, "other"]
    ] },
  { key: "media", name: "Advertising, Telecom & Utilities", icon: "screen", img: "/assets/img/f-carwash.jpg",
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
