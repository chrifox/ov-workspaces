export const target = { node: "node:frontend-web", level: "page" };

export default async (proof) => {
  await proof.goto("/p/demo/tickets");
  await proof.seen(proof.page.locator("main"));
  await proof.shot("Tickets page", proof.page.locator("main"));
};
