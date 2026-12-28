import { stubGuestChat } from "./lib/guestChat.js";
import { need, openHome, prepare, SHOP } from "./lib/shop.js";

export const target = { ...SHOP, level: "feature" };

export default async function run(qa) {
  const { page } = qa;
  await prepare(qa);
  const guestChat = await stubGuestChat(qa);
  await openHome(qa);
  const chat = page.getByRole("region", { name: "Chat" });

  await chat.getByRole("button", { name: "Not sure what to buy?" }).click();
  await chat.getByLabel("Your question").fill("Which key level should I buy to gear up a new character?");
  await qa.shot("Shop chat, ask a question");

  await chat.getByRole("button", { name: "Start chat" }).click();
  await need(qa, chat.getByText("Waiting for an operator"), "the waiting chat");
  await need(qa, chat.getByText("● Connected"), "the live connection");
  await qa.shot("Shop chat, waiting for an operator");

  await chat.getByLabel("Character name").fill("Honeybee");
  await chat.getByLabel("Character realm").fill("Aegwynn");
  await chat.getByRole("group", { name: "Character faction" }).getByText("Horde", { exact: true }).click();
  await qa.shot("Shop chat, choose a faction");
  await chat.getByRole("button", { name: "Save" }).click();
  await chat.getByLabel("Character name").waitFor({ state: "hidden" });

  guestChat.operatorJoins("Hi! A few +5 runs are a good start. Do you need a specific armor type?");
  await openHome(qa);
  await need(qa, chat.getByText("Chat with Hive Support"), "the operator's name");
  await chat.getByLabel("Write a message").fill("Plate, please.");
  await chat.getByRole("button", { name: "Send" }).click();
  await need(qa, chat.getByRole("log").getByText("Plate, please."), "the sent message");
  await need(qa, chat.getByText("● Connected"), "the live connection");
  await qa.shot("Shop chat with an operator");

  await chat.getByRole("button", { name: "End chat" }).click();
  await need(qa, chat.getByRole("button", { name: "Start a new chat" }), "the ended chat");
  await qa.shot("Shop chat, ended");
}
