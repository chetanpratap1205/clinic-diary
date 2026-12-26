"use client";

import { useState } from "react";
import Link from "next/link";
import { Check, CheckCircle, Sparkles, Building2, ShieldCheck } from "lucide-react";
import { Button } from "@/components/ui/button";
import { EnterpriseContactModal } from "@/components/billing/EnterpriseContactModal";
import { PRICING_PLANS } from "@/lib/config/pricing";

export function HomePricingSection() {
  const [isEnterpriseModalOpen, setIsEnterpriseModalOpen] = useState(false);

  const solo = PRICING_PLANS.solo;
  const polyclinic = PRICING_PLANS.polyclinic;
  const enterprise = PRICING_PLANS.enterprise;

  return (
    <section
      id="pricing"
      className="py-12 sm:py-16 px-4 sm:px-6 bg-[#FAFBFC] relative border-t border-slate-200/80 overflow-hidden"
    >
      <EnterpriseContactModal
        isOpen={isEnterpriseModalOpen}
        onClose={() => setIsEnterpriseModalOpen(false)}
      />

      <div className="max-w-7xl mx-auto relative z-10">
        <div className="text-center mb-12 max-w-4xl mx-auto">
          <div className="inline-flex items-center gap-2 bg-emerald-50 border border-emerald-200 text-[#00B7A8] rounded-full px-5 py-2 text-xs sm:text-sm font-bold mb-6 shadow-sm">
            <Sparkles className="w-4 h-4 text-[#00B7A8]" />
            Dec 31 Founding Offer — ₹75,000–₹1,00,000 All-In Year 1 for Specialty Centers
          </div>

          <h2 className="text-2xl sm:text-4xl lg:text-5xl font-black text-[#0B132B] mb-4 tracking-tight leading-snug">
            Own Your Patient Brand.{" "}
            <span className="text-transparent bg-clip-text bg-gradient-to-r from-[#00B7A8] via-emerald-600 to-[#00897B]">
              Pay 0% Commission.
            </span>
          </h2>
          <p className="text-slate-600 text-base sm:text-xl leading-relaxed mb-6 font-medium">
            Transparent annual software &amp; setup pricing for independent specialty clinics — Dental, Eye, Skin/Hair, Ortho &amp; IVF. All prices exclude 18% GST.
          </p>

          <div className="max-w-lg mx-auto bg-[#F8FAFC] border border-emerald-100 p-3.5 rounded-2xl text-center shadow-sm">
            <p className="text-xs text-[#00B7A8] font-bold uppercase tracking-wider flex items-center justify-center gap-1.5">
              <ShieldCheck className="w-4 h-4" />
              No Aggregator Listings • Your Data, Your Clinic Brand • GST Invoice Provided
            </p>
          </div>
        </div>

        {/* 3-Tier High-Ticket Grid */}
        <div className="grid md:grid-cols-3 gap-8 max-w-6xl mx-auto items-stretch">
          {/* 1. Solo Clinic */}
          <div className="bg-white border border-slate-200 rounded-[32px] p-6 sm:p-8 hover:shadow-xl transition-all relative z-0 flex flex-col justify-between shadow-md">
            <div>
              <div className="mb-2">
                <span className="text-xs font-bold uppercase tracking-wider text-slate-500">
                  {solo.subtitle}
                </span>
                <h3 className="text-2xl font-bold text-[#0B132B] mt-1">{solo.name}</h3>
              </div>
              <p className="text-sm text-slate-500 mb-6 min-h-[44px] font-medium">
                {solo.description}
              </p>

              <div className="mb-2 flex items-baseline gap-2">
                <span className="text-4xl font-black text-[#0B132B]">{solo.price}</span>
                <span className="text-slate-500 text-sm font-semibold">{solo.shortDuration}</span>
              </div>
              <div className="mb-6 inline-block bg-slate-100 text-slate-700 text-xs font-semibold px-3.5 py-1.5 rounded-xl border border-slate-200">
                {solo.priceRange}
              </div>

              <ul className="space-y-3.5 mb-6">
                {solo.features.map((feat, i) => (
                  <li key={i} className="flex items-start gap-3 text-slate-700 text-sm font-medium">
                    <Check className="w-4 h-4 text-[#00B7A8] flex-shrink-0 mt-0.5" />
                    <span>{feat}</span>
                  </li>
                ))}
              </ul>
              <p className="text-[11px] text-slate-500 mb-6">{solo.note}</p>
            </div>

            <Link href="/signup" className="block w-full">
              <Button
                variant="outline"
                className="w-full rounded-2xl bg-slate-100 border-slate-200 text-[#0B132B] hover:bg-slate-200 h-14 text-base font-bold"
              >
                Book Live Demo
              </Button>
            </Link>
          </div>

          {/* 2. Branded Polyclinic / Specialty Center (Recommended) */}
          <div className="bg-white rounded-[32px] p-6 sm:p-8 border-2 border-[#00B7A8] shadow-[0_20px_50px_rgba(0,183,168,0.18)] relative z-10 transform md:-translate-y-2 flex flex-col justify-between">
            <div className="absolute top-0 right-6 -translate-y-1/2 bg-[#00B7A8] text-white text-[10px] font-black px-3.5 py-1 rounded-full uppercase tracking-widest shadow-md">
              Recommended
            </div>

            <div>
              <div className="mb-2">
                <span className="text-xs font-bold uppercase tracking-wider text-[#00B7A8]">
                  {polyclinic.subtitle}
                </span>
                <h3 className="text-3xl font-black text-[#0B132B] mt-1">{polyclinic.name}</h3>
              </div>
              <p className="text-sm text-slate-600 mb-6 min-h-[44px] font-medium">
                {polyclinic.description}
              </p>

              <div className="mb-2 flex items-baseline gap-2">
                <span className="text-4xl sm:text-5xl font-black text-[#0B132B] tracking-tight">
                  {polyclinic.price}
                </span>
                <span className="text-slate-500 text-xs font-semibold">
                  all-in Yr 1 + GST
                </span>
              </div>

              <div className="mb-6 bg-emerald-50 text-[#00796B] text-xs font-bold px-3.5 py-2.5 rounded-xl border border-emerald-200 leading-snug">
                {polyclinic.foundingOffer}
                <span className="block text-[11px] font-medium text-emerald-700 mt-0.5">
                  Std: {polyclinic.priceRange}
                </span>
              </div>

              <ul className="space-y-3.5 mb-6">
                {polyclinic.features.map((feat, i) => (
                  <li key={i} className="flex items-start gap-3 text-[#0B132B] text-sm font-semibold">
                    <CheckCircle className="w-4 h-4 text-[#00B7A8] flex-shrink-0 mt-0.5" />
                    <span>{feat}</span>
                  </li>
                ))}
              </ul>
            </div>

            <Button
              onClick={() => setIsEnterpriseModalOpen(true)}
              className="w-full rounded-2xl bg-[#00B7A8] hover:bg-[#00998c] text-white font-bold h-14 text-base shadow-[0_8px_25px_rgba(0,183,168,0.35)]"
            >
              Lock Founding Setup Slot
            </Button>
          </div>

          {/* 3. Healthcare Chain / White-Label Network */}
          <div className="bg-white border border-slate-200 rounded-[32px] p-6 sm:p-8 hover:shadow-xl transition-all relative z-0 flex flex-col justify-between shadow-md">
            <div>
              <div className="flex justify-between items-start mb-2">
                <span className="text-xs font-bold uppercase tracking-wider text-slate-500">
                  {enterprise.subtitle}
                </span>
                <Building2 className="w-5 h-5 text-slate-600" />
              </div>

              <h3 className="text-2xl font-bold text-[#0B132B]">{enterprise.name}</h3>
              <p className="text-sm text-slate-500 mb-6 min-h-[44px] font-medium">
                {enterprise.description}
              </p>

              <div className="mb-2 flex items-baseline gap-2">
                <span className="text-4xl font-black text-[#0B132B]">{enterprise.price}</span>
              </div>

              <div className="mb-6 inline-block bg-slate-100 text-slate-700 text-xs font-bold px-3.5 py-1.5 rounded-xl border border-slate-200">
                {enterprise.priceRange}
              </div>

              <ul className="space-y-3.5 mb-6">
                {enterprise.features.map((feat, i) => (
                  <li key={i} className="flex items-start gap-3 text-slate-700 text-sm font-medium">
                    <Check className="w-4 h-4 text-[#00B7A8] flex-shrink-0 mt-0.5" />
                    <span>{feat}</span>
                  </li>
                ))}
              </ul>
              <p className="text-[11px] text-slate-500 mb-6">{enterprise.note}</p>
            </div>

            <Button
              onClick={() => setIsEnterpriseModalOpen(true)}
              variant="outline"
              className="w-full rounded-2xl bg-slate-100 border-slate-200 text-[#0B132B] hover:bg-slate-200 h-14 text-base font-bold"
            >
              Request Custom Proposal
            </Button>
          </div>
        </div>

        {/* ROI Line Card */}
        <div className="mt-14 max-w-2xl mx-auto bg-slate-50 border border-slate-200 rounded-[2rem] p-6 sm:p-8 text-center shadow-sm">
          <p className="text-sm font-bold text-[#0B132B] mb-2 uppercase tracking-wider">
            The Economics of a Direct-Booking Specialty Clinic
          </p>
          <p className="text-slate-600 text-sm sm:text-base leading-relaxed font-medium">
            For a specialty center billing ₹1,500+ per consult or procedure:<br />
            Recovering just{" "}
            <strong className="text-slate-900 font-bold">4–5 missed follow-ups a month</strong>{" "}
            pays for your entire Year 1 setup — while keeping 100% of repeat patients on your own brand.
          </p>
        </div>
      </div>
    </section>
  );
}
