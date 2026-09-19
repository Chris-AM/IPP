import http from "http";
import fs from "fs";
import path from "path";
import { WebSocketServer, WebSocket } from "ws";

const PORT = 3001;
const PUBLIC_DIR = path.join(import.meta.dirname, "public");

const CONTENT_TYPES = {
  ".html": "text/html",
  ".js": "text/javascript",
  ".css": "text/css",
};

// Servidor HTTP: entrega la interfaz del chat desde ./public
const server = http.createServer((req, res) => {
  const { pathname } = new URL(req.url, `http://localhost:${PORT}`);
  const relativePath = pathname === "/" ? "index.html" : pathname.slice(1);
  const filePath = path.join(PUBLIC_DIR, relativePath);

  // Evita servir archivos fuera de la carpeta pública
  if (!filePath.startsWith(PUBLIC_DIR + path.sep)) {
    res.writeHead(403, { "Content-Type": "text/plain" });
    return res.end("Forbidden");
  }

  fs.readFile(filePath, (err, data) => {
    if (err) {
      res.writeHead(404, { "Content-Type": "text/plain" });
      return res.end("Not found");
    }
    const contentType =
      CONTENT_TYPES[path.extname(filePath)] ?? "application/octet-stream";
    res.writeHead(200, { "Content-Type": contentType });
    res.end(data);
  });
});

// Servidor WebSocket montado sobre el servidor HTTP
const wss = new WebSocketServer({ server });

// Envía el mismo mensaje a todos los clientes conectados
function broadcast(payload) {
  const message = JSON.stringify(payload);
  for (const client of wss.clients) {
    if (client.readyState === WebSocket.OPEN) {
      client.send(message);
    }
  }
}

wss.on("connection", (socket, req) => {
  const username =
    new URL(req.url, "http://localhost").searchParams.get("username") ??
    "Anonymous";

  broadcast({ type: "system", text: `${username} joined` });

  socket.on("message", (data) => {
    let parsed;
    try {
      parsed = JSON.parse(data.toString());
    } catch {
      return; // Se ignoran los mensajes que no son JSON válido
    }
    const { username: sender = username, text } = parsed;
    if (typeof text !== "string") {
      return;
    }
    broadcast({ type: "chat", username: sender, text });
  });

  socket.on("close", () => {
    broadcast({ type: "system", text: `${username} left` });
  });
});

server.listen(PORT, () => {
  console.log(`Chat server running at http://localhost:${PORT}`);
});
