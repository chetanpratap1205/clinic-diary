"use client";

import { useState } from "react";
import {
  ShieldCheck,
  TrendingUp,
  FlaskConical,
  Building2,
  Pill,
  CheckCircle2,
  Zap,
  Phone,
  MessageSquare,
  Lock,
  Sparkles,
  BarChart3,
  BadgeCheck,
  FileCheck2,
  Check,
  Copy,
  Crown,
  Globe,
  Banknote,
  Target,
  ChevronRight,
  Mail,
  Calculator,
  ArrowRightLeft,
  Boxes,
  Truck,
  CircleDollarSign,
  Stethoscope,
  Clock,
  Activity,
  Layers,
  HeartHandshake,
} from "lucide-react";

export function NotionPharmaPitchClient() {
  const [clinicCount, setClinicCount] = useState<number>(25);
  const [activeTab, setActiveTab] = useState<"formulary" | "labs" | "telemetry">("formulary");
  const [copied, setCopied] = useState<boolean>(false);

  // ── AUDITABLE COMMERCIAL & CLINICAL METRICS ──
  // Based on realistic Tier-2 OPD clinic operations (20 patients/day, 26 consulting days/month)
  const consultationsPerClinicPerDay = 20;
  const consultingDaysPerMonth = 26;
  const monthlyConsultations = clinicCount * consultationsPerClinicPerDay * consultingDaysPerMonth;

  // 1. Notion Pharma OPD Brand Prescription Retention & Recall
  // In traditional paper prescriptions, chemist substitution exceeds 35-40% due to trade margin competition.
  // With digital standardized prescriptions featuring Notion's verified brand monographs, substitution drops significantly.
  const relevantRxRate = 0.45; // 45% of OPD consultations fit Notion's acute/chronic/gastro/antibiotic lines
  const targetedMonthlyConsultations = Math.round(monthlyConsultations * relevantRxRate);
  const avgRxValue = 280; // Realistic OPD basket value (Pantamac-DSR, Megafenac-SP, Cefurox-CV, Montemac-L)
  const brandPrescriptionVolume = Math.round(targetedMonthlyConsultations * avgRxValue * 0.28); // 28% physician brand choice
  const mfrNetMargin = 0.22; // 22% realistic net manufacturer margin post-distribution & trade expenses
  const monthlyPharmaValue = Math.round(brandPrescriptionVolume * mfrNetMargin);

  // 2. Nandini / Nandani Medical Laboratories Pathology Bridge
  // 18% of routine OPD consultations require diagnostic investigations
  const testRequisitionRate = 0.18;
  const totalLabRequests = Math.round(monthlyConsultations * testRequisitionRate);
  const labCaptureRate = 0.25; // 25% of patients opt for digital home collection or visit the partner lab center
  const monthlyLabOrders = Math.round(totalLabRequests * labCaptureRate);
  const avgTestBasket = 450; // CBC, Blood Sugar, Lipid, LFT/KFT, Urine Routine
  const monthlyLabRevenue = Math.round(monthlyLabOrders * avgTestBasket);
  const labOperatingMargin = 0.55; // 55% diagnostic gross operating margin
  const monthlyLabProfit = Math.round(monthlyLabRevenue * labOperatingMargin);

  // 3. Field Force ROI Amplification
  // Instead of eliminating MRs, software amplifies field efficiency:
  // Cuts rep waiting friction by 50% and provides structured digital doctor engagement collateral.
  const estimatedFieldMultiplierValue = Math.round(clinicCount * 1200); // Measurable time & sampling efficiency per active clinic

  // Consolidated Net Monthly Impact
  const totalMonthlyBenefit = monthlyPharmaValue + monthlyLabProfit + estimatedFieldMultiplierValue;
  const totalAnnualBenefitCr = ((totalMonthlyBenefit * 12) / 10000000).toFixed(2);
  const totalAnnualGrossVolumeCr = (((brandPrescriptionVolume + monthlyLabRevenue) * 12) / 10000000).toFixed(2);

  const whatsappPitchUrl =
    "https://wa.me/918077170715?text=" +
    encodeURIComponent(
      "Hi Chetan, I reviewed the Doctor Diary executive strategic briefing for Notion Pharma & Nandini Labs. Let's schedule a 20-minute discussion in Indore."
    );

  const phoneCallUrl = "tel:+918077170715";
  const emailUrl =
    "mailto:chetan.pratap@naturexpress.in?subject=" +
    encodeURIComponent("Confidential: Doctor Diary Strategic Partnership - Notion Pharma & Nandini Labs");

  const copyProposalSummary = () => {
    const summary = `Executive Summary - Doctor Diary Strategic Partnership (Notion Pharma & Nandini Labs):
- Target Pilot Scope: ${clinicCount} Active Private Clinics (Indore & Malwa Hub)
- Projected Annual Ecosystem Volume: ₹${totalAnnualGrossVolumeCr} Crore
- Net Monthly Partner Value Creation: ₹${(totalMonthlyBenefit / 100000).toFixed(2)} Lakhs
- Recommended Next Step: 90-Day Paid Pilot (25 Clinics) @ ₹2.50 Lakhs
- Founder Contact: Chetan Pratap (+91 80771 70715 • chetan.pratap@naturexpress.in)`;
    navigator.clipboard.writeText(summary);
    setCopied(true);
    setTimeout(() => setCopied(false), 2500);
  };

  return (
    <div className="min-h-screen bg-[#F8FAFC] text-slate-800 font-sans selection:bg-emerald-600 selection:text-white pb-20">

      {/* ── TOP EXECUTIVE BANNER (CLEAN ENTERPRISE HEADER) ── */}
      <div className="sticky top-0 z-50 bg-white/95 backdrop-blur-md border-b border-slate-200 shadow-xs px-4 py-3">
        <div className="max-w-6xl mx-auto flex items-center justify-between gap-3 text-xs">
          <div className="flex items-center gap-2 font-mono font-bold text-emerald-800 tracking-wide">
            <span className="w-2.5 h-2.5 rounded-full bg-emerald-600 animate-pulse" />
            <Lock className="w-3.5 h-3.5 text-emerald-700" />
            <span>CONFIDENTIAL STRATEGIC PROPOSAL • HEALTHCARE TECHNOLOGY INTEGRATION</span>
          </div>
          <div className="hidden sm:flex items-center gap-2 text-slate-600 font-medium">
            Prepared Exclusively for: <strong className="text-slate-900 font-bold">Shantanu Kharia</strong> (Director, Notion Pharma &amp; Nandini Medical Laboratories)
          </div>
        </div>
      </div>

      <div className="max-w-5xl mx-auto px-4 sm:px-6 lg:px-8 py-8 sm:py-16 space-y-12 sm:space-y-16">

        {/* ── HERO BANNER & STRATEGIC POSITIONING ── */}
        <div className="bg-white rounded-3xl p-6 sm:p-10 lg:p-12 border border-slate-200 shadow-sm space-y-6">
          <div className="inline-flex items-center gap-2 px-3.5 py-1.5 rounded-full bg-emerald-50 border border-emerald-200 text-emerald-800 text-xs sm:text-sm font-semibold">
            <Sparkles className="w-4 h-4 text-emerald-600" />
            Next-Generation Clinical Workflow &amp; Doctor Engagement Gateway • Indore &amp; Malwa Hub
          </div>

          <h1 className="text-3xl sm:text-5xl font-black text-slate-900 tracking-tight leading-[1.18]">
            Transform Clinic Outreach From Intermittent MR Visits To <br className="hidden sm:block" />
            <span className="text-emerald-700 underline decoration-emerald-300 underline-offset-6">
              Continuous Digital Presence on the Doctor&apos;s Desk.
            </span>
          </h1>

          <p className="text-base sm:text-xl text-slate-600 max-w-3xl leading-relaxed">
            A private executive briefing for <strong className="text-slate-900 font-bold">Shantanu Kharia</strong> on deploying{" "}
            <span className="text-emerald-800 font-semibold underline decoration-emerald-400">Doctor Diary</span> across private clinics in Indore. 
            Empower your field force, enhance brand adherence for <strong className="text-slate-900 font-bold">Notion Pharma&apos;s</strong> core OPD portfolio, 
            and create a direct digital pathology bridge for <strong className="text-slate-900 font-bold">Nandini Medical Laboratories</strong> — 
            built strictly under ethical, compliant medical workflow standards.
          </p>

          <div className="pt-2 flex flex-col sm:flex-row items-center gap-4">
            <a
              href={whatsappPitchUrl}
              target="_blank"
              rel="noopener noreferrer"
              className="w-full sm:w-auto px-8 py-4 rounded-2xl bg-emerald-700 hover:bg-emerald-800 text-white font-bold text-base shadow-md shadow-emerald-700/20 flex items-center justify-center gap-2.5 transition-all transform hover:-translate-y-0.5"
            >
              <MessageSquare className="w-5 h-5" />
              Schedule 20-Minute Meeting in Indore
            </a>
            <a
              href="#roi-simulator"
              className="w-full sm:w-auto px-6 py-4 rounded-2xl bg-slate-100 hover:bg-slate-200 text-slate-800 font-semibold text-base border border-slate-300/80 flex items-center justify-center gap-2 transition-all"
            >
              <Calculator className="w-4 h-4 text-emerald-700" />
              Examine Staged Value Model
            </a>
          </div>

          <div className="pt-4 border-t border-slate-100 flex flex-wrap items-center gap-6 text-xs text-slate-600 font-medium">
            <span className="flex items-center gap-1.5"><BadgeCheck className="w-4 h-4 text-emerald-600" /> UCPMP 2024 &amp; NMC Ethics Compliant</span>
            <span className="flex items-center gap-1.5"><BadgeCheck className="w-4 h-4 text-emerald-600" /> DPDP Act 2023 Patient Privacy Protected</span>
            <span className="flex items-center gap-1.5"><BadgeCheck className="w-4 h-4 text-emerald-600" /> Field Rep Force Multiplier</span>
            <span className="flex items-center gap-1.5"><BadgeCheck className="w-4 h-4 text-emerald-600" /> Live Production Codebase</span>
          </div>
        </div>

        {/* ── THE 3 STRATEGIC CHALLENGES WE SOLVE ── */}
        <div className="bg-white rounded-3xl p-6 sm:p-8 border border-slate-200 shadow-sm space-y-6">
          <div className="flex items-center gap-3">
            <div className="w-10 h-10 rounded-xl bg-blue-50 border border-blue-200 flex items-center justify-center text-blue-700">
              <Activity className="w-5 h-5" />
            </div>
            <div>
              <h3 className="text-xl font-bold text-slate-900">The 3 Structural Bottlenecks in Regional Pharma Marketing</h3>
              <p className="text-xs sm:text-sm text-slate-500">Addressing the day-to-day challenges faced by Notion Pharma &amp; Nandini Labs in the Malwa territory:</p>
            </div>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-3 gap-5">
            <div className="p-5 rounded-2xl bg-slate-50 border border-slate-200/90 space-y-2.5">
              <span className="text-[11px] font-mono font-bold text-indigo-700 uppercase tracking-wider">Challenge 1: Retail Chemist Substitution</span>
              <h4 className="font-bold text-slate-900 text-base">Uncontrolled Molecule Leakage</h4>
              <p className="text-xs text-slate-600 leading-relaxed">
                Even when a doctor intends to write your brand, handwritten prescriptions are frequently substituted at retail chemists near Dawa Bazar and hospital clusters. Standardized digital prescriptions lock in exact molecule names, dosage, and brand specifications, eliminating counter substitution.
              </p>
            </div>

            <div className="p-5 rounded-2xl bg-slate-50 border border-slate-200/90 space-y-2.5">
              <span className="text-[11px] font-mono font-bold text-emerald-700 uppercase tracking-wider">Challenge 2: Field Force Friction</span>
              <h4 className="font-bold text-slate-900 text-base">45-Second Hurried Detailing</h4>
              <p className="text-xs text-slate-600 leading-relaxed">
                Your medical representatives wait 1–2 hours in crowded OPD clinics for 45 seconds of distracted conversation. When your field team equips partner doctors with Doctor Diary, they bring genuine technological value to the clinic, turning a transactional visit into a lasting institutional partnership.
              </p>
            </div>

            <div className="p-5 rounded-2xl bg-slate-50 border border-slate-200/90 space-y-2.5">
              <span className="text-[11px] font-mono font-bold text-teal-700 uppercase tracking-wider">Challenge 3: Offline Diagnostic Leakage</span>
              <h4 className="font-bold text-slate-900 text-base">Lost Pathology Orders</h4>
              <p className="text-xs text-slate-600 leading-relaxed">
                Nandini Medical Laboratories operates state-of-the-art diagnostic testing hubs, yet paper lab slips leave patients free to walk into competing collection centers. A digital requisition flow with 1-tap WhatsApp home collection directly connects patients with your phlebotomy team.
              </p>
            </div>
          </div>
        </div>

        {/* ── THE LIVE WORKING SOFTWARE (3 FOCUSED WORKFLOWS) ── */}
        <div className="bg-white rounded-3xl p-6 sm:p-10 border border-slate-200 shadow-sm space-y-6">
          <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4">
            <div>
              <span className="text-xs font-mono font-bold text-emerald-700 uppercase tracking-wider">Live Production Platform</span>
              <h2 className="text-2xl sm:text-3xl font-black text-slate-900 mt-0.5">
                Already Engineered &amp; Operational
              </h2>
              <p className="text-xs sm:text-sm text-slate-500 mt-1">
                Zero theoretical concepts. The Doctor Diary clinical engine is fully built on Next.js, PostgreSQL, and Supabase:
              </p>
            </div>

            <div className="flex items-center gap-1.5 bg-slate-100 p-1 rounded-xl border border-slate-200 text-xs font-bold">
              <button
                onClick={() => setActiveTab("formulary")}
                className={`px-3 py-2 rounded-lg transition-all ${
                  activeTab === "formulary" ? "bg-white text-emerald-800 shadow-xs" : "text-slate-600 hover:text-slate-900"
                }`}
              >
                1. Smart OPD Formulary
              </button>
              <button
                onClick={() => setActiveTab("labs")}
                className={`px-3 py-2 rounded-lg transition-all ${
                  activeTab === "labs" ? "bg-white text-emerald-800 shadow-xs" : "text-slate-600 hover:text-slate-900"
                }`}
              >
                2. Nandini Diagnostic Hub
              </button>
              <button
                onClick={() => setActiveTab("telemetry")}
                className={`px-3 py-2 rounded-lg transition-all ${
                  activeTab === "telemetry" ? "bg-white text-emerald-800 shadow-xs" : "text-slate-600 hover:text-slate-900"
                }`}
              >
                3. Territory Analytics
              </button>
            </div>
          </div>

          {/* Tab 1: Smart OPD Formulary */}
          {activeTab === "formulary" && (
            <div className="p-6 rounded-2xl bg-emerald-50/50 border border-emerald-200/80 space-y-4">
              <div className="flex items-center justify-between">
                <div className="flex items-center gap-2">
                  <Pill className="w-5 h-5 text-emerald-700" />
                  <h4 className="font-bold text-slate-900">Clinically Assisted OPD Prescribing &amp; Smart Formulary</h4>
                </div>
                <span className="text-xs font-bold px-2 py-0.5 rounded-full bg-emerald-100 text-emerald-800 border border-emerald-300">
                  Instant Search &amp; Quick-Picks
                </span>
              </div>
              <p className="text-xs sm:text-sm text-slate-600 leading-relaxed">
                Physicians consult 30–50 patients daily under intense time pressure. Doctor Diary provides instant auto-complete with verified brand monographs, dosages, and contraindications. Notion Pharma&apos;s OPD portfolio is configured for effortless 1-tap addition:
              </p>

              <div className="grid grid-cols-1 sm:grid-cols-2 gap-3 pt-2">
                <div className="p-3.5 rounded-xl bg-white border border-slate-200 shadow-xs flex items-center justify-between">
                  <div>
                    <div className="font-bold text-slate-900 text-sm">Cap. Pantamac-DSR (OD before food)</div>
                    <div className="text-[11px] text-slate-500">Pantoprazole 40mg + Domperidone 30mg SR • Gastro</div>
                  </div>
                  <span className="text-xs font-semibold px-2 py-1 bg-emerald-50 text-emerald-700 rounded-md border border-emerald-200">Verified Monograph</span>
                </div>
                <div className="p-3.5 rounded-xl bg-white border border-slate-200 shadow-xs flex items-center justify-between">
                  <div>
                    <div className="font-bold text-slate-900 text-sm">Tab. Megafenac-SP (BD pc)</div>
                    <div className="text-[11px] text-slate-500">Aceclofenac 100mg + Paracetamol 325mg + Serratio 15mg</div>
                  </div>
                  <span className="text-xs font-semibold px-2 py-1 bg-emerald-50 text-emerald-700 rounded-md border border-emerald-200">Verified Monograph</span>
                </div>
                <div className="p-3.5 rounded-xl bg-white border border-slate-200 shadow-xs flex items-center justify-between">
                  <div>
                    <div className="font-bold text-slate-900 text-sm">Tab. Cefurox-CV 500 (BD pc)</div>
                    <div className="text-[11px] text-slate-500">Cefuroxime Axetil 500mg + Clavulanic Acid 125mg • Antibiotic</div>
                  </div>
                  <span className="text-xs font-semibold px-2 py-1 bg-emerald-50 text-emerald-700 rounded-md border border-emerald-200">Verified Monograph</span>
                </div>
                <div className="p-3.5 rounded-xl bg-white border border-slate-200 shadow-xs flex items-center justify-between">
                  <div>
                    <div className="font-bold text-slate-900 text-sm">Tab. Montemac-L (HS)</div>
                    <div className="text-[11px] text-slate-500">Montelukast 10mg + Levocetirizine 5mg • Anti-Allergic</div>
                  </div>
                  <span className="text-xs font-semibold px-2 py-1 bg-emerald-50 text-emerald-700 rounded-md border border-emerald-200">Verified Monograph</span>
                </div>
              </div>

              <div className="text-xs text-emerald-900 bg-white/90 p-3 rounded-xl border border-emerald-200 flex items-start gap-2">
                <ShieldCheck className="w-4 h-4 text-emerald-700 flex-shrink-0 mt-0.5" />
                <span>
                  <strong>Ethical &amp; Clinical Compliance:</strong> Prescribers retain 100% independent clinical discretion. Generic alternatives and open search remain accessible at all times, ensuring strict conformity with UCPMP 2024 and NMC guidelines.
                </span>
              </div>
            </div>
          )}

          {/* Tab 2: Nandini Diagnostic Hub */}
          {activeTab === "labs" && (
            <div className="p-6 rounded-2xl bg-teal-50/50 border border-teal-200/80 space-y-4">
              <div className="flex items-center justify-between">
                <div className="flex items-center gap-2">
                  <FlaskConical className="w-5 h-5 text-teal-700" />
                  <h4 className="font-bold text-slate-900">Seamless Diagnostic Connectivity for Nandini Medical Laboratories</h4>
                </div>
                <span className="text-xs font-bold px-2 py-0.5 rounded-full bg-teal-100 text-teal-800 border border-teal-300">
                  Digital Lab Bridge
                </span>
              </div>
              <p className="text-xs sm:text-sm text-slate-600 leading-relaxed">
                When a physician advises routine blood investigations, Doctor Diary generates a clean, standardized requisition slip with a dedicated WhatsApp integration for instant home sample pickup:
              </p>

              <div className="p-4 rounded-xl bg-white border border-teal-200 shadow-xs space-y-3">
                <div className="flex items-center justify-between border-b border-slate-100 pb-2">
                  <span className="font-mono text-xs font-bold text-teal-800 uppercase tracking-wide">
                    Diagnostic Partner: NANDINI MEDICAL LABORATORIES (INDORE)
                  </span>
                  <span className="text-[11px] text-slate-500">Central Processing Lab &amp; Collection Hubs</span>
                </div>
                <div className="flex flex-wrap gap-2 pt-1">
                  <span className="px-2.5 py-1 rounded-md bg-teal-50 text-teal-800 text-xs font-semibold border border-teal-200">Complete Blood Count (CBC)</span>
                  <span className="px-2.5 py-1 rounded-md bg-teal-50 text-teal-800 text-xs font-semibold border border-teal-200">Lipid Profile &amp; Cardiac Markers</span>
                  <span className="px-2.5 py-1 rounded-md bg-teal-50 text-teal-800 text-xs font-semibold border border-teal-200">HbA1c &amp; Fasting Blood Sugar</span>
                  <span className="px-2.5 py-1 rounded-md bg-teal-50 text-teal-800 text-xs font-semibold border border-teal-200">Liver &amp; Kidney Function Tests (LFT / KFT)</span>
                </div>
                <p className="text-[11px] text-slate-600">
                  Patient receives an automated WhatsApp alert with 1-click booking for Nandini phlebotomist home collection, keeping the investigation within your network.
                </p>
              </div>

              <div className="text-xs text-teal-900 bg-white/90 p-3 rounded-xl border border-teal-200 flex items-start gap-2">
                <CheckCircle2 className="w-4 h-4 text-teal-700 flex-shrink-0 mt-0.5" />
                <span>
                  <strong>Operational Synergy:</strong> Bridges the gap between doctor prescription and test fulfillment. Reports are digitally synced back to the clinic dashboard for follow-up review.
                </span>
              </div>
            </div>
          )}

          {/* Tab 3: Territory Telemetry */}
          {activeTab === "telemetry" && (
            <div className="p-6 rounded-2xl bg-indigo-50/50 border border-indigo-200/80 space-y-4">
              <div className="flex items-center justify-between">
                <div className="flex items-center gap-2">
                  <BarChart3 className="w-5 h-5 text-indigo-700" />
                  <h4 className="font-bold text-slate-900">Anonymized Regional Health Trends &amp; Prescription Velocity</h4>
                </div>
                <span className="text-xs font-bold px-2 py-0.5 rounded-full bg-indigo-100 text-indigo-800 border border-indigo-300">
                  Territory Intelligence
                </span>
              </div>
              <p className="text-xs sm:text-sm text-slate-600 leading-relaxed">
                Monitor macro-level epidemiological trends across Indore, Dewas, Ujjain, and Pithampur to optimize factory batch planning and distributor inventory replenishment:
              </p>

              <div className="grid grid-cols-1 sm:grid-cols-3 gap-3">
                <div className="p-4 rounded-xl bg-white border border-indigo-200 shadow-xs">
                  <div className="text-xs text-slate-500 font-medium">Acute Respiratory Trend</div>
                  <div className="text-2xl font-black text-indigo-900 mt-1">+24%</div>
                  <div className="text-[11px] text-emerald-600 font-semibold mt-0.5">Seasonal allergy &amp; infection surge</div>
                </div>
                <div className="p-4 rounded-xl bg-white border border-indigo-200 shadow-xs">
                  <div className="text-xs text-slate-500 font-medium">Gastro Product Velocity</div>
                  <div className="text-2xl font-black text-indigo-900 mt-1">High</div>
                  <div className="text-[11px] text-emerald-600 font-semibold mt-0.5">Steady clinic demand across Vijay Nagar &amp; Palasia</div>
                </div>
                <div className="p-4 rounded-xl bg-white border border-indigo-200 shadow-xs">
                  <div className="text-xs text-slate-500 font-medium">Diagnostic Fulfilment Index</div>
                  <div className="text-2xl font-black text-indigo-900 mt-1">78%</div>
                  <div className="text-[11px] text-emerald-600 font-semibold mt-0.5">High patient completion for routine panels</div>
                </div>
              </div>

              <div className="text-xs text-indigo-900 bg-white/90 p-3 rounded-xl border border-indigo-200">
                🔒 <strong>Privacy Assurance (DPDP Act 2023):</strong> Telemetry reflects purely anonymized, aggregate volume statistics. Zero individual patient identifiable information (PII) is shared or exposed.
              </div>
            </div>
          )}
        </div>

        {/* ── THE AUDITABLE FINANCIAL MODEL ── */}
        <div id="roi-simulator" className="bg-white rounded-3xl p-6 sm:p-10 border border-slate-200 shadow-sm space-y-8">
          <div className="space-y-2">
            <span className="text-xs font-mono font-bold text-emerald-700 uppercase tracking-wider">Transparent Unit Economics</span>
            <h2 className="text-2xl sm:text-3xl font-black text-slate-900">
              Interactive Value Simulator: Staged Clinic Deployment
            </h2>
            <p className="text-xs sm:text-sm text-slate-600 max-w-2xl leading-relaxed">
              Explore the projected ecosystem economics as Doctor Diary is rolled out across private clinics in your territory. Adjust the slider to model pilot vs. full regional expansion:
            </p>
          </div>

          {/* Interactive Clinic Slider */}
          <div className="p-6 rounded-2xl bg-slate-50 border border-slate-200 space-y-4">
            <div className="flex items-center justify-between">
              <label htmlFor="clinic-slider" className="text-sm font-bold text-slate-900">
                Partner Clinics Deployed in Malwa Territory:
              </label>
              <span className="text-2xl font-black text-emerald-700 bg-white px-4 py-1 rounded-xl border border-slate-200 shadow-xs">
                {clinicCount} Clinics
              </span>
            </div>
            <input
              id="clinic-slider"
              type="range"
              min="25"
              max="150"
              step="25"
              value={clinicCount}
              onChange={(e) => setClinicCount(Number(e.target.value))}
              className="w-full h-3 bg-slate-200 rounded-lg appearance-none cursor-pointer accent-emerald-700"
            />
            <div className="flex justify-between text-[11px] text-slate-400 font-mono">
              <span className="font-bold text-emerald-700">25 Clinics (Phase 1 Pilot)</span>
              <span>75 Clinics (Indore Metro Coverage)</span>
              <span>150 Clinics (Malwa Regional Hub)</span>
            </div>
          </div>

          {/* Line-by-Line Breakdown Table */}
          <div className="overflow-x-auto">
            <table className="w-full text-left text-xs sm:text-sm">
              <thead>
                <tr className="border-b border-slate-200 text-slate-500 font-mono">
                  <th className="py-3 px-3">Ecosystem Value Component</th>
                  <th className="py-3 px-3">Auditable Operational Formula</th>
                  <th className="py-3 px-3 text-right">Estimated Monthly Impact</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-100 text-slate-700">
                <tr>
                  <td className="py-3.5 px-3">
                    <strong className="text-slate-900 block font-semibold">1. Notion Pharma OPD Brand Adherence</strong>
                    <span className="text-[11px] text-slate-500">Preventing counter substitution &amp; improving prescription recall</span>
                  </td>
                  <td className="py-3.5 px-3 font-mono text-xs text-slate-600">
                    {targetedMonthlyConsultations.toLocaleString()} targeted consults × 28% brand adoption × ₹{avgRxValue} basket × 22% net margin
                  </td>
                  <td className="py-3.5 px-3 text-right font-bold text-slate-900 font-mono">
                    ₹{(monthlyPharmaValue / 100000).toFixed(2)} Lakhs
                  </td>
                </tr>
                <tr>
                  <td className="py-3.5 px-3">
                    <strong className="text-slate-900 block font-semibold">2. Nandini Labs Diagnostic Requisitions</strong>
                    <span className="text-[11px] text-slate-500">Digital patient referrals with home collection options</span>
                  </td>
                  <td className="py-3.5 px-3 font-mono text-xs text-slate-600">
                    {totalLabRequests.toLocaleString()} investigations × 25% patient capture × ₹{avgTestBasket} basket × 55% operating margin
                  </td>
                  <td className="py-3.5 px-3 text-right font-bold text-slate-900 font-mono">
                    ₹{(monthlyLabProfit / 100000).toFixed(2)} Lakhs
                  </td>
                </tr>
                <tr>
                  <td className="py-3.5 px-3">
                    <strong className="text-slate-900 block font-semibold">3. Field Force Productivity Multiplier</strong>
                    <span className="text-[11px] text-slate-500">Value of software-enabled clinic relationships &amp; reduced waiting time</span>
                  </td>
                  <td className="py-3.5 px-3 font-mono text-xs text-slate-600">
                    {clinicCount} clinics × ₹1,200 estimated monthly clinic engagement &amp; detailing efficiency gain
                  </td>
                  <td className="py-3.5 px-3 text-right font-bold text-emerald-700 font-mono">
                    ₹{(estimatedFieldMultiplierValue / 100000).toFixed(2)} Lakhs
                  </td>
                </tr>
                <tr className="bg-emerald-50/70 font-bold">
                  <td className="py-3.5 px-3 text-emerald-950 font-black">Total Net Monthly Ecosystem Value</td>
                  <td className="py-3.5 px-3 text-emerald-800 text-xs font-mono">Sum of streams 1 + 2 + 3</td>
                  <td className="py-3.5 px-3 text-right text-emerald-800 font-black font-mono text-base">
                    ₹{(totalMonthlyBenefit / 100000).toFixed(2)} Lakhs / mo
                  </td>
                </tr>
              </tbody>
            </table>
          </div>

          {/* Consolidated ROI Banner */}
          <div className="p-6 sm:p-8 rounded-2xl bg-gradient-to-r from-emerald-800 to-teal-900 text-white flex flex-col md:flex-row items-center justify-between gap-6 shadow-md">
            <div>
              <div className="text-xs font-mono font-bold text-emerald-300 uppercase tracking-wider">Projected Annual Ecosystem Run-Rate</div>
              <div className="text-3xl sm:text-5xl font-black mt-1">₹{totalAnnualBenefitCr} Crore / Year</div>
              <div className="text-xs text-emerald-100 mt-1">
                Total annual pharmaceuticals &amp; diagnostics volume addressed: ₹{totalAnnualGrossVolumeCr} Crore
              </div>
            </div>
            <div className="text-right bg-white/10 backdrop-blur-md p-4 rounded-xl border border-white/20 flex-shrink-0">
              <div className="text-xs text-emerald-200">Recommended Pilot Entry:</div>
              <div className="text-2xl font-black text-white">90-Day Pilot</div>
              <div className="text-[10px] text-emerald-300 mt-0.5">25 clinics • Minimal operational risk</div>
            </div>
          </div>
        </div>

        {/* ── ETHICAL & REGULATORY COMPLIANCE GUARDRAILS ── */}
        <div className="bg-white rounded-3xl p-6 sm:p-10 border border-slate-200 shadow-sm space-y-6">
          <div className="flex items-center gap-3">
            <div className="w-10 h-10 rounded-xl bg-emerald-50 border border-emerald-200 flex items-center justify-center text-emerald-700">
              <ShieldCheck className="w-5 h-5" />
            </div>
            <div>
              <h3 className="text-xl font-bold text-slate-900">Built Under Strict Regulatory &amp; Ethical Guardrails</h3>
              <p className="text-xs sm:text-sm text-slate-500">Full legal compliance protecting Notion Pharma&apos;s institutional standing:</p>
            </div>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-3 gap-5 text-xs text-slate-600">
            <div className="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
              <div className="font-bold text-slate-900 text-sm flex items-center gap-1.5">
                <CheckCircle2 className="w-4 h-4 text-emerald-600" />
                UCPMP 2024 Compliant
              </div>
              <p className="leading-relaxed">
                Adheres to the Uniform Code for Pharmaceutical Marketing Practices. Prescriptions are created by independent registered medical practitioners without financial inducements or restrictive software locks.
              </p>
            </div>

            <div className="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
              <div className="font-bold text-slate-900 text-sm flex items-center gap-1.5">
                <CheckCircle2 className="w-4 h-4 text-emerald-600" />
                DPDP Act 2023 Architecture
              </div>
              <p className="leading-relaxed">
                Full compliance with India&apos;s Digital Personal Data Protection Act. Clinic databases maintain end-to-end encryption with patient consent controls. No patient personal data is ever commercialized.
              </p>
            </div>

            <div className="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
              <div className="font-bold text-slate-900 text-sm flex items-center gap-1.5">
                <CheckCircle2 className="w-4 h-4 text-emerald-600" />
                Physician Clinical Autonomy
              </div>
              <p className="leading-relaxed">
                The software acts as a frictionless documentation accelerator. Doctors retain complete freedom to edit, delete, or choose any generic molecule or competing brand at any time.
              </p>
            </div>
          </div>
        </div>

        {/* ── THREE CLEAR COMMERCIAL PARTNERSHIP MODELS ── */}
        <div className="bg-white rounded-3xl p-6 sm:p-10 border border-slate-200 shadow-sm space-y-8">
          <div className="space-y-2">
            <span className="text-xs font-mono font-bold text-emerald-700 uppercase tracking-wider">Commercial Alignment</span>
            <h2 className="text-2xl sm:text-3xl font-black text-slate-900">
              Three Transparent Partnership Options
            </h2>
            <p className="text-xs sm:text-sm text-slate-500 max-w-xl">
              Structured to de-risk your investment through a proven pilot before larger capital commitments:
            </p>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-3 gap-6">

            {/* Tier 1: Paid Pilot (Recommended) */}
            <div className="p-6 rounded-2xl border-2 border-emerald-600 bg-emerald-50/30 space-y-5 relative flex flex-col justify-between">
              <div className="absolute -top-3 left-6 px-3 py-0.5 rounded-full bg-emerald-700 text-white text-[10px] font-black uppercase tracking-wider">
                Recommended First Step
              </div>

              <div className="space-y-3 pt-1">
                <div>
                  <span className="text-xs font-mono font-bold text-emerald-700 uppercase">Phase 1</span>
                  <h3 className="text-xl font-black text-slate-900 mt-0.5">90-Day Paid Pilot</h3>
                  <p className="text-xs text-slate-500 mt-1">25 high-prescribing private clinics in Indore.</p>
                </div>

                <div className="py-2 border-y border-slate-200">
                  <div className="text-3xl font-black text-slate-900">₹2,50,000</div>
                  <div className="text-[11px] text-slate-500 mt-0.5">All-inclusive 90-day engagement</div>
                </div>

                <ul className="space-y-2 text-xs text-slate-700">
                  <li className="flex items-start gap-2">
                    <CheckCircle2 className="w-3.5 h-3.5 text-emerald-700 mt-0.5 flex-shrink-0" />
                    <span>25 clinics onboarded with hands-on staff training</span>
                  </li>
                  <li className="flex items-start gap-2">
                    <CheckCircle2 className="w-3.5 h-3.5 text-emerald-700 mt-0.5 flex-shrink-0" />
                    <span>Notion OPD formulary &amp; Nandini diagnostics seeded</span>
                  </li>
                  <li className="flex items-start gap-2">
                    <CheckCircle2 className="w-3.5 h-3.5 text-emerald-700 mt-0.5 flex-shrink-0" />
                    <span>Bi-weekly prescription velocity &amp; adoption audits</span>
                  </li>
                  <li className="flex items-start gap-2">
                    <CheckCircle2 className="w-3.5 h-3.5 text-emerald-700 mt-0.5 flex-shrink-0" />
                    <span><strong>100% credited</strong> toward subsequent licensing or buyout</span>
                  </li>
                </ul>
              </div>

              <a
                href={whatsappPitchUrl}
                target="_blank"
                rel="noopener noreferrer"
                className="w-full py-3 rounded-xl bg-emerald-700 hover:bg-emerald-800 text-white font-bold text-xs text-center block transition-all shadow-sm"
              >
                Discuss Phase 1 Pilot
              </a>
            </div>

            {/* Tier 2: Territory License */}
            <div className="p-6 rounded-2xl border border-slate-200 bg-white space-y-5 flex flex-col justify-between">
              <div className="space-y-3">
                <div>
                  <span className="text-xs font-mono font-bold text-slate-500 uppercase">Phase 2</span>
                  <h3 className="text-xl font-black text-slate-900 mt-0.5">Exclusive Territory License</h3>
                  <p className="text-xs text-slate-500 mt-1">Monopoly coverage across Indore, Dewas &amp; Ujjain.</p>
                </div>

                <div className="py-2 border-y border-slate-200">
                  <div className="text-3xl font-black text-slate-900">₹8,50,000</div>
                  <div className="text-[11px] text-slate-500 mt-0.5">+ ₹28,000 / month managed cloud ops</div>
                </div>

                <ul className="space-y-2 text-xs text-slate-700">
                  <li className="flex items-start gap-2">
                    <CheckCircle2 className="w-3.5 h-3.5 text-slate-600 mt-0.5 flex-shrink-0" />
                    <span>Contractual exclusivity for Malwa territory</span>
                  </li>
                  <li className="flex items-start gap-2">
                    <CheckCircle2 className="w-3.5 h-3.5 text-slate-600 mt-0.5 flex-shrink-0" />
                    <span>Full cloud SLA (99.9% uptime, WhatsApp gateways)</span>
                  </li>
                  <li className="flex items-start gap-2">
                    <CheckCircle2 className="w-3.5 h-3.5 text-slate-600 mt-0.5 flex-shrink-0" />
                    <span>Ongoing SKU updates as Notion launches new products</span>
                  </li>
                  <li className="flex items-start gap-2">
                    <CheckCircle2 className="w-3.5 h-3.5 text-slate-600 mt-0.5 flex-shrink-0" />
                    <span>Continuous technical support &amp; bug fixes</span>
                  </li>
                </ul>
              </div>

              <a
                href={whatsappPitchUrl}
                target="_blank"
                rel="noopener noreferrer"
                className="w-full py-3 rounded-xl bg-slate-100 hover:bg-slate-200 text-slate-800 font-bold text-xs text-center block border border-slate-300 transition-all"
              >
                Discuss Territory License
              </a>
            </div>

            {/* Tier 3: Strategic Acquisition */}
            <div className="p-6 rounded-2xl border border-slate-200 bg-white space-y-5 flex flex-col justify-between">
              <div className="space-y-3">
                <div>
                  <span className="text-xs font-mono font-bold text-slate-500 uppercase">Phase 3</span>
                  <h3 className="text-xl font-black text-slate-900 mt-0.5">Technology Buyout</h3>
                  <p className="text-xs text-slate-500 mt-1">Perpetual intellectual property acquisition.</p>
                </div>

                <div className="py-2 border-y border-slate-200">
                  <div className="text-3xl font-black text-slate-900">₹28,50,000</div>
                  <div className="text-[11px] text-slate-500 mt-0.5">One-time capital event • 0% royalty</div>
                </div>

                <ul className="space-y-2 text-xs text-slate-700">
                  <li className="flex items-start gap-2">
                    <CheckCircle2 className="w-3.5 h-3.5 text-slate-600 mt-0.5 flex-shrink-0" />
                    <span>100% Git repository &amp; source code transfer</span>
                  </li>
                  <li className="flex items-start gap-2">
                    <CheckCircle2 className="w-3.5 h-3.5 text-slate-600 mt-0.5 flex-shrink-0" />
                    <span>Private cloud instance spun up on your AWS account</span>
                  </li>
                  <li className="flex items-start gap-2">
                    <CheckCircle2 className="w-3.5 h-3.5 text-slate-600 mt-0.5 flex-shrink-0" />
                    <span>60 days comprehensive technical handover &amp; onboarding</span>
                  </li>
                  <li className="flex items-start gap-2">
                    <CheckCircle2 className="w-3.5 h-3.5 text-slate-600 mt-0.5 flex-shrink-0" />
                    <span>Complete freedom to modify or white-label</span>
                  </li>
                </ul>
              </div>

              <a
                href={whatsappPitchUrl}
                target="_blank"
                rel="noopener noreferrer"
                className="w-full py-3 rounded-xl bg-slate-100 hover:bg-slate-200 text-slate-800 font-bold text-xs text-center block border border-slate-300 transition-all"
              >
                Discuss Full Buyout
              </a>
            </div>

          </div>
        </div>

        {/* ── THE 4-STAGE COLLABORATION ROADMAP ── */}
        <div className="bg-white rounded-3xl p-6 sm:p-10 border border-slate-200 shadow-sm space-y-8">
          <div className="space-y-2">
            <span className="text-xs font-mono font-bold text-emerald-700 uppercase tracking-wider">Implementation Plan</span>
            <h2 className="text-2xl sm:text-3xl font-black text-slate-900">
              Clear 4-Stage Deployment Roadmap
            </h2>
            <p className="text-xs sm:text-sm text-slate-600 max-w-2xl leading-relaxed">
              Designed for smooth execution without disrupting your ongoing manufacturing or sales operations:
            </p>
          </div>

          <div className="relative border-l-2 border-emerald-600 ml-4 sm:ml-6 pl-6 sm:pl-8 space-y-8">
            <div className="relative group">
              <span className="absolute -left-[35px] sm:-left-[43px] top-0.5 w-7 h-7 rounded-full bg-emerald-700 text-white font-bold text-xs flex items-center justify-center ring-4 ring-white shadow-xs">
                1
              </span>
              <div className="space-y-1.5">
                <div className="flex items-center gap-2">
                  <h4 className="text-base sm:text-lg font-bold text-slate-900">Week 1: Strategic Discovery &amp; Formulary Configuration</h4>
                  <span className="text-[10px] font-bold px-2 py-0.5 rounded-md bg-emerald-50 text-emerald-800 border border-emerald-200">Alignment</span>
                </div>
                <p className="text-xs sm:text-sm text-slate-600 leading-relaxed">
                  We review Notion Pharma&apos;s priority OPD product list and Nandini Labs test catalogue. We configure the custom presets and execute a mutual 90-day pilot agreement.
                </p>
              </div>
            </div>

            <div className="relative group">
              <span className="absolute -left-[35px] sm:-left-[43px] top-0.5 w-7 h-7 rounded-full bg-emerald-700 text-white font-bold text-xs flex items-center justify-center ring-4 ring-white shadow-xs">
                2
              </span>
              <div className="space-y-1.5">
                <div className="flex items-center gap-2">
                  <h4 className="text-base sm:text-lg font-bold text-slate-900">Weeks 2–4: 25-Clinic Pilot Rollout</h4>
                  <span className="text-[10px] font-bold px-2 py-0.5 rounded-md bg-blue-50 text-blue-800 border border-blue-200">Deployment</span>
                </div>
                <p className="text-xs sm:text-sm text-slate-600 leading-relaxed">
                  Our deployment team onboards the initial cohort of 25 active private clinics across Indore. We train doctors and assistants, establishing fast 30-second digital consultation habits.
                </p>
              </div>
            </div>

            <div className="relative group">
              <span className="absolute -left-[35px] sm:-left-[43px] top-0.5 w-7 h-7 rounded-full bg-emerald-700 text-white font-bold text-xs flex items-center justify-center ring-4 ring-white shadow-xs">
                3
              </span>
              <div className="space-y-1.5">
                <div className="flex items-center gap-2">
                  <h4 className="text-base sm:text-lg font-bold text-slate-900">Day 60: Interim Performance &amp; Adoption Audit</h4>
                  <span className="text-[10px] font-bold px-2 py-0.5 rounded-md bg-teal-50 text-teal-800 border border-teal-200">Audit</span>
                </div>
                <p className="text-xs sm:text-sm text-slate-600 leading-relaxed">
                  Joint review of clinic retention rates, prescription velocity, and Nandini pathology orders generated. Field MR feedback collected to refine detailing synergy.
                </p>
              </div>
            </div>

            <div className="relative group">
              <span className="absolute -left-[35px] sm:-left-[43px] top-0.5 w-7 h-7 rounded-full bg-emerald-700 text-white font-bold text-xs flex items-center justify-center ring-4 ring-white shadow-xs">
                4
              </span>
              <div className="space-y-1.5">
                <div className="flex items-center gap-2">
                  <h4 className="text-base sm:text-lg font-bold text-slate-900">Day 90: Regional Scale-Up or Acquisition Decision</h4>
                  <span className="text-[10px] font-bold px-2 py-0.5 rounded-md bg-purple-50 text-purple-800 border border-purple-200">Scale</span>
                </div>
                <p className="text-xs sm:text-sm text-slate-600 leading-relaxed">
                  With verified real-world metrics, evaluate whether to expand the exclusive territory license to 150+ clinics across Malwa or transition the asset via perpetual acquisition.
                </p>
              </div>
            </div>
          </div>
        </div>

        {/* ── CLOSING CALL TO ACTION ── */}
        <div className="bg-gradient-to-br from-emerald-800 via-teal-900 to-slate-900 rounded-3xl p-8 sm:p-12 text-center text-white space-y-6 shadow-lg">
          <h2 className="text-2xl sm:text-4xl font-black">
            Let&apos;s Meet This Week in Indore
          </h2>
          <p className="text-emerald-100 text-sm sm:text-base max-w-xl mx-auto leading-relaxed">
            I am available in Indore with a live working demo ready for a 20-minute executive walkthrough at your Sanwer Road facility or Vijay Nagar office.
          </p>

          <div className="flex flex-col sm:flex-row items-center justify-center gap-4 pt-2">
            <a
              href={whatsappPitchUrl}
              target="_blank"
              rel="noopener noreferrer"
              className="w-full sm:w-auto px-8 py-4 rounded-2xl bg-white text-emerald-900 hover:bg-emerald-50 font-black text-base shadow-lg flex items-center justify-center gap-2.5 transition-all transform hover:scale-105"
            >
              <MessageSquare className="w-5 h-5 text-emerald-700" />
              WhatsApp Chetan (+91 80771 70715)
            </a>
            <a
              href={phoneCallUrl}
              className="w-full sm:w-auto px-7 py-4 rounded-2xl bg-white/10 hover:bg-white/20 text-white font-bold text-base border border-white/20 flex items-center justify-center gap-2 transition-all"
            >
              <Phone className="w-4 h-4 text-emerald-300" />
              Call Directly: +91 80771 70715
            </a>
            <a
              href={emailUrl}
              className="w-full sm:w-auto px-7 py-4 rounded-2xl bg-white/10 hover:bg-white/20 text-white font-bold text-base border border-white/20 flex items-center justify-center gap-2 transition-all"
            >
              <Mail className="w-4 h-4 text-emerald-300" />
              chetan.pratap@naturexpress.in
            </a>
          </div>

          <div className="pt-4 flex items-center justify-center gap-4 text-xs text-emerald-200">
            <button
              onClick={copyProposalSummary}
              className="hover:underline flex items-center gap-1 cursor-pointer"
            >
              {copied ? <Check className="w-3.5 h-3.5 text-emerald-300" /> : <Copy className="w-3.5 h-3.5" />}
              {copied ? "Proposal summary copied!" : "Copy executive summary"}
            </button>
          </div>
        </div>

      </div>
    </div>
  );
}
