import express from "express";
import cors from "cors";

const app = express();

app.use(cors({ optionsSuccessStatus: 200 }));

app.use(express.static("public"));

app.get("/", (_req, res) => {
  res.sendFile(import.meta.dirname + "/views/index.html");
});

// Do not change code above this line

/**
 * Convierte el parámetro recibido en un objeto Date.
 * - Sin parámetro: fecha y hora actuales.
 * - Solo dígitos: timestamp Unix en milisegundos.
 * - Cualquier otro texto: se delega a new Date(texto).
 */
function parseDate(value) {
  if (value === undefined || value === "") {
    return new Date();
  }
  if (/^-?\d+$/.test(value)) {
    return new Date(Number(value));
  }
  return new Date(value);
}

// /api con segmento :date opcional (sintaxis de Express 5 para segmentos opcionales)
app.get("/api{/:date}", (req, res) => {
  const date = parseDate(req.params.date);

  if (Number.isNaN(date.getTime())) {
    return res.json({ error: "Invalid Date" });
  }

  res.json({ unix: date.getTime(), utc: date.toUTCString() });
});

// Do not change code below this line

const PORT = 8000;
const listener = app.listen(PORT, function () {
  console.log("Your app is listening on port " + listener.address().port);
});
