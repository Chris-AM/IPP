--
-- PostgreSQL database dump
--

-- Dumped from database version 12.22 (Debian 12.22-1.pgdg120+1)
-- Dumped by pg_dump version 12.22 (Debian 12.22-1.pgdg120+1)

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

DROP DATABASE universe;
--
-- Name: universe; Type: DATABASE; Schema: -; Owner: freecodecamp
--

CREATE DATABASE universe WITH TEMPLATE = template0 ENCODING = 'UTF8' LC_COLLATE = 'en_US.utf8' LC_CTYPE = 'en_US.utf8';


ALTER DATABASE universe OWNER TO freecodecamp;

\connect universe

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- Name: comet; Type: TABLE; Schema: public; Owner: freecodecamp
--

CREATE TABLE public.comet (
    comet_id integer NOT NULL,
    name character varying(60) NOT NULL,
    orbital_period_years numeric(8,2) NOT NULL,
    last_perihelion_year integer,
    is_periodic boolean DEFAULT true NOT NULL,
    notes text
);


ALTER TABLE public.comet OWNER TO freecodecamp;

--
-- Name: comet_comet_id_seq; Type: SEQUENCE; Schema: public; Owner: freecodecamp
--

CREATE SEQUENCE public.comet_comet_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER TABLE public.comet_comet_id_seq OWNER TO freecodecamp;

--
-- Name: comet_comet_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: freecodecamp
--

ALTER SEQUENCE public.comet_comet_id_seq OWNED BY public.comet.comet_id;


--
-- Name: galaxy; Type: TABLE; Schema: public; Owner: freecodecamp
--

CREATE TABLE public.galaxy (
    galaxy_id integer NOT NULL,
    name character varying(60) NOT NULL,
    galaxy_type character varying(30) NOT NULL,
    description text,
    distance_ly numeric(12,2),
    diameter_ly integer,
    has_black_hole boolean DEFAULT true NOT NULL
);


ALTER TABLE public.galaxy OWNER TO freecodecamp;

--
-- Name: galaxy_galaxy_id_seq; Type: SEQUENCE; Schema: public; Owner: freecodecamp
--

CREATE SEQUENCE public.galaxy_galaxy_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER TABLE public.galaxy_galaxy_id_seq OWNER TO freecodecamp;

--
-- Name: galaxy_galaxy_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: freecodecamp
--

ALTER SEQUENCE public.galaxy_galaxy_id_seq OWNED BY public.galaxy.galaxy_id;


--
-- Name: moon; Type: TABLE; Schema: public; Owner: freecodecamp
--

CREATE TABLE public.moon (
    moon_id integer NOT NULL,
    name character varying(60) NOT NULL,
    planet_id integer NOT NULL,
    radius_km integer,
    orbital_period_days numeric(10,2),
    is_spherical boolean DEFAULT true NOT NULL
);


ALTER TABLE public.moon OWNER TO freecodecamp;

--
-- Name: moon_moon_id_seq; Type: SEQUENCE; Schema: public; Owner: freecodecamp
--

CREATE SEQUENCE public.moon_moon_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER TABLE public.moon_moon_id_seq OWNER TO freecodecamp;

--
-- Name: moon_moon_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: freecodecamp
--

ALTER SEQUENCE public.moon_moon_id_seq OWNED BY public.moon.moon_id;


--
-- Name: planet; Type: TABLE; Schema: public; Owner: freecodecamp
--

CREATE TABLE public.planet (
    planet_id integer NOT NULL,
    name character varying(60) NOT NULL,
    star_id integer NOT NULL,
    planet_type character varying(30) NOT NULL,
    radius_km integer,
    orbital_period_days numeric(10,2),
    has_life boolean DEFAULT false NOT NULL,
    description text
);


ALTER TABLE public.planet OWNER TO freecodecamp;

--
-- Name: planet_planet_id_seq; Type: SEQUENCE; Schema: public; Owner: freecodecamp
--

CREATE SEQUENCE public.planet_planet_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER TABLE public.planet_planet_id_seq OWNER TO freecodecamp;

--
-- Name: planet_planet_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: freecodecamp
--

ALTER SEQUENCE public.planet_planet_id_seq OWNED BY public.planet.planet_id;


--
-- Name: star; Type: TABLE; Schema: public; Owner: freecodecamp
--

CREATE TABLE public.star (
    star_id integer NOT NULL,
    name character varying(60) NOT NULL,
    galaxy_id integer NOT NULL,
    spectral_type character varying(10) NOT NULL,
    mass_solar numeric(8,3),
    age_million_years integer,
    is_binary boolean DEFAULT false NOT NULL
);


ALTER TABLE public.star OWNER TO freecodecamp;

--
-- Name: star_star_id_seq; Type: SEQUENCE; Schema: public; Owner: freecodecamp
--

CREATE SEQUENCE public.star_star_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER TABLE public.star_star_id_seq OWNER TO freecodecamp;

--
-- Name: star_star_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: freecodecamp
--

ALTER SEQUENCE public.star_star_id_seq OWNED BY public.star.star_id;


--
-- Name: comet comet_id; Type: DEFAULT; Schema: public; Owner: freecodecamp
--

ALTER TABLE ONLY public.comet ALTER COLUMN comet_id SET DEFAULT nextval('public.comet_comet_id_seq'::regclass);


--
-- Name: galaxy galaxy_id; Type: DEFAULT; Schema: public; Owner: freecodecamp
--

ALTER TABLE ONLY public.galaxy ALTER COLUMN galaxy_id SET DEFAULT nextval('public.galaxy_galaxy_id_seq'::regclass);


--
-- Name: moon moon_id; Type: DEFAULT; Schema: public; Owner: freecodecamp
--

ALTER TABLE ONLY public.moon ALTER COLUMN moon_id SET DEFAULT nextval('public.moon_moon_id_seq'::regclass);


--
-- Name: planet planet_id; Type: DEFAULT; Schema: public; Owner: freecodecamp
--

ALTER TABLE ONLY public.planet ALTER COLUMN planet_id SET DEFAULT nextval('public.planet_planet_id_seq'::regclass);


--
-- Name: star star_id; Type: DEFAULT; Schema: public; Owner: freecodecamp
--

ALTER TABLE ONLY public.star ALTER COLUMN star_id SET DEFAULT nextval('public.star_star_id_seq'::regclass);


--
-- Data for Name: comet; Type: TABLE DATA; Schema: public; Owner: freecodecamp
--

INSERT INTO public.comet VALUES (1, 'Halley', 75.32, 1986, true, 'Visible from Earth every 75-79 years');
INSERT INTO public.comet VALUES (2, 'Hale-Bopp', 2533.00, 1997, true, 'Great comet of 1997');
INSERT INTO public.comet VALUES (3, 'Encke', 3.30, 2023, true, 'Shortest orbital period of a known comet');
INSERT INTO public.comet VALUES (4, 'NEOWISE', 6800.00, 2020, true, 'Bright comet of July 2020');


--
-- Data for Name: galaxy; Type: TABLE DATA; Schema: public; Owner: freecodecamp
--

INSERT INTO public.galaxy VALUES (1, 'Milky Way', 'barred spiral', 'Our home galaxy', 0.00, 105700, true);
INSERT INTO public.galaxy VALUES (2, 'Andromeda', 'spiral', 'Nearest large galaxy, M31', 2537000.00, 220000, true);
INSERT INTO public.galaxy VALUES (3, 'Triangulum', 'spiral', 'M33, third largest of the Local Group', 2730000.00, 60000, false);
INSERT INTO public.galaxy VALUES (4, 'Large Magellanic Cloud', 'irregular', 'Satellite galaxy of the Milky Way', 163000.00, 14000, false);
INSERT INTO public.galaxy VALUES (5, 'Sombrero', 'spiral', 'M104, bright nucleus and dust lane', 29350000.00, 49000, true);
INSERT INTO public.galaxy VALUES (6, 'Whirlpool', 'spiral', 'M51, interacting with NGC 5195', 23000000.00, 76000, true);


--
-- Data for Name: moon; Type: TABLE DATA; Schema: public; Owner: freecodecamp
--

INSERT INTO public.moon VALUES (1, 'Moon', 3, 1737, 27.32, true);
INSERT INTO public.moon VALUES (2, 'Phobos', 4, 11, 0.32, false);
INSERT INTO public.moon VALUES (3, 'Deimos', 4, 6, 1.26, false);
INSERT INTO public.moon VALUES (4, 'Io', 5, 1822, 1.77, true);
INSERT INTO public.moon VALUES (5, 'Europa', 5, 1561, 3.55, true);
INSERT INTO public.moon VALUES (6, 'Ganymede', 5, 2634, 7.15, true);
INSERT INTO public.moon VALUES (7, 'Callisto', 5, 2410, 16.69, true);
INSERT INTO public.moon VALUES (8, 'Amalthea', 5, 84, 0.50, false);
INSERT INTO public.moon VALUES (9, 'Himalia', 5, 70, 250.56, false);
INSERT INTO public.moon VALUES (10, 'Mimas', 6, 198, 0.94, true);
INSERT INTO public.moon VALUES (11, 'Enceladus', 6, 252, 1.37, true);
INSERT INTO public.moon VALUES (12, 'Tethys', 6, 531, 1.89, true);
INSERT INTO public.moon VALUES (13, 'Dione', 6, 561, 2.74, true);
INSERT INTO public.moon VALUES (14, 'Rhea', 6, 764, 4.52, true);
INSERT INTO public.moon VALUES (15, 'Titan', 6, 2575, 15.95, true);
INSERT INTO public.moon VALUES (16, 'Iapetus', 6, 735, 79.32, true);
INSERT INTO public.moon VALUES (17, 'Miranda', 7, 236, 1.41, true);
INSERT INTO public.moon VALUES (18, 'Ariel', 7, 579, 2.52, true);
INSERT INTO public.moon VALUES (19, 'Umbriel', 7, 585, 4.14, true);
INSERT INTO public.moon VALUES (20, 'Titania', 7, 789, 8.71, true);
INSERT INTO public.moon VALUES (21, 'Oberon', 7, 761, 13.46, true);
INSERT INTO public.moon VALUES (22, 'Triton', 8, 1353, 5.88, true);
INSERT INTO public.moon VALUES (23, 'Nereid', 8, 170, 360.13, false);


--
-- Data for Name: planet; Type: TABLE DATA; Schema: public; Owner: freecodecamp
--

INSERT INTO public.planet VALUES (1, 'Mercury', 1, 'terrestrial', 2440, 87.97, false, 'Closest planet to the Sun');
INSERT INTO public.planet VALUES (2, 'Venus', 1, 'terrestrial', 6052, 224.70, false, 'Dense CO2 atmosphere');
INSERT INTO public.planet VALUES (3, 'Earth', 1, 'terrestrial', 6371, 365.26, true, 'Only known planet with life');
INSERT INTO public.planet VALUES (4, 'Mars', 1, 'terrestrial', 3390, 686.98, false, 'The red planet');
INSERT INTO public.planet VALUES (5, 'Jupiter', 1, 'gas giant', 69911, 4332.59, false, 'Largest planet of the Solar System');
INSERT INTO public.planet VALUES (6, 'Saturn', 1, 'gas giant', 58232, 10759.22, false, 'Prominent ring system');
INSERT INTO public.planet VALUES (7, 'Uranus', 1, 'ice giant', 25362, 30688.50, false, 'Rotates on its side');
INSERT INTO public.planet VALUES (8, 'Neptune', 1, 'ice giant', 24622, 60182.00, false, 'Farthest known planet of the Solar System');
INSERT INTO public.planet VALUES (9, 'Proxima Centauri b', 2, 'terrestrial', 6900, 11.19, false, 'Exoplanet in the habitable zone');
INSERT INTO public.planet VALUES (10, 'Proxima Centauri d', 2, 'terrestrial', 5200, 5.12, false, 'Small exoplanet candidate');
INSERT INTO public.planet VALUES (11, 'Vega b', 6, 'hot super-Earth', 12000, 2.43, false, 'Candidate exoplanet around Vega');
INSERT INTO public.planet VALUES (12, 'Sirius c', 3, 'gas giant', 50000, 900.00, false, 'Hypothetical planet used as example');


--
-- Data for Name: star; Type: TABLE DATA; Schema: public; Owner: freecodecamp
--

INSERT INTO public.star VALUES (1, 'Sun', 1, 'G2V', 1.000, 4600, false);
INSERT INTO public.star VALUES (2, 'Proxima Centauri', 1, 'M5.5Ve', 0.122, 4850, true);
INSERT INTO public.star VALUES (3, 'Sirius', 1, 'A1V', 2.063, 242, true);
INSERT INTO public.star VALUES (4, 'Betelgeuse', 1, 'M1-2Ia', 16.500, 8, false);
INSERT INTO public.star VALUES (5, 'Alpheratz', 2, 'B8IVpMnHg', 3.800, 60, true);
INSERT INTO public.star VALUES (6, 'Vega', 1, 'A0Va', 2.135, 455, false);


--
-- Name: comet_comet_id_seq; Type: SEQUENCE SET; Schema: public; Owner: freecodecamp
--

SELECT pg_catalog.setval('public.comet_comet_id_seq', 4, true);


--
-- Name: galaxy_galaxy_id_seq; Type: SEQUENCE SET; Schema: public; Owner: freecodecamp
--

SELECT pg_catalog.setval('public.galaxy_galaxy_id_seq', 6, true);


--
-- Name: moon_moon_id_seq; Type: SEQUENCE SET; Schema: public; Owner: freecodecamp
--

SELECT pg_catalog.setval('public.moon_moon_id_seq', 23, true);


--
-- Name: planet_planet_id_seq; Type: SEQUENCE SET; Schema: public; Owner: freecodecamp
--

SELECT pg_catalog.setval('public.planet_planet_id_seq', 12, true);


--
-- Name: star_star_id_seq; Type: SEQUENCE SET; Schema: public; Owner: freecodecamp
--

SELECT pg_catalog.setval('public.star_star_id_seq', 6, true);


--
-- Name: comet comet_name_key; Type: CONSTRAINT; Schema: public; Owner: freecodecamp
--

ALTER TABLE ONLY public.comet
    ADD CONSTRAINT comet_name_key UNIQUE (name);


--
-- Name: comet comet_pkey; Type: CONSTRAINT; Schema: public; Owner: freecodecamp
--

ALTER TABLE ONLY public.comet
    ADD CONSTRAINT comet_pkey PRIMARY KEY (comet_id);


--
-- Name: galaxy galaxy_name_key; Type: CONSTRAINT; Schema: public; Owner: freecodecamp
--

ALTER TABLE ONLY public.galaxy
    ADD CONSTRAINT galaxy_name_key UNIQUE (name);


--
-- Name: galaxy galaxy_pkey; Type: CONSTRAINT; Schema: public; Owner: freecodecamp
--

ALTER TABLE ONLY public.galaxy
    ADD CONSTRAINT galaxy_pkey PRIMARY KEY (galaxy_id);


--
-- Name: moon moon_name_key; Type: CONSTRAINT; Schema: public; Owner: freecodecamp
--

ALTER TABLE ONLY public.moon
    ADD CONSTRAINT moon_name_key UNIQUE (name);


--
-- Name: moon moon_pkey; Type: CONSTRAINT; Schema: public; Owner: freecodecamp
--

ALTER TABLE ONLY public.moon
    ADD CONSTRAINT moon_pkey PRIMARY KEY (moon_id);


--
-- Name: planet planet_name_key; Type: CONSTRAINT; Schema: public; Owner: freecodecamp
--

ALTER TABLE ONLY public.planet
    ADD CONSTRAINT planet_name_key UNIQUE (name);


--
-- Name: planet planet_pkey; Type: CONSTRAINT; Schema: public; Owner: freecodecamp
--

ALTER TABLE ONLY public.planet
    ADD CONSTRAINT planet_pkey PRIMARY KEY (planet_id);


--
-- Name: star star_name_key; Type: CONSTRAINT; Schema: public; Owner: freecodecamp
--

ALTER TABLE ONLY public.star
    ADD CONSTRAINT star_name_key UNIQUE (name);


--
-- Name: star star_pkey; Type: CONSTRAINT; Schema: public; Owner: freecodecamp
--

ALTER TABLE ONLY public.star
    ADD CONSTRAINT star_pkey PRIMARY KEY (star_id);


--
-- Name: moon moon_planet_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: freecodecamp
--

ALTER TABLE ONLY public.moon
    ADD CONSTRAINT moon_planet_id_fkey FOREIGN KEY (planet_id) REFERENCES public.planet(planet_id);


--
-- Name: planet planet_star_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: freecodecamp
--

ALTER TABLE ONLY public.planet
    ADD CONSTRAINT planet_star_id_fkey FOREIGN KEY (star_id) REFERENCES public.star(star_id);


--
-- Name: star star_galaxy_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: freecodecamp
--

ALTER TABLE ONLY public.star
    ADD CONSTRAINT star_galaxy_id_fkey FOREIGN KEY (galaxy_id) REFERENCES public.galaxy(galaxy_id);


--
-- PostgreSQL database dump complete
--

