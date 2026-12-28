const CLIENT = "Guest 1042";
const OPERATOR = "Hive Support";
const STATUS = { waiting: 0, active: 1, closed: 2 };
const SIGNALR_END = "\u001e";
const CHAT_KEY = "proof-chat";

// The guest chat is answered here so a proof run never opens a real chat for the operators.
export async function stubGuestChat(qa) {
  const { page } = qa;
  let chat;

  const say = (senderName, text, createdAt) => chat.messages.push({ id: String(chat.messages.length + 1), senderName, text, createdAt });

  const reply = (route, status, body) => {
    const headers = route.request().headers();
    return route.fulfill({
      status,
      headers: {
        "access-control-allow-origin": headers.origin ?? "*",
        "access-control-allow-credentials": "true",
        "access-control-allow-methods": "GET, POST, PUT, PATCH, DELETE",
        "access-control-allow-headers": headers["access-control-request-headers"] ?? "*",
      },
      contentType: "application/json",
      body: JSON.stringify(body),
    });
  };
  const succeed = (route, data) => reply(route, 200, { statusCode: 200, success: true, errors: null, data });

  await page.route(/\/api\/shop-chats\/guest/, (route) => {
    const request = route.request();
    if (request.method() === "OPTIONS") {
      return reply(route, 200, {});
    }
    const action = new URL(request.url()).pathname.split("/guest")[1];
    if (action === "/character") {
      chat.needsCharacter = false;
      chat.characterFaction = request.postDataJSON().characterFaction;
    } else if (action === "/messages") {
      say(CLIENT, request.postDataJSON().message, "2026-01-15T19:06:00");
    } else if (action === "/close") {
      Object.assign(chat, { status: STATUS.closed, closedByName: CLIENT, closedAt: "2026-01-15T19:10:00" });
    } else if (request.method() === "POST") {
      const { message, region } = request.postDataJSON();
      chat = { id: CHAT_KEY, region, clientName: CLIENT, needsCharacter: true, status: STATUS.waiting, createdAt: "2026-01-15T19:00:00", messages: [] };
      say(CLIENT, message, chat.createdAt);
      return succeed(route, { key: CHAT_KEY });
    } else if (!chat) {
      return reply(route, 404, { statusCode: 404, success: false, errors: ["Chat not found"] });
    }
    return succeed(route, chat);
  });

  await page.route(/\/api\/hubs\/shop-chat-guest\/negotiate/, (route) =>
    reply(route, 200, {
      negotiateVersion: 1,
      connectionId: CHAT_KEY,
      connectionToken: CHAT_KEY,
      availableTransports: [{ transport: "WebSockets", transferFormats: ["Text", "Binary"] }],
    }),
  );
  await page.routeWebSocket(/\/api\/hubs\/shop-chat-guest/, (socket) => {
    socket.onMessage((message) => {
      if (String(message).includes('"protocol"')) {
        socket.send(`{}${SIGNALR_END}`);
      }
    });
  });

  return {
    operatorJoins(text) {
      Object.assign(chat, { status: STATUS.active, operatorName: OPERATOR, claimedAt: "2026-01-15T19:04:00" });
      say(OPERATOR, text, "2026-01-15T19:05:00");
    },
  };
}
