import express from "express";
import helmet from "helmet";
import authRoutes from "./routes/auth.js";
import watchlistRoutes from "./routes/watchlist.js";

const PORT = process.env.PORT ?? 3000;

if (!process.env.JWT_SECRET) {
  console.error("Falta la variable de entorno JWT_SECRET (defínela en .env).");
  process.exit(1);
}

const app = express();

app.use(helmet());
app.use(express.json());

app.get("/", (_req, res) => {
  res.send("Family Movie Watchlist API");
});

app.use("/api/auth", authRoutes);
app.use("/api/watchlist", watchlistRoutes);

// Manejo centralizado de errores (incluye cuerpos JSON malformados)
app.use((err, _req, res, _next) => {
  const status = err.status ?? 500;
  res
    .status(status)
    .json({ error: status === 500 ? "Internal server error" : err.message });
});

app.listen(PORT, () => {
  console.log(`Server running on port ${PORT}...`);
});
