import { shootPages } from "../lib/pages.js";

export const target = { level: "page" };

const PAGES = [
  { route: "/profile", caption: "Profile" },
  { route: "/profile/balance", caption: "Balance" },
  { route: "/profile/gold-owed", caption: "Gold owed" },
  { route: "/profile/characters", caption: "Characters" },
  { route: "/profile/mythic-plus", caption: "Mythic+ boosts" },
  { route: "/profile/solo-boosts", caption: "Solo boosts" },
  { route: "/profile/referrals", caption: "Referrals" },
  { route: "/profile/boost-pings", caption: "Boost pings" },
  { route: "/profile/settings", caption: "Settings" },
  { route: "/create-boost", caption: "Create Boost" },
  { route: "/my-boosts", caption: "My Boosts", detail: "/my-boosts/" },
  { route: "/raid-bookings", caption: "Raid Bookings", detail: "/raid-booking/" },
  { route: "/guild", caption: "Guild Hub" },
  { route: "/info", caption: "Information", detail: "/info/" },
];

export default async function run(qa) {
  await shootPages(qa, new URL(qa.baseUrl).origin, PAGES);
}
