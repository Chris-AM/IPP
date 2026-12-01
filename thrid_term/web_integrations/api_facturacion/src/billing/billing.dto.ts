/**
 * Datos del consultor que el sistema de facturacion del cliente
 * consume via integracion para emitir los pagos automaticamente.
 *
 * Los nombres de campo se mantienen en espanol porque asi los
 * consume el ERP del cliente (no podemos cambiar el contrato).
 */
export interface BillingProfileDto {
  Nombre: string;
  Documento: number;
  Correo: string;
  Telefono: number;
  Direccion: string;
  Valor: number;
  Concepto: string;
}
