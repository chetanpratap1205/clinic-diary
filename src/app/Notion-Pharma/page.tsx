import type { Metadata } from "next";
import { NotionPharmaPitchClient } from "./notion-pharma-pitch-client";

export const metadata: Metadata = {
  title: "Confidential Strategic Proposal | Notion Pharma & Nandini Labs",
  description: "Private executive strategic briefing and partnership proposal prepared for Shantanu Kharia.",
  robots: {
    index: false,
    follow: false,
  },
};

export default function NotionPharmaPitchPage() {
  return <NotionPharmaPitchClient />;
}
