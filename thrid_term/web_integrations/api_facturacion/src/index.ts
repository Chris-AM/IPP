import express, { Application } from "express";
import swaggerUi from "swagger-ui-express";
import { billingRouter } from "./billing/billing.controller";
import swaggerDocument from "./swagger.json";

const PORT = Number(process.env.PORT) || 3000;

const app: Application = express();

app.use(express.json());

// Endpoints de negocio
app.use("/billing", billingRouter);

// Documentacion OpenAPI 3.0 (Swagger UI)
app.use("/api-docs", swaggerUi.serve, swaggerUi.setup(swaggerDocument));

app.listen(PORT, () => {
  console.log(`API de Facturacion escuchando en http://localhost:${PORT}`);
  console.log(`Documentacion Swagger en http://localhost:${PORT}/api-docs`);
});
