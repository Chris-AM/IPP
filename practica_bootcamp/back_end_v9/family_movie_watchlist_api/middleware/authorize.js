/**
 * Autoriza modificaciones sobre una lista:
 * - un usuario con rol "parent" puede modificar cualquier lista;
 * - un usuario con rol "child" solo puede modificar la suya.
 * Requiere que authenticate se haya ejecutado antes (usa req.user).
 */
export function authorizeModification(req, res, next) {
  const { id, role } = req.user ?? {};
  const isParent = role === "parent";
  const isOwner = String(id) === String(req.params?.userId);

  if (isParent || isOwner) {
    return next();
  }

  return res.status(403).json({ error: "Access denied" });
}
