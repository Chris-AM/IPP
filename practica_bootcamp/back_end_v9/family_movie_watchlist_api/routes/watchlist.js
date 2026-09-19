import { Router } from "express";
import { authenticate } from "../middleware/authenticate.js";
import { authorizeModification } from "../middleware/authorize.js";
import {
  getWatchlist,
  addMovie,
  updateMovie,
  deleteMovie,
} from "../utils/db.js";

const router = Router();

router.use(authenticate);

router.get("/:userId", (req, res) => {
  const userId = Number(req.params.userId);
  const watchlist = getWatchlist(userId);

  if (watchlist === null) {
    return res.status(404).json({ error: "User not found." });
  }

  res.json({ userId, watchlist });
});

router.post("/:userId/movies", authorizeModification, (req, res) => {
  const { title, genre } = req.body ?? {};

  if (typeof title !== "string" || !title.trim()) {
    return res.status(400).json({ error: "A movie title is required." });
  }

  const movie = addMovie(Number(req.params.userId), {
    title: title.trim(),
    genre: typeof genre === "string" && genre.trim() ? genre.trim() : "Unknown",
  });

  if (!movie) {
    return res.status(404).json({ error: "User not found." });
  }

  res.status(201).json(movie);
});

router.put("/:userId/movies/:movieId", authorizeModification, (req, res) => {
  const updates = pickUpdates(req.body);

  if (Object.keys(updates).length === 0) {
    return res.status(400).json({ error: "No valid fields to update." });
  }

  const movie = updateMovie(
    Number(req.params.userId),
    Number(req.params.movieId),
    updates,
  );

  if (!movie) {
    return res.status(404).json({ error: "Movie not found." });
  }

  res.json(movie);
});

router.delete(
  "/:userId/movies/:movieId",
  authorizeModification,
  (req, res) => {
    const removed = deleteMovie(
      Number(req.params.userId),
      Number(req.params.movieId),
    );

    if (!removed) {
      return res.status(404).json({ error: "Movie not found." });
    }

    res.json({ message: "Movie removed." });
  },
);

function pickUpdates(body = {}) {
  const updates = {};
  if (typeof body.title === "string" && body.title.trim()) {
    updates.title = body.title.trim();
  }
  if (typeof body.genre === "string" && body.genre.trim()) {
    updates.genre = body.genre.trim();
  }
  if (typeof body.watched === "boolean") {
    updates.watched = body.watched;
  }
  return updates;
}

export default router;
