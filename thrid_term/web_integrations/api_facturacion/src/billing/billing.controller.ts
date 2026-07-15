import { Request, Response, Router } from "express";
import { BillingProfileDto } from "./billing.dto";

/**
 * Perfil del consultor expuesto al sistema de facturacion del cliente.
 * Hardcodeado en esta version inicial — la siguiente iteracion lo
 * leera desde una base de datos (Mongo o Postgres).
 */
const profile: BillingProfileDto = {
  Nombre: "Christian Aranguiz",
  Documento: 18356104,
  Correo: "c.aranguizm@outlook.com",
  Telefono: 56987654321,
  Direccion: "Av. Apoquindo 4501, Las Condes, Santiago",
  Valor: 1250000,
  Concepto: "Servicios de consultoria en integraciones web — Abril 2026",
};

export const billingRouter = Router();

/**
 * @route GET /billing/profile
 * @desc  Devuelve los datos de facturacion del consultor.
 *        Endpoint consumido por el ERP del cliente para emitir el pago.
 * @access Public (en produccion ira detras de un API key del cliente)
 */
billingRouter.get(
  "/profile",
  (_req: Request, res: Response<BillingProfileDto>) => {
    res.status(200).json(profile);
  },
);
