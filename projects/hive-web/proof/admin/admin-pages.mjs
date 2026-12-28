import { shootPages } from "../lib/pages.js";

export const target = { node: "frontend-apps-admin", level: "page" };

const ADMIN_URL = "http://localhost:1439";

const PAGES = [
  { route: "/finances/banking", caption: "Banking" },
  { route: "/finances/ledger", caption: "Ledger" },
  { route: "/finances/advertiser-audit", caption: "Advertiser Audit", detail: "/finances/advertiser-audit/" },
  { route: "/finances/payment-characters", caption: "Payment Characters" },
  { route: "/boosts/mythic-plus", caption: "Mythic+ Boosts", detail: "/boosts/mythic-plus/" },
  { route: "/boosts/mythic-plus/update", caption: "Update Boost" },
  { route: "/boosts/solo", caption: "Solo Boosts", detail: "/boosts/single/" },
  { route: "/support/tickets", caption: "Support Tickets", detail: "/support/tickets/" },
  { route: "/support/client-tickets", caption: "Client Tickets", detail: "/support/client-tickets/" },
  { route: "/support/inhouse-tickets", caption: "Inhouse Tickets", detail: "/support/inhouse-tickets/" },
  { route: "/shop-chats/list", caption: "Shop Chats", detail: "/shop-chats/list/" },
  { route: "/users/user-lookup", caption: "User Lookup" },
  { route: "/users/strikes-and-notes", caption: "Strikes & Notes" },
  { route: "/users/strike-reasons", caption: "Strike Reasons" },
  { route: "/users/referrals", caption: "Referrals" },
  { route: "/users/boost-pings", caption: "Boost Pings" },
  { route: "/users/roles", caption: "Role Management" },
  { route: "/customers/list", caption: "Customers", detail: "/customers/list/" },
  { route: "/pricing/mythic-plus", caption: "Pricing, Mythic+" },
  { route: "/pricing/bundles", caption: "Pricing, M+ Bundles" },
  { route: "/pricing/raids", caption: "Pricing, Raids" },
  { route: "/pricing/leveling", caption: "Pricing, Leveling" },
  { route: "/pricing/mounts", caption: "Pricing, Mounts" },
  { route: "/pricing/modifiers", caption: "Pricing, Modifiers" },
  { route: "/recruitment/stats", caption: "Recruitment" },
  { route: "/recruitment/import", caption: "Import Candidates" },
  { route: "/recruitment/export", caption: "Export Candidates" },
  { route: "/info/pages", caption: "Info Pages" },
  { route: "/info/tags", caption: "Info Tags" },
];

export default async function run(qa) {
  await shootPages(qa, ADMIN_URL, PAGES);
}
