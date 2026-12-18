/* Infinch — Hindi / English switch.
   English is the source text in the HTML. In Hindi mode every text node, placeholder and label
   that has an entry below is swapped; anything without an entry stays in English.
   The choice is kept on the visitor's device. Legal pages stay in English (the English text governs). */
(function () {
  var KEY = "infinch_lang", lang = "en";
  try { lang = localStorage.getItem(KEY) || "en"; } catch (e) {}
  var HI = lang === "hi";
  document.documentElement.lang = HI ? "hi" : "en";

  var D = {
    "First month and 2 months advance at your offer": "आपके प्रस्ताव पर पहला महीना और 2 महीने advance", "Rent of the last 2 months": "आखिरी 2 महीनों का किराया",
    "Platform quote fee (not refunded, not adjusted)": "Platform quote फ़ीस (वापस नहीं, adjust नहीं)", "Platform quote fee": "Platform quote फ़ीस", "First month + 2 months’ advance at your offer": "आपके प्रस्ताव पर पहला महीना + 2 महीने advance", ". Recommended offer:": "। सुझाया गया प्रस्ताव:", "or more.": "या ज़्यादा।",
    "Offer the monthly rent you can pay. The oil company accepts, declines or makes a counter-offer within 2 working days.": "जितना मासिक किराया दे सकते हैं वह बताएँ। तेल कंपनी 2 कार्य दिवस में मंज़ूर, अस्वीकार या नया प्रस्ताव देती है।", "Half month at your offer": "आपके प्रस्ताव पर आधा महीना", "processing fee": "processing फ़ीस", "This offer is too low for this space. Enter a higher rent.": "यह प्रस्ताव इस जगह के लिए बहुत कम है। ज़्यादा किराया लिखें।", "Your offer is above the listed rent. Choose the standard booking instead.": "आपका प्रस्ताव तय किराए से ज़्यादा है। सामान्य बुकिंग चुनें।", "Half month at your offer + platform fee + processing fee": "आपके प्रस्ताव पर आधा महीना + platform fee + processing फ़ीस",
    "Within 5 days of acceptance": "मंज़ूरी के 5 दिन के अंदर", "Half month": "आधा महीना", "Balance 2½ months": "बाकी 2½ महीने", "Every month from month 2": "दूसरे महीने से हर महीने", "Monthly from month 2": "दूसरे महीने से मासिक", "Area on offer": "उपलब्ध जगह",
    /* payment plans, new categories, Infinch cabin (18 Dec 2026) */
    "4. How you want to pay": "4. भुगतान कैसे करना चाहते हैं", "5. Booking conditions": "5. बुकिंग की शर्तें", "Standard booking": "सामान्य बुकिंग", "Pay half a month's rent with the ₹999 booking fee now, and the balance 2½ months after acceptance.": "अभी आधे महीने का किराया और ₹999 बुकिंग फ़ीस, बाकी 2½ महीने मंज़ूरी के बाद।", "Book for": "बुक करें सिर्फ़", ", first month free": "में, पहला महीना मुफ़्त", "Pay only the booking price now. After acceptance, pay your last 2 months' rent; there is nothing to pay in those two months.": "अभी सिर्फ़ बुकिंग की रकम दें। मंज़ूरी के बाद अपने आखिरी 2 महीनों का किराया दें; उन दो महीनों में फिर कुछ नहीं देना।", "Quote your own rent": "अपना किराया खुद बताएँ", "Offer the monthly rent you can pay. The oil company accepts, declines or makes a counter-offer within 48 hours.": "जितना मासिक किराया दे सकते हैं वह बताएँ। तेल कंपनी 48 घंटे में मंज़ूर, अस्वीकार या नया प्रस्ताव देती है।", "Monthly rent you offer (₹, excluding GST)": "आपका प्रस्तावित मासिक किराया (₹, GST अलग)", "Listed rent for this space:": "इस जगह का तय किराया:", ". Offers far below the listed rent are usually declined.": "। तय किराए से बहुत कम प्रस्ताव अक्सर अस्वीकार होते हैं।", "Fill the form, choose how you want to pay, print the proposal letter on your letterhead and upload your documents. The oil company replies within 2 working days.": "फ़ॉर्म भरें, भुगतान का तरीका चुनें, प्रस्ताव पत्र अपने letterhead पर छापें और दस्तावेज़ अपलोड करें। तेल कंपनी 2 कार्य दिवस में जवाब देती है।", "First month": "पहला महीना", "No rent": "कोई किराया नहीं", "Booking price for": "बुकिंग की रकम,", "Last 2 months’ rent": "आखिरी 2 महीनों का किराया", "booking price": "बुकिंग की रकम", "Booking price": "बुकिंग की रकम", "Listed rent": "तय किराया", "Your offer": "आपका प्रस्ताव", "On acceptance": "मंज़ूरी पर", "Booking fee": "बुकिंग फ़ीस", "First month at your offer": "आपके प्रस्ताव पर पहला महीना", "Enter the rent you offer to see the amount.": "रकम देखने के लिए अपना प्रस्तावित किराया लिखें।", "Every month after that": "उसके बाद हर महीने", "Agreed rent": "तय हुआ किराया", "Enter the monthly rent you offer.": "अपना प्रस्तावित मासिक किराया लिखें।", "Mobile, Telecom & Electronics": "मोबाइल, टेलीकॉम और इलेक्ट्रॉनिक्स", "Showrooms & Lifestyle": "शोरूम और लाइफ़स्टाइल", "Beauty, Fitness & Wellness": "ब्यूटी, फ़िटनेस और वेलनेस", "Village & Farm Services": "गाँव और खेती की सेवाएँ", "Education & Training": "शिक्षा और ट्रेनिंग", "Mobile phone shop": "मोबाइल फ़ोन की दुकान", "Mobile covers & accessories": "मोबाइल कवर और accessories", "Telecom store (SIM & recharge)": "टेलीकॉम स्टोर (SIM और रिचार्ज)", "Mobile & laptop repair": "मोबाइल और लैपटॉप रिपेयर", "Electronics & appliance showroom": "इलेक्ट्रॉनिक्स और appliance शोरूम", "Computer & CCTV store": "कंप्यूटर और CCTV स्टोर", "Garments & fashion store": "कपड़ों की दुकान", "Footwear store": "जूते-चप्पल की दुकान", "Furniture & mattress showroom": "फ़र्नीचर और गद्दा शोरूम", "Home décor & kitchenware": "होम डेकोर और बर्तन", "Two-wheeler showroom": "दोपहिया शोरूम", "Car display & booking point": "कार डिस्प्ले और बुकिंग पॉइंट", "Bicycle & e-cycle store": "साइकिल और e-cycle स्टोर", "Fashion jewellery & watches": "फ़ैशन ज्वेलरी और घड़ियाँ", "Cosmetics & personal care store": "कॉस्मेटिक्स स्टोर", "Brand factory outlet": "ब्रांड फ़ैक्टरी आउटलेट", "Beauty parlour": "ब्यूटी पार्लर", "Men's salon": "मेन्स सैलून", "Small gym": "छोटा जिम", "Yoga & fitness studio": "योग और फ़िटनेस स्टूडियो", "Massage chair & wellness lounge": "मसाज चेयर और वेलनेस लाउंज", "Nutrition & supplement store": "न्यूट्रिशन और सप्लीमेंट स्टोर", "Seeds & fertiliser shop": "बीज और खाद की दुकान", "Cattle feed store": "पशु आहार की दुकान", "Milk collection centre": "दूध संग्रह केंद्र", "Farm equipment sales & rental": "कृषि यंत्र बिक्री और किराया", "Tractor & pump spares": "ट्रैक्टर और पंप के पार्ट्स", "Hardware & building material": "हार्डवेयर और बिल्डिंग मटीरियल", "Crop procurement point": "फ़सल ख़रीद केंद्र", "Rural general store": "गाँव का जनरल स्टोर", "Solar pump & inverter shop": "सोलर पंप और इन्वर्टर की दुकान", "Coaching & tuition centre": "कोचिंग और ट्यूशन सेंटर", "Computer training centre": "कंप्यूटर ट्रेनिंग सेंटर", "Skill & driver training centre": "स्किल और ड्राइवर ट्रेनिंग सेंटर", "Reading room & library": "रीडिंग रूम और लाइब्रेरी", "Highway dark store & hub": "हाईवे डार्क स्टोर और हब", "Returns & exchange centre": "रिटर्न और एक्सचेंज सेंटर", "Cold room (electric)": "कोल्ड रूम (बिजली वाला)", "Distributor mini-godown": "डिस्ट्रीब्यूटर मिनी-गोदाम", "Sweet shop (mithai)": "मिठाई की दुकान", "Namkeen & packaged snacks store": "नमकीन और स्नैक्स की दुकान", "Food court": "फ़ूड कोर्ट", "Packaged water & beverage point": "पानी और पेय पॉइंट", "Kirana & grocery store": "किराना स्टोर", "Stationery & book store": "स्टेशनरी और किताबों की दुकान", "Toys & gift store": "खिलौने और गिफ़्ट स्टोर", "Pet food & supplies": "पालतू जानवरों का सामान", "Optical store": "चश्मे की दुकान", "Travel & ticketing desk": "ट्रैवल और टिकट डेस्क", "Dry-cleaning pickup point": "ड्राई-क्लीनिंग पिकअप पॉइंट", "Car & bike accessories shop": "कार और बाइक accessories", "Spare parts counter": "स्पेयर पार्ट्स काउंटर", "Used vehicle display yard": "पुरानी गाड़ियों का यार्ड", "Car & bike rental point": "कार और बाइक रेंटल पॉइंट", "Physiotherapy clinic": "फ़िज़ियोथेरेपी क्लिनिक", "Dental clinic": "डेंटल क्लिनिक", "Veterinary clinic": "पशु चिकित्सा क्लिनिक", "Eye & health check-up point": "आँख और सेहत जाँच पॉइंट", "The Infinch cabin": "Infinch केबिन", "Coming soon": "जल्द आ रहा है", "A ready, branded portacabin from Infinch itself, sized to the space you book. You bring your stock; the shop is already standing.": "Infinch का अपना तैयार, branded portacabin, आपकी बुक की हुई जगह के size का। आप सिर्फ़ सामान लाएँ; दुकान पहले से खड़ी है।", "Kiosk": "कियोस्क", "Single cabin": "एक केबिन", "Double cabin": "दो केबिन", "Joined cabins": "जुड़े हुए केबिन", "500 sq ft and above": "500 sq ft और ज़्यादा", "Three names on the front: Infinch, the oil company and your own brand": "सामने तीन नाम: Infinch, तेल कंपनी और आपका अपना ब्रांड", "Lit signboard and inside lighting fitted": "रोशनी वाला signboard और अंदर की lighting लगी हुई", "Removable structure, placed without digging, as the oil company's rules require": "हटाया जा सकने वाला ढाँचा, बिना खुदाई के, तेल कंपनी के नियम के अनुसार", "Electric fittings only; no LPG or open flame": "सिर्फ़ बिजली का सामान; LPG या खुली आग नहीं", "Sizes, design and price will be announced here. Until then, order a structure from the partner below or bring your own.": "Size, design और दाम यहाँ बताए जाएँगे। तब तक नीचे वाले partner से structure मँगाएँ या अपना लाएँ।", "Tell me when it is available": "उपलब्ध होने पर बताएँ",
    /* header, footer, common */
    "Home": "होम", "Find space": "जगह खोजें", "Business types": "बिज़नेस के प्रकार", "For dealers": "डीलर के लिए", "Plans": "प्लान",
    "About": "हमारे बारे में", "Contact": "संपर्क", "Enquire now": "पूछताछ करें", "Enquire": "पूछताछ",
    "Logistics & Warehousing": "लॉजिस्टिक्स और वेयरहाउसिंग", "EV & Clean Mobility": "EV और क्लीन मोबिलिटी", "Food & Beverage": "खाना-पीना",
    "Retail": "रिटेल", "Office & Business Services": "ऑफ़िस और बिज़नेस सेवाएँ", "Personal Services": "निजी सेवाएँ", "Vehicle Services": "वाहन सेवाएँ",
    "Health & Public Services": "स्वास्थ्य और जन सेवाएँ", "Advertising, Telecom & Utilities": "विज्ञापन, टेलीकॉम और यूटिलिटी",
    "Infinch offers ready, road-facing space at fuel stations to businesses that need a location fast. Space rent follows the oil company's own policy.": "Infinch उन बिज़नेस को फ्यूल स्टेशन पर सड़क किनारे की तैयार जगह देता है जिन्हें जल्दी लोकेशन चाहिए। Space rent ऑयल कंपनी की अपनी पॉलिसी से तय होता है।",
    "Infinite reach. Infinite adaptability.": "असीम पहुँच। हर बिज़नेस के लिए जगह।",
    "List your fuel station": "अपना फ्यूल स्टेशन जोड़ें", "Ready structures": "तैयार ढाँचे", "Terms and conditions": "नियम और शर्तें", "Privacy policy": "प्राइवेसी पॉलिसी",
    "Data protection": "डेटा सुरक्षा", "Refund and cancellation": "रिफ़ंड और कैंसिलेशन", "Infinch. All rights reserved.": "Infinch. सर्वाधिकार सुरक्षित।",
    "Independent listing platform. Space rent follows the respective oil company's commercial-space policy.": "स्वतंत्र लिस्टिंग प्लेटफ़ॉर्म। Space rent संबंधित ऑयल कंपनी की commercial-space पॉलिसी से तय होता है।",
    "Phone": "फ़ोन", "Email": "ईमेल", "Office": "ऑफ़िस", "Phone and WhatsApp": "फ़ोन और WhatsApp", "Chat on WhatsApp": "WhatsApp पर बात करें",
    "Khasra No. 301, Bhilawan, Geetapalli, Alambagh, Lucknow, Uttar Pradesh 226005": "खसरा नं. 301, भिलावां, गीतापल्ली, आलमबाग, लखनऊ, उत्तर प्रदेश 226005",
    "Open menu": "मेन्यू खोलें", "Back to top": "ऊपर जाएँ", "Loading…": "लोड हो रहा है…", "Loading outlets…": "आउटलेट लोड हो रहे हैं…",
    "Yes": "हाँ", "Free": "मुफ़्त", "Unlimited": "असीमित", "Name": "नाम", "Others": "अन्य", "Outlet": "आउटलेट", "Search": "खोजें",
    "sq ft": "वर्ग फ़ुट", "Highway": "हाइवे", "Power": "बिजली", "Water": "पानी", "Toilet": "शौचालय", "Parking": "पार्किंग",

    /* remaining business types, select options */
    "Parcel pickup point": "पार्सल पिकअप पॉइंट", "Smart parcel lockers": "स्मार्ट पार्सल लॉकर", "Truck & fleet parking": "ट्रक और फ़्लीट पार्किंग", "Container & material yard": "कंटेनर और माल का यार्ड",
    "Bakery & sweet shop": "बेकरी और मिठाई की दुकान", "Ice-cream & dessert parlour": "आइसक्रीम और मिठाई पार्लर", "Juice & beverage bar": "जूस और पेय बार", "Cloud kitchen": "क्लाउड किचन",
    "Agri-input store": "खाद-बीज की दुकान", "Dairy & milk booth": "डेयरी और दूध बूथ", "Fruit & vegetable kiosk": "फल-सब्ज़ी कियोस्क", "Florist & gift store": "फूल और गिफ़्ट की दुकान",
    "Brand display & sampling": "ब्रांड डिस्प्ले और सैंपलिंग", "Recruitment & training desk": "भर्ती और ट्रेनिंग डेस्क", "Real-estate site office": "रियल-एस्टेट साइट ऑफ़िस", "Co-working cabin": "को-वर्किंग केबिन",
    "Key, shoe & watch repair": "चाबी, जूता और घड़ी मरम्मत", "Courier counter": "कूरियर काउंटर", "Two-wheeler service": "दोपहिया सर्विस", "Lube & oil-change bay": "ल्यूब और ऑयल-चेंज बे",
    "Pollution check (PUC) centre": "प्रदूषण जाँच (PUC) केंद्र", "FASTag & accessories counter": "FASTag और एक्सेसरीज़ काउंटर", "Driving school office": "ड्राइविंग स्कूल ऑफ़िस",
    "Telecom equipment cabinet & fibre node": "टेलीकॉम उपकरण कैबिनेट और फ़ाइबर नोड", "Telecom tower & equipment shelter": "टेलीकॉम टावर और उपकरण शेल्टर", "Solar & power equipment": "सोलर और बिजली के उपकरण",
    "Public Wi-Fi hotspot": "पब्लिक Wi-Fi हॉटस्पॉट", "Signage & directional boards": "साइनबोर्ड और दिशा-बोर्ड",
    "Not sure yet": "अभी पक्का नहीं", "More than 20": "20 से ज़्यादा", "Any size": "कोई भी साइज़", "Both": "दोनों", "Open land": "खुली ज़मीन", "Built-up room or shed": "बना हुआ कमरा या शेड", "Other": "अन्य",
    "Largest area": "सबसे बड़ी जगह", "Lowest space rent": "सबसे कम space rent", "Name A–Z": "नाम A–Z", "Nearest to me": "मेरे सबसे पास", "Photos first": "फ़ोटो वाले पहले",
    "Sonipat": "सोनीपत", "Panipat": "पानीपत", "Leave empty": "ख़ाली छोड़ें",
    "In Chinese cities, delivery riders swap e-bike batteries in under a minute at cabinets from several companies standing side by side. India's swap networks are growing fast, and in smaller towns their hardest problem is finding the right spot. A fuel station already has the road, the power and the riders.": "चीन के शहरों में डिलीवरी राइडर एक मिनट से कम में ई-बाइक की बैटरी बदल लेते हैं, उन कैबिनेट पर जो कई कंपनियों के साथ-साथ लगे होते हैं। भारत के स्वैप नेटवर्क तेज़ी से बढ़ रहे हैं, और छोटे शहरों में उनकी सबसे बड़ी मुश्किल सही जगह ढूँढना है। फ्यूल स्टेशन के पास सड़क, बिजली और राइडर पहले से हैं।",

    /* forecourt promotion */
    "Promotion": "प्रमोशन", "Forecourt promotion": "फ़ोरकोर्ट प्रमोशन", "Brand stalls and sampling, by the day": "ब्रांड स्टॉल और सैंपलिंग, दिन के हिसाब से",
    "Put your brand in front of every driver, for a day": "एक दिन के लिए अपना ब्रांड हर ड्राइवर के सामने रखिए",
    "Sampling, a brand stall, a new car on display or sign-ups. Your team sets up in the morning and leaves in the evening. Book one day or a whole month; the oil company approves every promotion before it runs.": "सैंपलिंग, ब्रांड स्टॉल, नई गाड़ी का डिस्प्ले या साइन-अप। आपकी टीम सुबह सेटअप करती है और शाम को चली जाती है। एक दिन या पूरा महीना बुक कीजिए; हर प्रमोशन चलने से पहले ऑयल कंपनी उसे मंज़ूर करती है।",
    "Cities and towns": "शहर और कस्बे", "Delhi, Mumbai, Bengaluru, Chennai": "दिल्ली, मुंबई, बेंगलुरु, चेन्नई", "per day": "प्रति दिन",
    "Excluding GST. A ₹999 booking fee and a 5% platform fee apply.": "GST अलग। ₹999 बुकिंग फ़ीस और 5% platform fee लगती है।",
    "Book a promotion": "प्रमोशन बुक करें", "Book a promotion here": "यहाँ प्रमोशन बुक करें",
    "Choose the outlet and dates": "आउटलेट और तारीख़ें चुनें", "One day, a weekend or up to a month in one booking.": "एक बुकिंग में एक दिन, एक वीकेंड या एक महीने तक।",
    "Send details and documents": "जानकारी और काग़ज़ भेजें", "The same proposal letter, PAN and Aadhaar as a space booking.": "जगह की बुकिंग वाला ही प्रपोज़ल लेटर, PAN और आधार।",
    "Pay and wait for approval": "भुगतान करें और मंज़ूरी का इंतज़ार करें", "The oil company approves within 2 working days. If it declines, all but ₹999 is refunded.": "ऑयल कंपनी 2 कार्यदिवस में मंज़ूरी देती है। मना करे तो ₹999 छोड़कर सब वापस।",
    "Set up on the marked spot": "तय जगह पर सेटअप", "Away from dispensers and tank points, as per PESO norms.": "PESO नियमों के अनुसार डिस्पेंसर और टैंक पॉइंट से दूर।",
    "Promote your brand at a fuel station": "फ्यूल स्टेशन पर अपने ब्रांड का प्रमोशन करें",
    "Book the forecourt for a day, a week or a month: product sampling, a brand stall, a vehicle display or sign-ups. Your team comes in the morning and leaves in the evening. The oil company approves every promotion before it runs.": "फ़ोरकोर्ट एक दिन, एक हफ़्ते या एक महीने के लिए बुक कीजिए: प्रोडक्ट सैंपलिंग, ब्रांड स्टॉल, गाड़ी का डिस्प्ले या साइन-अप। आपकी टीम सुबह आती है और शाम को चली जाती है। हर प्रमोशन चलने से पहले ऑयल कंपनी उसे मंज़ूर करती है।",
    "1. Outlet and dates": "1. आउटलेट और तारीख़ें", "Fuel station": "फ्यूल स्टेशन", "First day": "पहला दिन", "Last day": "आख़िरी दिन", "Daily start": "रोज़ शुरू", "Daily end": "रोज़ ख़त्म",
    "Dates not in a row, or anything about timing": "लगातार न हों ऐसी तारीख़ें, या समय से जुड़ी कोई बात",
    "e.g. Only Saturdays and Sundays in January, or 10 to 12 and 20 to 22 February": "जैसे जनवरी में सिर्फ़ शनिवार-रविवार, या 10 से 12 और 20 से 22 फ़रवरी",
    "The first day must be at least 3 days from today, so the oil company has time to approve.": "पहला दिन आज से कम से कम 3 दिन बाद का हो, ताकि ऑयल कंपनी को मंज़ूरी देने का समय मिले।",
    "2. Your details": "2. आपकी जानकारी", "Company or brand": "कंपनी या ब्रांड", "Booking in the name of": "बुकिंग किसके नाम पर", "Individual / proprietor": "व्यक्ति / प्रोप्राइटर", "Partnership firm": "पार्टनरशिप फ़र्म", "Company / LLP": "कंपनी / LLP", "Agency on behalf of a brand": "किसी ब्रांड की ओर से एजेंसी",
    "As on the PAN card": "PAN कार्ड के अनुसार", "GSTIN (if any)": "GSTIN (अगर हो)", "Address (as on Aadhaar or company records)": "पता (आधार या कंपनी के रिकॉर्ड के अनुसार)", "For the booking receipt": "बुकिंग की रसीद के लिए",
    "3. Your promotion": "3. आपका प्रमोशन", "Type of promotion": "प्रमोशन का प्रकार", "Brand or product promoted": "किस ब्रांड या प्रोडक्ट का प्रमोशन", "e.g. Brand name, product": "जैसे ब्रांड का नाम, प्रोडक्ट",
    "Setup size": "सेटअप का साइज़", "e.g. One 10 x 10 ft canopy and a table": "जैसे एक 10 x 10 फ़ुट कैनोपी और एक टेबल", "People on site": "साइट पर कितने लोग", "e.g. 3": "जैसे 3",
    "Electricity needed": "बिजली चाहिए", "No": "नहीं", "Yes, a normal plug point": "हाँ, एक सामान्य प्लग पॉइंट", "Yes, more than a plug point": "हाँ, प्लग पॉइंट से ज़्यादा",
    "Describe the promotion in detail": "प्रमोशन के बारे में विस्तार से लिखें",
    "e.g. Free tasting of a new juice, 2 promoters, one canopy and a cooler, no music, setup at 9 am and packed by 7 pm": "जैसे नए जूस की मुफ़्त टेस्टिंग, 2 प्रमोटर, एक कैनोपी और कूलर, कोई संगीत नहीं, सुबह 9 बजे सेटअप और शाम 7 बजे तक समेटना",
    "This goes into your proposal letter for the oil company, so write exactly what will happen on the forecourt.": "यह ऑयल कंपनी के लिए आपके प्रपोज़ल लेटर में जाता है, इसलिए ठीक वही लिखिए जो फ़ोरकोर्ट पर होगा।",
    "Product display and sampling": "प्रोडक्ट डिस्प्ले और सैंपलिंग", "Brand activation stall": "ब्रांड एक्टिवेशन स्टॉल", "Vehicle display": "गाड़ी का डिस्प्ले", "Leaflets and sign-ups": "पर्चे और साइन-अप", "Standee or banner": "स्टैंडी या बैनर",
    "4. Promotion conditions": "4. प्रमोशन की शर्तें",
    "I have read the promotion conditions and the": "मैंने प्रमोशन की शर्तें और", "terms": "नियम", ", and I agree to them.": "पढ़ लिए हैं, और मैं इनसे सहमत हूँ।",
    "The promotion will follow the Petroleum Rules, 2002, PESO norms and the oil company's safety rules.": "प्रमोशन Petroleum Rules, 2002, PESO के नियमों और ऑयल कंपनी के सुरक्षा नियमों के अनुसार होगा।",
    "Save and continue": "सेव करें और आगे बढ़ें", "Step 2 of 3": "चरण 2 / 3", "Step 3 of 3": "चरण 3 / 3", "Proposal letter and documents": "प्रपोज़ल लेटर और काग़ज़", "Reference": "रेफ़रेंस", ". Keep it for any call or WhatsApp.": "। किसी भी कॉल या WhatsApp के लिए इसे संभालकर रखें।",
    "Open proposal letter": "प्रपोज़ल लेटर खोलें", "Proposal letter on your letterhead, signed": "आपके लेटरहेड पर साइन किया हुआ प्रपोज़ल लेटर", "PAN card": "PAN कार्ड", "Aadhaar card": "आधार कार्ड", "Your signature": "आपके हस्ताक्षर",
    "Each file up to 5 MB: JPG, PNG or PDF. Files go to a private store that only the Infinch team can open.": "हर फ़ाइल 5 MB तक: JPG, PNG या PDF। फ़ाइलें एक निजी स्टोर में जाती हैं जिसे सिर्फ़ Infinch की टीम खोल सकती है।",
    "Upload and continue": "अपलोड करें और आगे बढ़ें", "Pay to book": "बुक करने के लिए भुगतान करें", "Half of the promotion fee and platform fee + booking fee": "प्रमोशन फ़ीस और platform fee का आधा + बुकिंग फ़ीस",
    "Once paid, your proposal goes to the oil company, which approves or declines within 2 working days. After approval, pay the other half within 2 days and before the first day; the team then confirms your dates and the exact spot on the forecourt.": "भुगतान के बाद आपका प्रस्ताव तेल कंपनी के पास जाता है, जो 2 कार्य दिवस में मंज़ूर या अस्वीकार करती है। मंज़ूरी के बाद बाकी आधा 2 दिन के अंदर और पहले दिन से पहले भरें; फिर टीम आपकी तारीखें और फ़ोरकोर्ट पर सही जगह पक्की करती है।",
    "Choose a fuel station": "फ्यूल स्टेशन चुनें", "Questions before booking?": "बुकिंग से पहले कोई सवाल?", "View outlet details": "आउटलेट की जानकारी देखें", "Could not load outlets": "आउटलेट लोड नहीं हो सके",
    "Rate": "रेट", "metro city": "मेट्रो शहर", "Now": "अभी", "Pay half, then wait for approval": "आधा भुगतान करें, फिर मंज़ूरी का इंतज़ार", "The oil company approves within 2 working days. Pay the other half after approval. If it declines, all but ₹999 is refunded.": "तेल कंपनी 2 कार्य दिवस में मंज़ूरी देती है। बाकी आधा मंज़ूरी के बाद भरें। अस्वीकार होने पर ₹999 छोड़कर सब वापस।", "Total": "कुल", "After approval": "मंज़ूरी के बाद", "Half of the promotion fee and platform fee, plus the booking fee": "प्रमोशन फ़ीस और platform fee का आधा, साथ में बुकिंग फ़ीस", "The other half, within 2 days of approval and before the first day": "बाकी आधा, मंज़ूरी के 2 दिन के अंदर और पहले दिन से पहले", "day": "दिन", "days": "दिन", "booking fee": "बुकिंग फ़ीस", "platform fee": "platform fee", "Choose the first and last day to see the total.": "कुल रक़म देखने के लिए पहला और आख़िरी दिन चुनें।",
    "Excluding GST.": "GST अलग।", "Rate per day": "प्रति दिन रेट", "Days": "दिन", "Pay now": "अभी भुगतान",
    "Choose the first and last day.": "पहला और आख़िरी दिन चुनें।", "The first day must be at least 3 days from today.": "पहला दिन आज से कम से कम 3 दिन बाद का होना चाहिए।",
    "One booking can cover up to 31 days. For longer, book again or talk to the team.": "एक बुकिंग में 31 दिन तक। इससे ज़्यादा के लिए दोबारा बुक करें या टीम से बात करें।",
    "Enter your name.": "अपना नाम लिखें।", "Enter a 10-digit mobile number.": "10 अंकों का मोबाइल नंबर लिखें।", "Enter the brand or product promoted.": "ब्रांड या प्रोडक्ट का नाम लिखें।", "Describe the promotion.": "प्रमोशन के बारे में लिखें।",
    "Tick both boxes to accept the promotion conditions and safety rules.": "प्रमोशन की शर्तें और सुरक्षा नियम मानने के लिए दोनों बॉक्स पर टिक करें।",
    "Could not save the booking right now. Send it on WhatsApp instead, or call +91 99103 25203.": "अभी बुकिंग सेव नहीं हो सकी। WhatsApp पर भेजें, या +91 99103 25203 पर कॉल करें।",
    "Pay": "भुगतान करें", "Write the reference in the payment note:": "भुगतान के नोट में यह रेफ़रेंस लिखें:", "Online payment opens shortly": "ऑनलाइन भुगतान जल्द शुरू होगा",
    "The team will call you with the payment link. To speed it up, send your reference on WhatsApp.": "टीम भुगतान का लिंक लेकर आपको कॉल करेगी। जल्दी के लिए अपना रेफ़रेंस WhatsApp पर भेजें।", "Send reference on WhatsApp": "रेफ़रेंस WhatsApp पर भेजें",
    "Choose all four files.": "चारों फ़ाइलें चुनें।", "Each file must be 5 MB or less.": "हर फ़ाइल 5 MB या उससे कम हो।", "Uploading…": "अपलोड हो रहा है…", "Upload failed. Try again, or send the documents on WhatsApp with your reference.": "अपलोड नहीं हुआ। दोबारा कोशिश करें, या रेफ़रेंस के साथ काग़ज़ WhatsApp पर भेजें।",

    "Booking.": "बुकिंग।", "Approval.": "मंज़ूरी।", "Place and hours.": "जगह और समय।", "Keep clear.": "रास्ता ख़ाली रखें।", "Safety.": "सुरक्षा।", "Content.": "सामग्री।", "Conduct.": "बर्ताव।", "Right to stop.": "रोकने का अधिकार।",
    "You pay the promotion fee for all the days booked, the ₹999 booking fee and a 5% platform fee. Infinch sends your proposal to the oil company at once.": "आप बुक किए गए सारे दिनों की प्रमोशन फ़ीस, ₹999 बुकिंग फ़ीस और 5% platform fee देते हैं। Infinch आपका प्रपोज़ल तुरंत ऑयल कंपनी को भेजता है।",
    "The oil company approves or declines within 2 working days. The promotion runs only after approval. If it declines, everything except the ₹999 booking fee is refunded.": "ऑयल कंपनी 2 कार्यदिवस में मंज़ूर या मना करती है। प्रमोशन सिर्फ़ मंज़ूरी के बाद चलता है। मना होने पर ₹999 बुकिंग फ़ीस छोड़कर सब वापस होता है।",
    "The setup goes only where the dealer and the oil company mark it, and only during the hours booked. Everything is packed up and the area left clean at the end of each day.": "सेटअप सिर्फ़ उसी जगह लगेगा जो डीलर और ऑयल कंपनी तय करें, और सिर्फ़ बुक किए गए समय में। हर दिन के अंत में सब समेटकर जगह साफ़ छोड़नी है।",
    "Dispensers, driveways, tank fill points, the decantation area, tanker movement, fire equipment, air and water points and exits stay clear at all times.": "डिस्पेंसर, आने-जाने का रास्ता, टैंक भरने की जगह, डीकैंटेशन क्षेत्र, टैंकर का रास्ता, आग बुझाने के उपकरण, हवा-पानी के पॉइंट और निकास हमेशा ख़ाली रहें।",
    "All activity follows the Petroleum Rules, 2002, PESO norms and the oil company's safety rules. No open flame, smoking, cooking with gas, generators, fireworks or heat sources on the forecourt. Electrical items only through the outlet's approved point, if offered.": "सारा काम Petroleum Rules, 2002, PESO नियमों और ऑयल कंपनी के सुरक्षा नियमों के अनुसार। फ़ोरकोर्ट पर खुली आग, धूम्रपान, गैस से खाना पकाना, जनरेटर, पटाखे या गर्मी का कोई स्रोत नहीं। बिजली के उपकरण सिर्फ़ आउटलेट के मंज़ूर पॉइंट से, अगर दिया जाए।",
    "No promotion of other oil companies' fuels or lubricants, no political or religious material, and nothing unlawful or misleading. Sound, if any, stays at a low level that does not disturb customers or staff.": "दूसरी ऑयल कंपनियों के फ़्यूल या लुब्रिकेंट का प्रमोशन नहीं, कोई राजनीतिक या धार्मिक सामग्री नहीं, और कुछ भी ग़ैरक़ानूनी या भ्रामक नहीं। आवाज़ हो तो इतनी धीमी कि ग्राहकों या स्टाफ़ को परेशानी न हो।",
    "Your staff follow the outlet's instructions and do not stop or crowd vehicles. You are responsible for any damage your setup or staff cause.": "आपका स्टाफ़ आउटलेट के निर्देश मानेगा और गाड़ियों को रोकेगा या घेरेगा नहीं। आपके सेटअप या स्टाफ़ से हुए किसी भी नुक़सान की ज़िम्मेदारी आपकी है।",
    "Infinch, the dealer or the oil company may stop a promotion that breaks these conditions, or pause it in an emergency.": "इन शर्तों को तोड़ने वाला प्रमोशन Infinch, डीलर या ऑयल कंपनी रोक सकती है, या आपात स्थिति में कुछ देर के लिए बंद कर सकती है।",

    /* home: hero */
    "Business space at fuel stations": "फ्यूल स्टेशन पर बिज़नेस की जगह",
    "Ready, road-facing land at fuel stations for warehousing, retail, food, offices, EV charging and more. Space rent fixed by oil-company policy.": "फ्यूल स्टेशन पर सड़क किनारे की तैयार ज़मीन: गोदाम, रिटेल, खाने-पीने की दुकान, ऑफ़िस, EV चार्जिंग और बहुत कुछ। Space rent ऑयल कंपनी की पॉलिसी से तय।",
    "Find space near you": "अपने पास जगह खोजें", "See plans": "प्लान देखें",
    "Logistics and quick commerce": "लॉजिस्टिक्स और क्विक कॉमर्स",
    "Like the finch that adapts to every island, one idle plot adapts to any business. The outlet is already where your customers drive past.": "जैसे finch चिड़िया हर द्वीप के हिसाब से ढल जाती है, वैसे ही एक खाली प्लॉट हर बिज़नेस के काम आ सकता है। आउटलेट वहीं है जहाँ से आपके ग्राहक रोज़ गुज़रते हैं।",
    "See business types": "बिज़नेस के प्रकार देखें", "Talk to the team": "टीम से बात करें",
    "Power, water and parking on site": "बिजली, पानी और पार्किंग मौजूद",
    "Power, water, toilets and parking are already on site, so your setup takes days, not months.": "बिजली, पानी, शौचालय और पार्किंग पहले से मौजूद हैं, इसलिए आपका सेटअप महीनों में नहीं, दिनों में तैयार होता है।",
    "Browse live outlets": "चालू आउटलेट देखें",
    "EV and battery swap": "EV और बैटरी स्वैप",
    "Delivery riders already stop at fuel stations. Place swap cabinets where they are, one operator or many side by side.": "डिलीवरी राइडर पहले से फ्यूल स्टेशन पर रुकते हैं। स्वैप कैबिनेट वहीं लगाइए, एक कंपनी का या कई कंपनियों के साथ-साथ।",
    "Battery swap slots": "बैटरी स्वैप स्लॉट", "Partner with us": "हमारे साथ जुड़ें",
    "District": "ज़िला", "Space size": "जगह का साइज़", "Business type": "बिज़नेस का प्रकार", "Pin code": "पिन कोड", "(optional)": "(ज़रूरी नहीं)", "e.g. 131301": "जैसे 131301", "Search outlets": "आउटलेट खोजें",
    "All districts": "सभी ज़िले", "Any business": "कोई भी बिज़नेस",
    "Outlets live now": "अभी चालू आउटलेट", "Space ready to lease": "किराये के लिए तैयार जगह", "Monthly space rent from": "मासिक space rent, शुरुआत", "1.3 lakh": "1.3 लाख",
    "Fuel outlets across India to grow into": "भारत भर के फ्यूल आउटलेट, जहाँ तक बढ़ सकते हैं",

    /* home: categories */
    "What you can run here": "यहाँ आप क्या चला सकते हैं", "Big plots, many businesses": "बड़ा प्लॉट, कई बिज़नेस", "One fuel station, a whole market": "एक फ्यूल स्टेशन, पूरा बाज़ार", "Large outlets on highways and city roads have room for a food court, shops, showrooms, charging and parking on the same plot.": "हाईवे और शहर के बड़े आउटलेट पर एक ही प्लॉट में फ़ूड कोर्ट, दुकानें, शोरूम, चार्जिंग और पार्किंग की जगह होती है।", "9 categories,": "9 श्रेणियाँ,", "64 business types": "64 तरह के बिज़नेस",
    "From warehousing to a grooming studio, if a business needs a road-side address, a fuel station can host it. Open a category to see every type and the outlets where it fits.": "गोदाम से लेकर ग्रूमिंग स्टूडियो तक, जिस बिज़नेस को सड़क किनारे का पता चाहिए, वो फ्यूल स्टेशन पर चल सकता है। कोई श्रेणी खोलिए और उसके सारे प्रकार व उनके लिए सही आउटलेट देखिए।",
    "Storage, fulfilment and last-mile delivery from road-side sites with truck access.": "सड़क किनारे की जगह से स्टोरेज, ऑर्डर पूरा करना और आख़िरी मील की डिलीवरी, जहाँ ट्रक आसानी से आ सके।",
    "Charging and battery swapping where riders and drivers already stop.": "चार्जिंग और बैटरी स्वैप, वहीं जहाँ राइडर और ड्राइवर पहले से रुकते हैं।",
    "Feed the steady stream of travellers, drivers and locals who stop every day.": "रोज़ रुकने वाले यात्रियों, ड्राइवरों और आस-पास के लोगों को खाना-पीना दीजिए।",
    "Shops and counters that face every customer who pulls in.": "दुकानें और काउंटर, जो हर आने वाले ग्राहक के सामने हों।",
    "A professional address on the main road, easy for staff and customers to find.": "मेन रोड पर एक पक्का पता, जिसे स्टाफ़ और ग्राहक आसानी से ढूँढ सकें।",
    "Everyday services people prefer to finish while they are out.": "रोज़मर्रा की सेवाएँ, जो लोग बाहर निकले हों तभी निपटाना पसंद करते हैं।",
    "Services drivers need, at the place their vehicle already stops.": "ड्राइवरों के काम की सेवाएँ, वहीं जहाँ उनकी गाड़ी पहले से रुकती है।",
    "Essential services closer to towns and villages.": "ज़रूरी सेवाएँ, कस्बों और गाँवों के और पास।",
    "Space for brands, telecom networks and utility equipment, from a few square feet up.": "ब्रांड, टेलीकॉम नेटवर्क और यूटिलिटी के उपकरणों के लिए जगह, कुछ वर्ग फ़ुट से शुरू।",
    "Warehousing": "वेयरहाउसिंग", "Dark store": "डार्क स्टोर", "Logistics hub": "लॉजिस्टिक्स हब", "Cross-dock & transit point": "क्रॉस-डॉक और ट्रांज़िट पॉइंट",
    "EV charging bay": "EV चार्जिंग बे", "Battery swap cabinet": "बैटरी स्वैप कैबिनेट", "Battery swap station": "बैटरी स्वैप स्टेशन", "E-bike rental & service point": "ई-बाइक किराया और सर्विस पॉइंट",
    "Café & coffee bar": "कैफ़े और कॉफ़ी बार", "Tea & snack counter": "चाय-नाश्ता काउंटर", "Quick-service restaurant": "क्विक-सर्विस रेस्टोरेंट", "Highway dhaba": "हाइवे ढाबा",
    "Convenience store": "कन्वीनियंस स्टोर", "Retail kiosk": "रिटेल कियोस्क", "Pharmacy": "दवा की दुकान", "Mobile & electronics store": "मोबाइल और इलेक्ट्रॉनिक्स स्टोर",
    "Site office": "साइट ऑफ़िस", "Branch office": "ब्रांच ऑफ़िस", "Sales & service point": "सेल्स और सर्विस पॉइंट", "Insurance & finance desk": "बीमा और फ़ाइनेंस डेस्क",
    "Grooming studio": "ग्रूमिंग स्टूडियो", "Laundry & ironing point": "लॉन्ड्री और प्रेस पॉइंट", "Tailoring studio": "सिलाई स्टूडियो", "Photo & print studio": "फ़ोटो और प्रिंट स्टूडियो",
    "Quick service hub": "क्विक सर्विस हब", "Tyre & puncture service": "टायर और पंचर सर्विस", "Vehicle battery sales & service": "गाड़ी की बैटरी: बिक्री और सर्विस", "Car wash & detailing": "कार वॉश और डिटेलिंग",
    "Clinic & first aid": "क्लिनिक और प्राथमिक उपचार", "Diagnostic sample collection": "जाँच के सैंपल का कलेक्शन", "Citizen service centre": "जन सेवा केंद्र", "Banking correspondent & ATM": "बैंक मित्र और ATM",
    "Hoarding & digital screen": "होर्डिंग और डिजिटल स्क्रीन", "Vending machines": "वेंडिंग मशीन", "Water ATM": "वॉटर ATM", "Telecom small cell": "टेलीकॉम स्मॉल सेल",

    /* home: outlets, map, swap, how it works */
    "Live on Infinch": "Infinch पर चालू", "Outlets you can book today": "आउटलेट जो आप आज बुक कर सकते हैं", "See all outlets": "सारे आउटलेट देखें",
    "The network": "नेटवर्क", "Every live outlet on one map": "हर चालू आउटलेट एक नक्शे पर",
    "Tap a pin to see the space and space rent, then open the outlet. Switch to Satellite to see the land from above. Sonipat and Panipat first, more districts as dealers join.": "किसी पिन पर टैप करके जगह और space rent देखिए, फिर आउटलेट खोलिए। ज़मीन को ऊपर से देखने के लिए Satellite चुनिए। शुरुआत सोनीपत और पानीपत से, डीलर जुड़ते जाएँगे तो और ज़िले खुलेंगे।",
    "With photos": "फ़ोटो के साथ", "EV or battery swap": "EV या बैटरी स्वैप",
    "Swap plaza": "स्वैप प्लाज़ा", "Many battery brands, one fuel station": "कई बैटरी ब्रांड, एक फ्यूल स्टेशन",
    "One outlet, several operators": "एक आउटलेट, कई ऑपरेटर", "Each company leases its own cabinet slot.": "हर कंपनी अपना कैबिनेट स्लॉट किराये पर लेती है।",
    "Site is ready": "साइट तैयार है", "Power point, canopy cover, CCTV and staff around the clock.": "बिजली का पॉइंट, कैनोपी की छत, CCTV और चौबीसों घंटे स्टाफ़।",
    "Placed safely": "सुरक्षित जगह पर", "Cabinets kept away from the fuel dispensing area as per norms.": "कैबिनेट नियमों के अनुसार फ्यूल भरने की जगह से दूर रखे जाते हैं।",
    "See battery swap slots": "बैटरी स्वैप स्लॉट देखें", "Green: charged battery ready. Amber: returned battery charging.": "हरा: चार्ज बैटरी तैयार। पीला: लौटाई गई बैटरी चार्ज हो रही है।",
    "Quick commerce": "क्विक कॉमर्स", "E-commerce logistics": "ई-कॉमर्स लॉजिस्टिक्स", "EV charging": "EV चार्जिंग", "Battery swapping": "बैटरी स्वैपिंग",
    "Fleet parking": "फ़्लीट पार्किंग", "Parcel lockers": "पार्सल लॉकर", "Retail kiosks": "रिटेल कियोस्क", "Tyre and service": "टायर और सर्विस",
    "How it works": "यह कैसे काम करता है", "From search to signed agreement": "खोज से लेकर साइन किए हुए एग्रीमेंट तक",
    "Browsing and asking are free. You pay only when you book.": "देखना और पूछना मुफ़्त है। पैसे सिर्फ़ बुकिंग पर लगते हैं।",
    "Find": "खोजें", "Search outlets by district, pin code, business type and features like EV charging.": "ज़िले, पिन कोड, बिज़नेस के प्रकार और EV चार्जिंग जैसी सुविधाओं से आउटलेट खोजिए।",
    "Ask": "पूछें", "Send an enquiry or WhatsApp. No sign-up needed to browse or ask.": "पूछताछ भेजिए या WhatsApp कीजिए। देखने या पूछने के लिए अकाउंट बनाना ज़रूरी नहीं।",
    "Book": "बुक करें", "Reserve with a ₹999 booking fee and half a month's space rent. Full terms are shown before you pay.": "₹999 की बुकिंग फ़ीस और आधे महीने के space rent से जगह रिज़र्व कीजिए। भुगतान से पहले पूरी शर्तें दिखाई जाती हैं।",
    "Verify and open": "जाँच और शुरुआत", "Your documents and planned activity are verified on site, the NFR Rent Agreement is signed with the oil company, and you open.": "आपके काग़ज़ और काम की मौक़े पर जाँच होती है, ऑयल कंपनी के साथ NFR Rent Agreement साइन होता है, और आप काम शुरू करते हैं।",
    "For businesses": "बिज़नेस के लिए", "Locations already on the main road": "लोकेशन जो पहले से मेन रोड पर हैं", "Lit and staffed through the night": "पूरी रात रोशनी और स्टाफ़",
    "Space rent fixed by policy, no haggling": "Space rent पॉलिसी से तय, कोई मोल-भाव नहीं", "Grow across towns with no capex": "बिना बड़े निवेश के कई शहरों में बढ़िए", "Browse spaces": "जगहें देखें",
    "For fuel station dealers": "फ्यूल स्टेशन डीलर के लिए", "Earn monthly space rent from idle land": "खाली पड़ी ज़मीन से हर महीने space rent कमाइए",
    "Share area and photos from your phone": "अपने फ़ोन से जगह का नाप और फ़ोटो भेजिए", "Space rent worked out from your oil company's rate card": "Space rent आपकी ऑयल कंपनी के rate card से निकलता है",
    "Monthly income, zero investment": "हर महीने कमाई, निवेश शून्य",

    /* enquiry form */
    "Get started": "शुरू करें", "Tell us what you need": "बताइए आपको क्या चाहिए",
    "Share the business type and city. The team replies within one working day with matching outlets and the space rent for each.": "बिज़नेस का प्रकार और शहर बताइए। टीम एक कार्यदिवस में सही आउटलेट और हर एक का space rent भेजती है।",
    "Share the business type, city and size. The team replies with matching outlets and the space rent for each.": "बिज़नेस का प्रकार, शहर और जगह का साइज़ बताइए। टीम सही आउटलेट और हर एक का space rent भेजती है।",
    "Share the city and size. The team replies with matching outlets and the space rent for each.": "शहर और जगह का साइज़ बताइए। टीम सही आउटलेट और हर एक का space rent भेजती है।",
    "Your name": "आपका नाम", "Full name": "पूरा नाम", "Mobile": "मोबाइल", "10-digit mobile": "10 अंकों का मोबाइल नंबर", "Company": "कंपनी", "Business name": "बिज़नेस का नाम",
    "City or district": "शहर या ज़िला", "e.g. Sonipat": "जैसे सोनीपत", "Area or slots needed": "कितनी जगह या स्लॉट चाहिए", "e.g. 1,000 sq ft or 4 slots": "जैसे 1,000 वर्ग फ़ुट या 4 स्लॉट",
    "How many locations": "कितनी लोकेशन", "Anything else": "और कुछ", "Timeline, power needs, preferred roads": "कब तक चाहिए, बिजली की ज़रूरत, पसंद की सड़कें",
    "Send enquiry": "पूछताछ भेजें", "WhatsApp instead": "WhatsApp पर भेजें", "Send on WhatsApp instead": "WhatsApp पर भेजें",

    /* find space */
    "Find space at a fuel station": "फ्यूल स्टेशन पर जगह खोजें",
    "Every outlet below is live, with area and monthly space rent worked out from the oil company's rate card. Filter, then open an outlet for photos and details.": "नीचे का हर आउटलेट चालू है, और उसकी जगह व मासिक space rent ऑयल कंपनी के rate card से निकाले गए हैं। फ़िल्टर लगाइए, फिर फ़ोटो और पूरी जानकारी के लिए आउटलेट खोलिए।",
    "Outlet, village or road": "आउटलेट, गाँव या सड़क", "Minimum area": "कम से कम जगह", "EV charger": "EV चार्जर", "Battery swap": "बैटरी स्वैप", "Sort": "क्रम", "Near me": "मेरे पास", "Clear filters": "फ़िल्टर हटाएँ",

    /* plans */
    "Membership": "सदस्यता", "Basic is free. Pro and Prime show more.": "Basic मुफ़्त है। Pro और Prime में ज़्यादा दिखता है।",
    "Every plan lets you search anywhere and book space. Basic opens 5 outlets in full; Pro opens up to 50 and adds full photos and due dates. Prime adds drone photos, a direct line to the RO dealer and a place in the queue for spaces about to fall free. Pro and Prime are a one-time fee, valid for one year.": "हर प्लान में कहीं भी खोज और बुकिंग कर सकते हैं। Basic में 5 आउटलेट पूरे खुलते हैं; Pro में 50 तक, साथ में सारी फ़ोटो और ख़ाली होने की तारीख़ें। Prime में ड्रोन फ़ोटो, RO डीलर से सीधी बात और जल्द ख़ाली होने वाली जगहों की कतार में जगह मिलती है। Pro और Prime की फ़ीस एक बार लगती है और एक साल चलती है।",
    "Look around and book a space.": "देखिए और जगह बुक कीजिए।", "for 1 year": "1 साल के लिए", "For a business choosing between a few towns.": "उस बिज़नेस के लिए जो कुछ शहरों में से चुन रहा है।",
    "Join Pro": "Pro लें", "Most complete": "सबसे पूरा", "For chains and fleets opening many locations.": "कई लोकेशन खोलने वाली चेन और फ़्लीट के लिए।", "Join Prime": "Prime लें",
    "Search by district, business type and pin code": "ज़िले, बिज़नेस के प्रकार और पिन कोड से खोज", "Outlets you can open in full (photos and details)": "आउटलेट जो पूरे खोल सकते हैं (फ़ोटो और जानकारी)",
    "Up to 50": "50 तक", "Photos of each outlet": "हर आउटलेट की फ़ोटो", "2: offered space and pump front": "2: दी जा रही जगह और पंप का सामने का हिस्सा",
    "Offered space, road, entry and exit, facilities": "दी जा रही जगह, सड़क, आने-जाने का रास्ता, सुविधाएँ", "All, including drone photos": "सारी, ड्रोन फ़ोटो समेत",
    "Book a space": "जगह बुक करें", "Due dates: when each occupied space falls free": "तारीख़ें: भरी हुई जगह कब ख़ाली होगी", "Call RO Dealer": "RO डीलर को कॉल",
    "Queue and quote for upcoming spaces": "आने वाली जगहों के लिए कतार और भाव", "Queue and quote": "कतार और भाव",
    "Booking any space carries a ₹999 booking fee, and a 5% platform fee applies on every space-rent payment. Sign-in with email or Google is coming soon; plans activate with it.": "हर बुकिंग पर ₹999 की बुकिंग फ़ीस लगती है, और हर space rent भुगतान पर 5% platform fee। ईमेल या Google से साइन-इन जल्द आ रहा है; प्लान उसी के साथ चालू होंगे।",
    "Prime members join the queue for a space that is about to fall free, such as one whose agreement ends next year.": "Prime सदस्य उस जगह की कतार में लग सकते हैं जो जल्द ख़ाली होने वाली है, जैसे जिसका एग्रीमेंट अगले साल ख़त्म हो रहा है।",
    "The queue is first come, first served: the first member in line gets the first offer.": "कतार पहले आओ, पहले पाओ पर चलती है: जो सबसे आगे है उसे पहला मौक़ा मिलता है।",
    "A member may also quote a monthly space rent. If no other quote arrives before the quote window closes, the quote goes forward to the oil company automatically.": "सदस्य मासिक space rent का अपना भाव भी दे सकता है। तय समय तक कोई और भाव न आए, तो वही भाव अपने-आप ऑयल कंपनी के पास चला जाता है।",
    "Spaces marked for bidding go to the highest valid bid instead.": "जिन जगहों पर बोली लगती है, वो सबसे ऊँची मान्य बोली को मिलती हैं।",
    "Prime members can call the dealer of an outlet directly to ask about the site. Numbers are shown only for dealers who agree to it.": "Prime सदस्य साइट के बारे में पूछने के लिए आउटलेट के डीलर को सीधे कॉल कर सकते हैं। नंबर सिर्फ़ उन डीलरों के दिखते हैं जो इसकी सहमति देते हैं।",
    "Read the full terms": "पूरी शर्तें पढ़ें", "Get Pro or Prime first": "Pro या Prime सबसे पहले पाइए", "Join before sign-in opens": "साइन-इन खुलने से पहले जुड़िए",
    "Tell us the plan you want. The team calls you to activate it as soon as sign-in opens.": "बताइए कौन सा प्लान चाहिए। साइन-इन खुलते ही टीम आपको कॉल करके प्लान चालू कर देगी।",

    /* dealers */
    "Earn monthly space rent from land your fuel station isn't using": "अपने फ्यूल स्टेशन की खाली पड़ी ज़मीन से हर महीने space rent कमाइए",
    "The Infinch team registers your outlet for you: drone and ground photography, area marking and a live listing, for a one-time fee of ₹4,999. Space rent follows your oil company's rate card, and Infinch finds a verified business.": "Infinch की टीम आपका आउटलेट रजिस्टर करती है: ड्रोन और ज़मीन से फ़ोटो, जगह की निशानदेही और चालू लिस्टिंग, एक बार की ₹4,999 फ़ीस में। Space rent आपकी ऑयल कंपनी के rate card से तय होता है, और Infinch जाँचा-परखा बिज़नेस ढूँढता है।",
    "Request registration": "रजिस्ट्रेशन के लिए कहें", "How registration works": "रजिस्ट्रेशन कैसे होता है", "Four steps to a monthly space rent": "मासिक space rent तक चार कदम",
    "Only the Infinch team registers outlets, so every listing has the same photo quality and checked area.": "आउटलेट सिर्फ़ Infinch की टीम रजिस्टर करती है, ताकि हर लिस्टिंग में एक जैसी फ़ोटो और जाँचा हुआ नाप हो।",
    "Request": "अनुरोध", "Send the form with your outlet details. Registration costs ₹4,999, one time.": "अपने आउटलेट की जानकारी के साथ फ़ॉर्म भेजिए। रजिस्ट्रेशन की फ़ीस ₹4,999 है, एक बार।",
    "Site visit": "साइट विज़िट", "The team visits with a drone and camera, measures the offered area and marks it on the photos.": "टीम ड्रोन और कैमरे के साथ आती है, दी जाने वाली जगह नापती है और फ़ोटो पर निशान लगाती है।",
    "Go live": "चालू", "Your outlet appears on the map with its space rent, worked out by policy.": "आपका आउटलेट नक्शे पर दिखने लगता है, पॉलिसी से निकले space rent के साथ।",
    "Earn monthly": "हर महीने कमाई", "When a verified business books, your share reaches you every billing cycle.": "जब जाँचा-परखा बिज़नेस बुक करता है, तो आपका हिस्सा हर बिलिंग चक्र में आप तक पहुँचता है।",
    "Policy-based space rent": "पॉलिसी से तय space rent", "Rates come from your oil company's commercial-space rate card, so nobody haggles.": "रेट आपकी ऑयल कंपनी के commercial-space rate card से आते हैं, इसलिए कोई मोल-भाव नहीं होता।",
    "Safe placement": "सुरक्षित जगह", "Every business is verified and placed outside the hazardous area, as per the Petroleum Rules, 2002 and PESO norms.": "हर बिज़नेस की जाँच होती है और उसे Petroleum Rules, 2002 और PESO के नियमों के अनुसार ख़तरे वाले क्षेत्र से बाहर रखा जाता है।",
    "You stay in control": "फ़ैसला आपका", "You choose which area to offer, and nothing goes live without your confirmation.": "कौन सी जगह देनी है ये आप चुनते हैं, और आपकी हामी के बिना कुछ भी चालू नहीं होता।",
    "Registration ₹4,999, one time": "रजिस्ट्रेशन ₹4,999, एक बार", "Request registration of your fuel station": "अपने फ्यूल स्टेशन के रजिस्ट्रेशन के लिए कहें",
    "The team calls you to fix the site visit. The fee is paid at the visit.": "टीम साइट विज़िट तय करने के लिए आपको कॉल करती है। फ़ीस विज़िट के समय दी जाती है।",
    "Dealer name": "डीलर का नाम", "Fuel station name": "फ्यूल स्टेशन का नाम", "Oil company": "ऑयल कंपनी", "RO / SAP code": "RO / SAP कोड", "If you know it": "अगर पता हो",
    "Area you can offer (sq ft)": "कितनी जगह दे सकते हैं (वर्ग फ़ुट)", "e.g. 1500": "जैसे 1500", "Type of space": "जगह का प्रकार", "Already on site": "साइट पर पहले से मौजूद", "Room for battery swap": "बैटरी स्वैप के लिए जगह",

    /* about, contact */
    "Built by people who run fuel networks": "उन लोगों ने बनाया जो फ्यूल नेटवर्क चलाते हैं",
    "India has more than 1.3 lakh fuel outlets on its highways and town roads. Most have open land that earns nothing. Infinch turns that land into ready business locations.": "भारत के हाइवे और शहरों की सड़कों पर 1.3 लाख से ज़्यादा फ्यूल आउटलेट हैं। ज़्यादातर के पास खुली ज़मीन है जो कुछ नहीं कमाती। Infinch उस ज़मीन को बिज़नेस की तैयार लोकेशन बनाता है।",
    "The name": "नाम", "Infinity and the finch": "Infinity और finch",
    "In 1835 Charles Darwin found that finches on the Galápagos had adapted to every island they lived on. One idle plot at a fuel station can adapt the same way: a dark store in one town, a swap station on a highway, a parcel point in a village. Infinite reach, infinite adaptability.": "1835 में Charles Darwin ने पाया कि Galápagos की finch चिड़ियाँ हर उस द्वीप के हिसाब से ढल गई थीं जहाँ वे रहती थीं। फ्यूल स्टेशन का एक खाली प्लॉट भी वैसे ही ढल सकता है: एक शहर में डार्क स्टोर, हाइवे पर स्वैप स्टेशन, गाँव में पार्सल पॉइंट। असीम पहुँच, हर बिज़नेस के लिए जगह।",
    "What we stand for": "हमारे उसूल", "How Infinch works": "Infinch कैसे काम करता है",
    "Fair, fixed space rent": "सही और तय space rent", "Space rent at every outlet follows the oil company's commercial-space rate card. Businesses see the final rate; nobody negotiates in the dark.": "हर आउटलेट का space rent ऑयल कंपनी के commercial-space rate card से तय होता है। बिज़नेस को आख़िरी रेट दिखता है; कोई अँधेरे में मोल-भाव नहीं करता।",
    "Verified outlets": "जाँचे हुए आउटलेट", "Areas and photos are checked before a listing goes live, and photos are approved one by one.": "लिस्टिंग चालू होने से पहले नाप और फ़ोटो जाँचे जाते हैं, और हर फ़ोटो अलग से मंज़ूर होती है।",
    "Zero capex for dealers": "डीलर का निवेश शून्य", "Dealers invest nothing. Businesses bring their setup; Infinch handles discovery, terms and billing.": "डीलर कुछ नहीं लगाता। बिज़नेस अपना सेटअप लाता है; खोज, शर्तें और बिलिंग Infinch संभालता है।",
    "Reach us": "हम तक पहुँचें", "Infinch office": "Infinch का ऑफ़िस", "Policies": "नीतियाँ", "How we deal with you": "हम आपसे कैसे पेश आते हैं",
    "Infinch is an independent platform. It is not an oil company and does not own the outlets listed. Every rule that applies to you is written down and open to read before you pay.": "Infinch एक स्वतंत्र प्लेटफ़ॉर्म है। यह ऑयल कंपनी नहीं है और लिस्ट किए गए आउटलेट इसके नहीं हैं। आप पर लागू हर नियम लिखा हुआ है और भुगतान से पहले पढ़ा जा सकता है।",
    "Start with one outlet. Grow to a hundred.": "एक आउटलेट से शुरू कीजिए। सौ तक पहुँचिए।", "Sonipat and Panipat are live. More districts open as dealers join.": "सोनीपत और पानीपत चालू हैं। डीलर जुड़ते जाएँगे तो और ज़िले खुलेंगे।",
    "Talk to the Infinch team": "Infinch की टीम से बात करें", "Ask about a space, a city or a partnership. The team replies within one working day.": "किसी जगह, शहर या साझेदारी के बारे में पूछिए। टीम एक कार्यदिवस में जवाब देती है।",

    /* category, type, outlet pages */
    "Category": "श्रेणी", "Business category": "बिज़नेस की श्रेणी", "Choose a type": "प्रकार चुनें", "Open a type to see its typical size and every outlet where it fits.": "कोई प्रकार खोलिए और उसका आम साइज़ व उसके लिए सही हर आउटलेट देखिए।",
    "What every site gives you": "हर साइट पर क्या मिलता है", "What the site gives you": "साइट पर क्या मिलता है", "Safety first": "सुरक्षा सबसे पहले",
    "All work follows the Petroleum Rules, 2002, PESO norms and the oil company's safety rules.": "सारा काम Petroleum Rules, 2002, PESO के नियमों और ऑयल कंपनी के सुरक्षा नियमों के अनुसार होता है।",
    "No open flame, smoking or welding near dispensers, tank fill points or vents.": "डिस्पेंसर, टैंक भरने की जगह या वेंट के पास खुली आग, धूम्रपान या वेल्डिंग नहीं।",
    "Food businesses cook on electric appliances only: induction, electric griddle, microwave. No LPG or open flame.": "खाने के बिज़नेस सिर्फ़ बिजली के उपकरणों पर पकाते हैं: इंडक्शन, इलेक्ट्रिक तवा, माइक्रोवेव। LPG या खुली आग नहीं।",
    "Tank fill points, the decantation area and fire equipment always stay clear.": "टैंक भरने की जगह, डीकैंटेशन क्षेत्र और आग बुझाने के उपकरण हमेशा ख़ाली रहते हैं।",
    "Your activity is verified on site before you set up.": "सेटअप से पहले आपके काम की मौक़े पर जाँच होती है।",
    "Other categories": "बाकी श्रेणियाँ", "Business space at a fuel station": "फ्यूल स्टेशन पर बिज़नेस की जगह", "See matching outlets": "सही आउटलेट देखें", "Typical size": "आम साइज़",
    "As per oil company policy": "ऑयल कंपनी की पॉलिसी के अनुसार", "Electric cooking only": "सिर्फ़ बिजली से खाना पकाना",
    "More in this category": "इस श्रेणी में और", "Live outlets": "चालू आउटलेट", "Outlets where this fits": "आउटलेट जहाँ यह चल सकता है", "Filter on the map": "नक्शे पर फ़िल्टर करें", "Show all outlets": "सारे आउटलेट दिखाएँ",
    "IndianOil outlet": "IndianOil आउटलेट", "Space on offer": "उपलब्ध जगह", "Location": "लोकेशन", "Open in Google Maps": "Google Maps में खोलें",
    "Every business must follow the Petroleum Rules, 2002 and PESO safety norms. Cooking or heat-based work is allowed only outside the hazardous area, with the oil company's approval.": "हर बिज़नेस को Petroleum Rules, 2002 और PESO के सुरक्षा नियम मानने होंगे। खाना पकाना या गर्मी वाला काम सिर्फ़ ख़तरे वाले क्षेत्र के बाहर, ऑयल कंपनी की मंज़ूरी से हो सकता है।",
    "Enquire about this outlet": "इस आउटलेट के बारे में पूछें", "Monthly space rent": "मासिक space rent", "Book this space": "यह जगह बुक करें", "Ask a question first": "पहले सवाल पूछें",
    "Call RO Dealer is a Prime feature.": "RO डीलर को कॉल Prime की सुविधा है।",
    "Until sign-in opens, the Infinch team connects you: call +91 99103 25203, or leave your number and email below.": "साइन-इन खुलने तक Infinch की टीम आपको जोड़ती है: +91 99103 25203 पर कॉल कीजिए, या नीचे अपना नंबर और ईमेल छोड़िए।",
    "Connect me": "मुझे जोड़ें", "WhatsApp the team": "टीम को WhatsApp करें", "Call +91 99103 25203": "+91 99103 25203 पर कॉल करें",
    "Need a closed shop or office?": "बंद दुकान या ऑफ़िस चाहिए?", "See ready structures": "तैयार ढाँचे देखें",
    "Space rent as per the oil company's commercial-space policy, excluding GST. A 5% platform fee applies on every payment. The space is yours from the day the oil company accepts your booking.": "Space rent ऑयल कंपनी की commercial-space पॉलिसी के अनुसार, GST अलग। हर भुगतान पर 5% platform fee लगती है। जिस दिन ऑयल कंपनी आपकी बुकिंग मंज़ूर करती है, उसी दिन से जगह आपकी है।",
    "Close by": "पास में", "Nearby outlets": "आस-पास के आउटलेट",
    "Open outlet": "आउटलेट खोलें", "View outlet": "आउटलेट देखें", "per month": "प्रति माह", "a month": "प्रति माह", "Available": "उपलब्ध", "Booked": "बुक हो चुका",
    "No outlets match these filters.": "इन फ़िल्टर से कोई आउटलेट नहीं मिला।"
  };

  /* patterns for text that carries a number */
  var RX = [
    [/^(\d+) business types \+ others$/, "$1 तरह के बिज़नेस + अन्य"],
    [/^(\d+) types$/, "$1 प्रकार"],
    [/^\+(\d+) more and others$/, "+$1 और, व अन्य"],
    [/^See all (\d+) business types$/, "सारे $1 तरह के बिज़नेस देखें"],
    [/^(\d+) outlets?$/, "$1 आउटलेट"]
  ];

  function norm(t) { return t.replace(/\s+/g, " ").replace(/[’‘]/g, "'").trim(); }
  function tr(t) {
    var k = norm(t); if (!k) return null;
    if (Object.prototype.hasOwnProperty.call(D, k)) return D[k];
    for (var i = 0; i < RX.length; i++) if (RX[i][0].test(k)) return k.replace(RX[i][0], RX[i][1]);
    return null;
  }
  var SKIP = { SCRIPT: 1, STYLE: 1, NOSCRIPT: 1, TEXTAREA: 1, CODE: 1 };
  function walk(root) {
    if (!root) return;
    if (root.nodeType === 3) { one(root); return; }
    if (root.nodeType !== 1 || SKIP[root.tagName] || root.closest && root.closest("[data-no-i18n],.prose")) return;
    attrs(root);
    var w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT | NodeFilter.SHOW_ELEMENT, {
      acceptNode: function (n) {
        if (n.nodeType === 1) return (SKIP[n.tagName] || n.hasAttribute("data-no-i18n") || n.classList.contains("prose")) ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_ACCEPT;
        return NodeFilter.FILTER_ACCEPT;
      }
    }), n, list = [];
    while ((n = w.nextNode())) list.push(n);
    list.forEach(function (x) { if (x.nodeType === 3) one(x); else attrs(x); });
  }
  function one(n) {
    var v = n.nodeValue; if (!v || !/[A-Za-z]/.test(v)) return;
    var h = tr(v); if (h == null || h === norm(v)) return;
    var lead = v.match(/^\s*/)[0], tail = v.match(/\s*$/)[0];
    n.nodeValue = lead + h + tail;
  }
  function attrs(el) {
    ["placeholder", "aria-label", "title"].forEach(function (a) {
      var v = el.getAttribute && el.getAttribute(a); if (!v) return;
      var h = tr(v); if (h != null) el.setAttribute(a, h);
    });
    if (el.tagName === "OPTION") { var h2 = tr(el.textContent); if (h2 != null) el.textContent = h2; }
  }

  function apply() {
    document.querySelectorAll("[data-hi]").forEach(function (el) { el.innerHTML = el.getAttribute("data-hi"); el.removeAttribute("data-hi"); });
    walk(document.body);
    new MutationObserver(function (ms) {
      ms.forEach(function (m) {
        if (m.type === "characterData") { one(m.target); return; }
        m.addedNodes.forEach(function (n) { walk(n); });
      });
    }).observe(document.body, { childList: true, subtree: true, characterData: true });
    if (document.querySelector(".prose")) {
      var p = document.querySelector(".prose"), note = document.createElement("p");
      note.className = "muted"; note.setAttribute("data-no-i18n", "");
      note.textContent = "यह पेज अंग्रेज़ी में है। क़ानूनी मामलों में अंग्रेज़ी वाला पाठ ही मान्य है।";
      p.insertBefore(note, p.firstChild);
    }
  }

  function buttons() {
    document.querySelectorAll("[data-lang-toggle]").forEach(function (b) {
      b.textContent = HI ? "EN" : "हिं";
      b.setAttribute("aria-label", HI ? "Switch to English" : "हिंदी में देखें");
      b.setAttribute("title", HI ? "English" : "हिंदी");
      b.addEventListener("click", function () {
        try { localStorage.setItem(KEY, HI ? "en" : "hi"); } catch (e) {}
        location.reload();
      });
    });
  }

  buttons();
  if (HI) { document.documentElement.classList.add("lang-hi"); apply(); }
  window.IFLANG = { lang: HI ? "hi" : "en", t: function (s) { return HI ? (tr(s) || s) : s; } };
})();
