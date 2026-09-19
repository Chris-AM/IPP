import jwt from "jsonwebtoken";

/**
 * Exige un token JWT válido en el encabezado Authorization (esquema Bearer).
 * Si es válido, deja el contenido decodificado en req.user y continúa.
 */
export function authenticate(req, res, next) {
  const header = req.headers?.authorization ?? "";
  const [scheme, token] = header.split(" ");

  if (scheme !== "Bearer" || !token) {
    return res.status(401).json({ error: "No token provided." });
  }

  try {
    req.user = jwt.verify(token, process.env.JWT_SECRET);
    return next();
  } catch {
    return res.status(401).json({ error: "Invalid or expired token." });
  }
}
