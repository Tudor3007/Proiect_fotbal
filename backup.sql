--
-- PostgreSQL database dump
--

\restrict VUQ2mKumFxtAqMRG7jh4FvyiZYxQAPDKyLmILTbnUFAqIDHymXhCIQWJUPvuiqe

-- Dumped from database version 18.6
-- Dumped by pg_dump version 18.6

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Data for Name: echipament_fotbal_brand; Type: TABLE DATA; Schema: django; Owner: tudor_django
--

INSERT INTO django.echipament_fotbal_brand (id, nume, tara_origine, an_infiintare, website) VALUES (1, 'Nike', 'SUA', 1964, 'https://www.nike.com');
INSERT INTO django.echipament_fotbal_brand (id, nume, tara_origine, an_infiintare, website) VALUES (2, 'Adidas', 'Germania', 1949, 'https://www.adidas.com');
INSERT INTO django.echipament_fotbal_brand (id, nume, tara_origine, an_infiintare, website) VALUES (3, 'Puma', 'Germania', 1948, 'https://www.puma.com');
INSERT INTO django.echipament_fotbal_brand (id, nume, tara_origine, an_infiintare, website) VALUES (4, 'Joma', 'Spania', 1965, 'https://www.joma-sport.com');
INSERT INTO django.echipament_fotbal_brand (id, nume, tara_origine, an_infiintare, website) VALUES (5, 'Umbro', 'Anglia', 1924, 'https://www.umbro.com');


--
-- Name: echipament_fotbal_brand_id_seq; Type: SEQUENCE SET; Schema: django; Owner: tudor_django
--

SELECT pg_catalog.setval('django.echipament_fotbal_brand_id_seq', 5, true);


--
-- PostgreSQL database dump complete
--

\unrestrict VUQ2mKumFxtAqMRG7jh4FvyiZYxQAPDKyLmILTbnUFAqIDHymXhCIQWJUPvuiqe

--
-- PostgreSQL database dump
--

\restrict 9Dx7Tza9LomRYAUULANwANe6brLMqeuatdgKuxBe3r8UojRnfQqi3gKQadlldAn

-- Dumped from database version 18.6
-- Dumped by pg_dump version 18.6

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Data for Name: echipament_fotbal_categorie; Type: TABLE DATA; Schema: django; Owner: tudor_django
--

INSERT INTO django.echipament_fotbal_categorie (id, nume, slug, descriere, culoare, sigla, ordine_afisare) VALUES (1, 'Ghete', 'ghete', 'Ghete pentru iarba naturala si sintetica', '#00AA00', 'categorii/soccer-boot.png', 2);
INSERT INTO django.echipament_fotbal_categorie (id, nume, slug, descriere, culoare, sigla, ordine_afisare) VALUES (6, 'Test', 'test', '', '#000000', '', 0);
INSERT INTO django.echipament_fotbal_categorie (id, nume, slug, descriere, culoare, sigla, ordine_afisare) VALUES (2, 'Mingi', 'mingi', 'Mingi de meci si de antrenament', '#FF8800', 'categorii/soccer-ball-variant.png', 1);
INSERT INTO django.echipament_fotbal_categorie (id, nume, slug, descriere, culoare, sigla, ordine_afisare) VALUES (3, 'Tricouri', 'tricouri', 'Tricouri de echipe si de antrenament', '#0055FF', 'categorii/t-shirt.png', 3);
INSERT INTO django.echipament_fotbal_categorie (id, nume, slug, descriere, culoare, sigla, ordine_afisare) VALUES (4, 'Echipament portar', 'echipament-portar', 'Manusi si echipament pentru portari', '#AA00AA', 'categorii/safety-gloves.png', 4);
INSERT INTO django.echipament_fotbal_categorie (id, nume, slug, descriere, culoare, sigla, ordine_afisare) VALUES (5, 'Accesorii', 'accesorii', 'Aparatori, jambiere si alte accesorii', '#555555', 'categorii/socks.png', 5);


--
-- Name: echipament_fotbal_categorie_id_seq; Type: SEQUENCE SET; Schema: django; Owner: tudor_django
--

SELECT pg_catalog.setval('django.echipament_fotbal_categorie_id_seq', 6, true);


--
-- PostgreSQL database dump complete
--

\unrestrict 9Dx7Tza9LomRYAUULANwANe6brLMqeuatdgKuxBe3r8UojRnfQqi3gKQadlldAn

--
-- PostgreSQL database dump
--

\restrict tPzgQ3RgYDll11YMK2j9bBikB7aEAsyplkxe6iMVRFZqV7Snlxl5TjBy1EXXdbU

-- Dumped from database version 18.6
-- Dumped by pg_dump version 18.6

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Data for Name: echipament_fotbal_magazin; Type: TABLE DATA; Schema: django; Owner: tudor_django
--

INSERT INTO django.echipament_fotbal_magazin (id, nume, adresa, oras, telefon, data_deschidere) VALUES (1, 'Goal Gear Centru', 'Bulevardul Magheru 10', 'Bucuresti', '0721000001', '2020-03-15');
INSERT INTO django.echipament_fotbal_magazin (id, nume, adresa, oras, telefon, data_deschidere) VALUES (2, 'Goal Gear AFI Cotroceni', 'Bulevardul Vasile Milea 4', 'Bucuresti', '0721000002', '2021-06-01');
INSERT INTO django.echipament_fotbal_magazin (id, nume, adresa, oras, telefon, data_deschidere) VALUES (3, 'Goal Gear Ploiesti', 'Strada Republicii 25', 'Ploiesti', '0721000003', '2022-09-10');
INSERT INTO django.echipament_fotbal_magazin (id, nume, adresa, oras, telefon, data_deschidere) VALUES (4, 'Goal Gear Cluj', 'Strada Memorandumului 12', 'Cluj-Napoca', '0721000004', '2023-04-20');
INSERT INTO django.echipament_fotbal_magazin (id, nume, adresa, oras, telefon, data_deschidere) VALUES (5, 'Goal Gear Iasi', 'Bulevardul Stefan cel Mare 8', 'Iasi', '0721000005', '2024-11-05');


--
-- Name: echipament_fotbal_magazin_id_seq; Type: SEQUENCE SET; Schema: django; Owner: tudor_django
--

SELECT pg_catalog.setval('django.echipament_fotbal_magazin_id_seq', 5, true);


--
-- PostgreSQL database dump complete
--

\unrestrict tPzgQ3RgYDll11YMK2j9bBikB7aEAsyplkxe6iMVRFZqV7Snlxl5TjBy1EXXdbU

--
-- PostgreSQL database dump
--

\restrict 1JXgVvWHEXhdPtIT6jzgKlWBkObEgCPfvixbGpENJZwLrnMeHpToAnQrfROptuE

-- Dumped from database version 18.6
-- Dumped by pg_dump version 18.6

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Data for Name: echipament_fotbal_produs; Type: TABLE DATA; Schema: django; Owner: tudor_django
--

INSERT INTO django.echipament_fotbal_produs (id, nume, descriere, pret, culoare, marimi_disponibile, gen, in_promotie, data_adaugare, brand_id, categorie_id, imagine, stoc, taguri) VALUES (1, 'Nike Mercurial Vapor 16', 'Ghete usoare pentru viteza, ideale pentru extreme si atacanti. Talpa FG pentru iarba naturala.', 1299.99, 'Albastru/Roz', '{40,41,42,43,44}', 'barbati', false, '2026-11-06 23:50:55.833194+02', 1, 1, 'produse/ZMVAPOR16ELITEFG.png.avif', 12, '{profesional,iarba-naturala,viteza}');
INSERT INTO django.echipament_fotbal_produs (id, nume, descriere, pret, culoare, marimi_disponibile, gen, in_promotie, data_adaugare, brand_id, categorie_id, imagine, stoc, taguri) VALUES (2, 'Adidas Predator Elite', 'Ghete cu zone de aderenta pe fata pentru control si suturi precise. Talpa FG.', 1149.00, 'Negru/Rosu', '{39,40,41,42,43}', 'unisex', false, '2026-11-06 23:52:30.106535+02', 2, 1, 'produse/adidas_predator_elite.jpg.avif', 3, '{profesional,iarba-naturala,control}');
INSERT INTO django.echipament_fotbal_produs (id, nume, descriere, pret, culoare, marimi_disponibile, gen, in_promotie, data_adaugare, brand_id, categorie_id, imagine, stoc, taguri) VALUES (3, 'Puma Future 8 Ultimate', 'Ghete cu sistem de siret adaptabil, pentru jucatori creativi de mijlocul terenului.', 999.00, 'Verde', '{40,41,42,43}', 'barbati', true, '2026-11-06 23:53:33.826358+02', 3, 1, 'produse/puma_future_8.webp', 8, '{profesional,iarba-naturala}');
INSERT INTO django.echipament_fotbal_produs (id, nume, descriere, pret, culoare, marimi_disponibile, gen, in_promotie, data_adaugare, brand_id, categorie_id, imagine, stoc, taguri) VALUES (6, 'Nike Flight', 'Minge de meci cu traiectorie stabila si aderenta buna pe orice vreme.', 749.99, 'Alb/Galben', '{5}', 'unisex', true, '2026-11-06 23:56:17.615452+02', 1, 2, 'produse/nike_flight.webp', 15, '{profesional,meci-oficial}');
INSERT INTO django.echipament_fotbal_produs (id, nume, descriere, pret, culoare, marimi_disponibile, gen, in_promotie, data_adaugare, brand_id, categorie_id, imagine, stoc, taguri) VALUES (5, 'Adidas UCL pro', 'Minge oficiala de meci inspirata din Liga Campionilor, certificata FIFA Quality Pro.', 699.99, 'Alb/Albastru', '{5}', 'unisex', false, '2026-11-06 23:55:29.966074+02', 2, 2, 'produse/adidas_ucl_pro.jpg.avif', 2, '{profesional,meci-oficial}');
INSERT INTO django.echipament_fotbal_produs (id, nume, descriere, pret, culoare, marimi_disponibile, gen, in_promotie, data_adaugare, brand_id, categorie_id, imagine, stoc, taguri) VALUES (9, 'Manusi portar Predator Pro', 'Manusi cu palma din latex de calitate pentru priza sigura la mingi puternice.', 459.00, 'Negru/Alb', '{8,9,10,11}', 'unisex', false, '2026-11-06 23:59:07.638264+02', 2, 4, 'produse/predator_pro.jpg.avif', 6, '{profesional,portar}');
INSERT INTO django.echipament_fotbal_produs (id, nume, descriere, pret, culoare, marimi_disponibile, gen, in_promotie, data_adaugare, brand_id, categorie_id, imagine, stoc, taguri) VALUES (4, 'Nike Phantom Junior', '', 349.99, 'Rosu/Negru', '{33,34,35,36}', 'copii', true, '2026-11-06 23:54:22.660427+02', 1, 1, 'produse/phantom_junior.png.avif', 20, '{copii,antrenament}');
INSERT INTO django.echipament_fotbal_produs (id, nume, descriere, pret, culoare, marimi_disponibile, gen, in_promotie, data_adaugare, brand_id, categorie_id, imagine, stoc, taguri) VALUES (7, 'Tricou Nationala Romaniei', 'Tricoul oficial de acasa al echipei nationale, din material respirabil.', 349.00, 'Galben', '{S,M,L,XL}', 'barbati', false, '2026-11-06 23:57:10.162341+02', 4, 3, 'produse/tricou_nationala.jpg.webp', 25, '{nationala,suporteri}');
INSERT INTO django.echipament_fotbal_produs (id, nume, descriere, pret, culoare, marimi_disponibile, gen, in_promotie, data_adaugare, brand_id, categorie_id, imagine, stoc, taguri) VALUES (10, 'Jambiere Umbro Diamond', 'Jambiere clasice cu model in romb, elastice si rezistente la purtare.', 49.99, 'Rosu', '{S,M,L}', 'unisex', true, '2026-11-06 23:59:59.656983+02', 5, 5, '', 30, '{antrenament,accesorii}');
INSERT INTO django.echipament_fotbal_produs (id, nume, descriere, pret, culoare, marimi_disponibile, gen, in_promotie, data_adaugare, brand_id, categorie_id, imagine, stoc, taguri) VALUES (8, 'Tricou antrenament Dri-FIT', 'Tricou de antrenament din material care elimina transpiratia, croit pentru femei.', 149.99, 'Negru', '{XS,S,M,L}', 'femei', false, '2026-11-06 23:58:13.591456+02', 1, 3, '', 4, '{antrenament,femei}');


--
-- Name: echipament_fotbal_produs_id_seq; Type: SEQUENCE SET; Schema: django; Owner: tudor_django
--

SELECT pg_catalog.setval('django.echipament_fotbal_produs_id_seq', 10, true);


--
-- PostgreSQL database dump complete
--

\unrestrict 1JXgVvWHEXhdPtIT6jzgKlWBkObEgCPfvixbGpENJZwLrnMeHpToAnQrfROptuE

--
-- PostgreSQL database dump
--

\restrict zZ4nKTbeL51flSiFqENAgDBfCbohyPpmffbXfeyTTKOEiSevKe0Dd2PssTrJaWp

-- Dumped from database version 18.6
-- Dumped by pg_dump version 18.6

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Data for Name: echipament_fotbal_raion; Type: TABLE DATA; Schema: django; Owner: tudor_django
--

INSERT INTO django.echipament_fotbal_raion (id, numar, nume, etaj, magazin_id) VALUES (1, 1, 'Ghete', 0, 1);
INSERT INTO django.echipament_fotbal_raion (id, numar, nume, etaj, magazin_id) VALUES (2, 2, 'Mingi', 0, 1);
INSERT INTO django.echipament_fotbal_raion (id, numar, nume, etaj, magazin_id) VALUES (3, 3, 'Tricouri', 1, 1);
INSERT INTO django.echipament_fotbal_raion (id, numar, nume, etaj, magazin_id) VALUES (4, 1, 'Ghete', 0, 2);
INSERT INTO django.echipament_fotbal_raion (id, numar, nume, etaj, magazin_id) VALUES (5, 2, 'Accesorii', 1, 2);


--
-- Name: echipament_fotbal_raion_id_seq; Type: SEQUENCE SET; Schema: django; Owner: tudor_django
--

SELECT pg_catalog.setval('django.echipament_fotbal_raion_id_seq', 5, true);


--
-- PostgreSQL database dump complete
--

\unrestrict zZ4nKTbeL51flSiFqENAgDBfCbohyPpmffbXfeyTTKOEiSevKe0Dd2PssTrJaWp

--
-- PostgreSQL database dump
--

\restrict lETxtcPKJj63FGfCeeAqIFYdfjqPS8NxkxsrsOCJnDcgY9c3Oa3lp2IZJ07GcAC

-- Dumped from database version 18.6
-- Dumped by pg_dump version 18.6

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Data for Name: echipament_fotbal_disponibilin; Type: TABLE DATA; Schema: django; Owner: tudor_django
--

INSERT INTO django.echipament_fotbal_disponibilin (id, cantitate, magazin_id, produs_id) VALUES (1, 16, 1, 1);
INSERT INTO django.echipament_fotbal_disponibilin (id, cantitate, magazin_id, produs_id) VALUES (2, 5, 2, 1);
INSERT INTO django.echipament_fotbal_disponibilin (id, cantitate, magazin_id, produs_id) VALUES (3, 8, 1, 2);
INSERT INTO django.echipament_fotbal_disponibilin (id, cantitate, magazin_id, produs_id) VALUES (4, 20, 3, 5);
INSERT INTO django.echipament_fotbal_disponibilin (id, cantitate, magazin_id, produs_id) VALUES (5, 15, 4, 7);
INSERT INTO django.echipament_fotbal_disponibilin (id, cantitate, magazin_id, produs_id) VALUES (6, 0, 5, 9);


--
-- Name: echipament_fotbal_disponibilin_id_seq; Type: SEQUENCE SET; Schema: django; Owner: tudor_django
--

SELECT pg_catalog.setval('django.echipament_fotbal_disponibilin_id_seq', 6, true);


--
-- PostgreSQL database dump complete
--

\unrestrict lETxtcPKJj63FGfCeeAqIFYdfjqPS8NxkxsrsOCJnDcgY9c3Oa3lp2IZJ07GcAC

