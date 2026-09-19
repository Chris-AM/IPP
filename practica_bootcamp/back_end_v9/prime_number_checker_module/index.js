/**
 * Verifica si un número es primo.
 * Un número primo es un entero mayor que 1 cuyos únicos divisores son 1 y él mismo.
 *
 * @param {number} n Número a evaluar.
 * @returns {boolean} true si n es primo; false en cualquier otro caso.
 */
function isPrime(n) {
  if (typeof n !== "number" || !Number.isInteger(n) || n < 2) {
    return false;
  }
  if (n < 4) {
    return true; // 2 y 3
  }
  if (n % 2 === 0 || n % 3 === 0) {
    return false;
  }
  // Todo primo mayor que 3 tiene la forma 6k ± 1; basta probar esos divisores
  // hasta la raíz cuadrada de n.
  for (let i = 5; i * i <= n; i += 6) {
    if (n % i === 0 || n % (i + 2) === 0) {
      return false;
    }
  }
  return true;
}

module.exports = { isPrime };
