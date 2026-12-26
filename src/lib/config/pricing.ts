export const GST_RATE = 0.18;

export const PRICING_PLANS = {
  solo: {
    id: "solo",
    name: "Solo Clinic",
    subtitle: "Independent Single-Doctor Practice",
    price: "₹18,000",
    priceRange: "₹18,000–₹24,000/yr + GST",
    basePrice: 18000,
    duration: "per year + GST",
    shortDuration: "/ yr + GST",
    description:
      "Your clinic's own branded booking portal and live OPD queue — 0% marketplace commission.",
    badge: null,
    features: [
      "Branded Clinic Booking Portal (/clinic/your-name)",
      "Installable Patient PWA (0% Practo Commission)",
      "Live Token Queue & Patient Phone Tracking",
      "QR Check-in Code (Printable Digital Pack)",
      "Digital Rx PDF, Visit Receipt & Follow-up Recall",
      "Standard WhatsApp Onboarding Support",
    ],
    note: "Physical acrylic standees & custom setup billed separately.",
    popular: false,
  },
  polyclinic: {
    id: "polyclinic",
    name: "Branded Polyclinic",
    subtitle: "Specialty Center & Multi-Doctor OPD",
    price: "₹75,000",
    priceRange: "₹50,000–₹75,000 setup + ₹60,000–₹1,20,000/yr",
    foundingOffer: "Dec 31 Founding Offer: ₹75,000–₹1,00,000 all-in Year 1",
    basePrice: 75000,
    duration: "Year 1 all-in + GST (Founding)",
    shortDuration: "/ yr 1 + GST",
    description:
      "Full white-glove setup for Dental, Eye, Skin/Hair, Ortho & IVF centers ready to own their patient brand.",
    badge: "Recommended • Dec 31 Founding Offer",
    features: [
      "Everything in Solo Clinic for Multi-Doctor OPD",
      "Live Waiting Room TV Token Queue Display",
      "Reception QR Check-in Standee & Print Kit",
      "Automated Appointment & Follow-up Recall Cron",
      "Custom Clinic Domain & Branded WhatsApp Templates",
      "Role-Based Access (Doctors & Reception Desk)",
      "On-Site / Priority Setup & Staff Training",
    ],
    note: "Standard pricing: ₹50K–₹75K setup + ₹60K–₹1.2L/yr + GST.",
    popular: true,
  },
  enterprise: {
    id: "enterprise",
    name: "Healthcare Chain",
    subtitle: "White-Label Multi-Branch Network",
    price: "Custom",
    priceRange: "Custom from ₹1,50,000 setup",
    basePrice: 0,
    duration: "from ₹1,50,000 setup + GST",
    shortDuration: "/ custom",
    description:
      "For multi-branch specialty chains, diagnostic groups & white-label healthcare networks.",
    badge: "Multi-Branch & White-Label",
    features: [
      "Multi-Branch & Multi-Doctor Command Dashboard",
      "Full White-Label Branding & Custom Domain Routing",
      "Dedicated Infrastructure & Priority SLA",
      "Concierge Clinic Onboarding & Data Migration",
      "Dedicated Account Lead & Priority Phone Support",
    ],
    note: "Scoped to branch count, doctors & custom integration needs.",
    popular: false,
  },
} as const;

export type PlanId = keyof typeof PRICING_PLANS;

/** Single source of truth for Razorpay checkout & signature verification (in paise, incl. 18% GST). */
export const CHECKOUT_PLANS = {
  solo: {
    name: PRICING_PLANS.solo.name,
    baseRupees: PRICING_PLANS.solo.basePrice,
    gstRupees: Math.round(PRICING_PLANS.solo.basePrice * GST_RATE),
    amountPaise: Math.round(PRICING_PLANS.solo.basePrice * (1 + GST_RATE) * 100),
    durationMonths: 12,
  },
  polyclinic: {
    name: PRICING_PLANS.polyclinic.name,
    baseRupees: PRICING_PLANS.polyclinic.basePrice,
    gstRupees: Math.round(PRICING_PLANS.polyclinic.basePrice * GST_RATE),
    amountPaise: Math.round(PRICING_PLANS.polyclinic.basePrice * (1 + GST_RATE) * 100),
    durationMonths: 12,
  },
} as const;

export type CheckoutPlanId = keyof typeof CHECKOUT_PLANS;

/** Display labels for historical subscriptions already stored in DB. */
export const LEGACY_PLAN_LABELS: Record<string, { name: string; price: string; shortDuration: string }> = {
  quarterly: { name: "Legacy Quarterly", price: "₹2,999", shortDuration: "/ 3 mo" },
  yearly: { name: "Legacy Annual", price: "₹9,999", shortDuration: "/ yr" },
};
