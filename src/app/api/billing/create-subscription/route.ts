import { NextRequest, NextResponse } from "next/server";
import { getAuthUser } from "@/lib/auth";
import Razorpay from "razorpay";
import { CHECKOUT_PLANS, type CheckoutPlanId } from "@/lib/config/pricing";

const razorpay = new Razorpay({
  key_id: process.env.RAZORPAY_KEY_ID || "mock_key_id",
  key_secret: process.env.RAZORPAY_KEY_SECRET || "mock_key_secret",
});

export async function POST(req: NextRequest) {
  try {
    const authUser = await getAuthUser();
    if (!authUser || !authUser.clinicId) {
      return NextResponse.json({ error: "Unauthorized" }, { status: 401 });
    }

    const { planId } = await req.json();

    if (!planId || !(planId in CHECKOUT_PLANS)) {
      return NextResponse.json({ error: "Invalid plan" }, { status: 400 });
    }

    const plan = CHECKOUT_PLANS[planId as CheckoutPlanId];

    if (plan.amountPaise < 100) {
      return NextResponse.json({ error: "Amount must be at least 100 paise" }, { status: 400 });
    }

    const orderOptions = {
      amount: plan.amountPaise,
      currency: "INR",
      receipt: `rcpt_${authUser.clinicId.slice(0, 8)}_${Date.now()}`,
    };

    if (!process.env.RAZORPAY_KEY_ID) {
      return NextResponse.json({ error: "Server misconfiguration: missing Razorpay key ID" }, { status: 500 });
    }

    const order = await razorpay.orders.create(orderOptions);

    return NextResponse.json({
      orderId: order.id,
      amount: order.amount,
      currency: order.currency,
      keyId: process.env.RAZORPAY_KEY_ID,
    });
  } catch (err) {
    console.error("[Create Subscription Error]:", err);
    return NextResponse.json({ error: "Server error" }, { status: 500 });
  }
}
