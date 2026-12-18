// Infinch – fill these 4 values once (Supabase > Project Settings > API)
window.INFINCH = {
  SUPABASE_URL: "https://ylmfvqajtfhuxfchcsio.supabase.co",
  SUPABASE_ANON_KEY: "sb_publishable_Owby6_ooMPpiWgjec2dIGg_Nx5Srsrt",
  WHATSAPP_NUMBER: "919910325203",          // enquiries from website land here
  PHOTO_BUCKET: "ro-photos",
  BOOKING_FEE: 999,
  PLATFORM_FEE_PCT: 5,
  // Forecourt promotion: rate per day (excluding GST). Metro rate applies when the outlet's district or city is in METRO_CITIES. Rates to be confirmed with the oil company.
  PROMO_RATE_DAY: { metro: 20000, other: 10000 },
  METRO_CITIES: ["Delhi", "New Delhi", "Mumbai", "Bengaluru", "Bangalore", "Chennai"],
  // Quote-your-rent plan: lowest offer the form accepts, as % of the listed rent (not shown to customers).
  QUOTE_MIN_PCT: 60,
  PROMO_MAX_DAYS: 31,
  PROMO_LEAD_DAYS: 3,
  // Paste the Razorpay payment page / payment link here once the account is live. Empty = team calls to collect payment.
  PAYMENT_LINK: "",
  // Portacabin / container partner for businesses that need a covered structure. Fill when a partner is signed.
  STRUCTURE_PARTNER: { name: "Metastar Infra Pvt. Ltd.", contact: "Ashish Sharma", phone: "+918199099994", website: "https://metastarindia.com", page: "/structures.html" }
};
window.sb = window.supabase.createClient(INFINCH.SUPABASE_URL, INFINCH.SUPABASE_ANON_KEY);
window.esc = s => String(s ?? "").replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
window.inr = n => (n == null || n === "") ? "" : "₹" + Number(n).toLocaleString("en-IN", {maximumFractionDigits: 0});
window.photoUrl = p => !p ? "" : (p.startsWith("/") || p.startsWith("http")) ? p : sb.storage.from(INFINCH.PHOTO_BUCKET).getPublicUrl(p).data.publicUrl;
