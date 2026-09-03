-- Celestial Bodies Database (FreeCodeCamp - Relational Databases)
-- Se ejecuta con: psql -U freecodecamp -d universe -f build_universe.sql

CREATE TABLE galaxy (
  galaxy_id SERIAL PRIMARY KEY,
  name VARCHAR(60) NOT NULL UNIQUE,
  galaxy_type VARCHAR(30) NOT NULL,
  description TEXT,
  distance_ly NUMERIC(12,2),
  diameter_ly INT,
  has_black_hole BOOLEAN NOT NULL DEFAULT true
);

CREATE TABLE star (
  star_id SERIAL PRIMARY KEY,
  name VARCHAR(60) NOT NULL UNIQUE,
  galaxy_id INT NOT NULL REFERENCES galaxy(galaxy_id),
  spectral_type VARCHAR(10) NOT NULL,
  mass_solar NUMERIC(8,3),
  age_million_years INT,
  is_binary BOOLEAN NOT NULL DEFAULT false
);

CREATE TABLE planet (
  planet_id SERIAL PRIMARY KEY,
  name VARCHAR(60) NOT NULL UNIQUE,
  star_id INT NOT NULL REFERENCES star(star_id),
  planet_type VARCHAR(30) NOT NULL,
  radius_km INT,
  orbital_period_days NUMERIC(10,2),
  has_life BOOLEAN NOT NULL DEFAULT false,
  description TEXT
);

CREATE TABLE moon (
  moon_id SERIAL PRIMARY KEY,
  name VARCHAR(60) NOT NULL UNIQUE,
  planet_id INT NOT NULL REFERENCES planet(planet_id),
  radius_km INT,
  orbital_period_days NUMERIC(10,2),
  is_spherical BOOLEAN NOT NULL DEFAULT true
);

CREATE TABLE comet (
  comet_id SERIAL PRIMARY KEY,
  name VARCHAR(60) NOT NULL UNIQUE,
  orbital_period_years NUMERIC(8,2) NOT NULL,
  last_perihelion_year INT,
  is_periodic BOOLEAN NOT NULL DEFAULT true,
  notes TEXT
);

INSERT INTO galaxy (name, galaxy_type, description, distance_ly, diameter_ly, has_black_hole) VALUES
  ('Milky Way', 'barred spiral', 'Our home galaxy', 0, 105700, true),
  ('Andromeda', 'spiral', 'Nearest large galaxy, M31', 2537000, 220000, true),
  ('Triangulum', 'spiral', 'M33, third largest of the Local Group', 2730000, 60000, false),
  ('Large Magellanic Cloud', 'irregular', 'Satellite galaxy of the Milky Way', 163000, 14000, false),
  ('Sombrero', 'spiral', 'M104, bright nucleus and dust lane', 29350000, 49000, true),
  ('Whirlpool', 'spiral', 'M51, interacting with NGC 5195', 23000000, 76000, true);

INSERT INTO star (name, galaxy_id, spectral_type, mass_solar, age_million_years, is_binary) VALUES
  ('Sun', 1, 'G2V', 1.000, 4600, false),
  ('Proxima Centauri', 1, 'M5.5Ve', 0.122, 4850, true),
  ('Sirius', 1, 'A1V', 2.063, 242, true),
  ('Betelgeuse', 1, 'M1-2Ia', 16.500, 8, false),
  ('Alpheratz', 2, 'B8IVpMnHg', 3.800, 60, true),
  ('Vega', 1, 'A0Va', 2.135, 455, false);

INSERT INTO planet (name, star_id, planet_type, radius_km, orbital_period_days, has_life, description) VALUES
  ('Mercury', 1, 'terrestrial', 2440, 87.97, false, 'Closest planet to the Sun'),
  ('Venus', 1, 'terrestrial', 6052, 224.70, false, 'Dense CO2 atmosphere'),
  ('Earth', 1, 'terrestrial', 6371, 365.26, true, 'Only known planet with life'),
  ('Mars', 1, 'terrestrial', 3390, 686.98, false, 'The red planet'),
  ('Jupiter', 1, 'gas giant', 69911, 4332.59, false, 'Largest planet of the Solar System'),
  ('Saturn', 1, 'gas giant', 58232, 10759.22, false, 'Prominent ring system'),
  ('Uranus', 1, 'ice giant', 25362, 30688.50, false, 'Rotates on its side'),
  ('Neptune', 1, 'ice giant', 24622, 60182.00, false, 'Farthest known planet of the Solar System'),
  ('Proxima Centauri b', 2, 'terrestrial', 6900, 11.19, false, 'Exoplanet in the habitable zone'),
  ('Proxima Centauri d', 2, 'terrestrial', 5200, 5.12, false, 'Small exoplanet candidate'),
  ('Vega b', 6, 'hot super-Earth', 12000, 2.43, false, 'Candidate exoplanet around Vega'),
  ('Sirius c', 3, 'gas giant', 50000, 900.00, false, 'Hypothetical planet used as example');

INSERT INTO moon (name, planet_id, radius_km, orbital_period_days, is_spherical) VALUES
  ('Moon', 3, 1737, 27.32, true),
  ('Phobos', 4, 11, 0.32, false),
  ('Deimos', 4, 6, 1.26, false),
  ('Io', 5, 1822, 1.77, true),
  ('Europa', 5, 1561, 3.55, true),
  ('Ganymede', 5, 2634, 7.15, true),
  ('Callisto', 5, 2410, 16.69, true),
  ('Amalthea', 5, 84, 0.50, false),
  ('Himalia', 5, 70, 250.56, false),
  ('Mimas', 6, 198, 0.94, true),
  ('Enceladus', 6, 252, 1.37, true),
  ('Tethys', 6, 531, 1.89, true),
  ('Dione', 6, 561, 2.74, true),
  ('Rhea', 6, 764, 4.52, true),
  ('Titan', 6, 2575, 15.95, true),
  ('Iapetus', 6, 735, 79.32, true),
  ('Miranda', 7, 236, 1.41, true),
  ('Ariel', 7, 579, 2.52, true),
  ('Umbriel', 7, 585, 4.14, true),
  ('Titania', 7, 789, 8.71, true),
  ('Oberon', 7, 761, 13.46, true),
  ('Triton', 8, 1353, 5.88, true),
  ('Nereid', 8, 170, 360.13, false);

INSERT INTO comet (name, orbital_period_years, last_perihelion_year, is_periodic, notes) VALUES
  ('Halley', 75.32, 1986, true, 'Visible from Earth every 75-79 years'),
  ('Hale-Bopp', 2533.00, 1997, true, 'Great comet of 1997'),
  ('Encke', 3.30, 2023, true, 'Shortest orbital period of a known comet'),
  ('NEOWISE', 6800.00, 2020, true, 'Bright comet of July 2020');
