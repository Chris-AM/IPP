-- Periodic Table Database (FreeCodeCamp - Relational Databases)
-- Correcciones sobre la base inicial periodic_table (se ejecuta como freecodecamp)

-- 1-2. Renombrar columnas
ALTER TABLE properties RENAME COLUMN weight TO atomic_mass;
ALTER TABLE properties RENAME COLUMN melting_point TO melting_point_celsius;
ALTER TABLE properties RENAME COLUMN boiling_point TO boiling_point_celsius;

-- 3. NOT NULL en puntos de fusión y ebullición
ALTER TABLE properties ALTER COLUMN melting_point_celsius SET NOT NULL;
ALTER TABLE properties ALTER COLUMN boiling_point_celsius SET NOT NULL;

-- 4-5. UNIQUE y NOT NULL en symbol y name
ALTER TABLE elements ADD CONSTRAINT elements_symbol_key UNIQUE (symbol);
ALTER TABLE elements ADD CONSTRAINT elements_name_key UNIQUE (name);
ALTER TABLE elements ALTER COLUMN symbol SET NOT NULL;
ALTER TABLE elements ALTER COLUMN name SET NOT NULL;

-- 6. Clave foránea properties.atomic_number -> elements.atomic_number
ALTER TABLE properties ADD CONSTRAINT properties_atomic_number_fkey FOREIGN KEY (atomic_number) REFERENCES elements(atomic_number);

-- 7-10. Tabla types
CREATE TABLE types (
  type_id SERIAL PRIMARY KEY,
  type VARCHAR(30) NOT NULL
);
INSERT INTO types (type) SELECT DISTINCT type FROM properties ORDER BY type;

-- 11-12. Columna type_id en properties, poblada desde types
ALTER TABLE properties ADD COLUMN type_id INT REFERENCES types(type_id);
UPDATE properties SET type_id = (SELECT type_id FROM types WHERE types.type = properties.type);
ALTER TABLE properties ALTER COLUMN type_id SET NOT NULL;

-- 13. Primera letra del símbolo en mayúscula
UPDATE elements SET symbol = INITCAP(symbol);

-- 14. Quitar ceros finales de atomic_mass
ALTER TABLE properties ALTER COLUMN atomic_mass TYPE DECIMAL;
UPDATE properties SET atomic_mass = TRIM(TRAILING '0' FROM atomic_mass::TEXT)::DECIMAL;

-- 15-16. Flúor y Neón
INSERT INTO elements (atomic_number, symbol, name) VALUES (9, 'F', 'Fluorine'), (10, 'Ne', 'Neon');
INSERT INTO properties (atomic_number, type, atomic_mass, melting_point_celsius, boiling_point_celsius, type_id)
  VALUES (9, 'nonmetal', 18.998, -220, -188.1, (SELECT type_id FROM types WHERE type = 'nonmetal')),
         (10, 'nonmetal', 20.18, -248.6, -246.1, (SELECT type_id FROM types WHERE type = 'nonmetal'));

-- 28. Eliminar el elemento inexistente
DELETE FROM properties WHERE atomic_number = 1000;
DELETE FROM elements WHERE atomic_number = 1000;

-- 29. Quitar la columna type de properties
ALTER TABLE properties DROP COLUMN type;
