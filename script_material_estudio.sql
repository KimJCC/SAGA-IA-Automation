-- PostgreSQL database dump
--

\restrict yXunelCkwM4hoBXiN4aPjwF2ExZckL1mftxm2mou0qlmCpti3htqXKb8f3KZmkr

-- Dumped from database version 16.13 (Debian 16.13-1.pgdg13+1)
-- Dumped by pg_dump version 16.13 (Debian 16.13-1.pgdg13+1)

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

--
-- Data for Name: material_estudio; Type: TABLE DATA; Schema: public; Owner: user_ana
--

INSERT INTO public.material_estudio (id, pregunta, respuesta, tema, fecha_creacion, opcion_a, opcion_b, opcion_c, correcta, explicacion) VALUES (1, 'Según el texto, ¿cuál de los siguientes NO es un beneficio principal de aplicar la teoría del color en el diseño?', NULL, 'Teoría del Color', '2026-05-14 08:44:25.580776', 'Permite un diseño visual impactante que capta la atención del público.', 'Asegura la reducción de los costos de producción y materiales.', 'Contribuye a una mejor expresión de la personalidad y el mensaje de una marca.', 'B', 'El texto enumera tres beneficios principales de la teoría del color: ''Diseño visual impactante'', ''Experiencia de usuario mejorada'' y ''Mejor expresión de marca''. La reducción de costos de producción no se menciona como uno de estos beneficios clave.');
INSERT INTO public.material_estudio (id, pregunta, respuesta, tema, fecha_creacion, opcion_a, opcion_b, opcion_c, correcta, explicacion) VALUES (2, 'Según el texto, ¿cuál de las siguientes opciones describe el propósito principal de la teoría del color?', NULL, 'Sistemas', '2026-06-03 23:31:36.167176', 'Ayudar a los creativos a comprender cómo interactúan los colores para lograr armonía cromática y elegir paletas que evoquen emociones.', 'Definir los colores primarios, secundarios y terciarios exclusivamente para la impresión de documentos.', 'Determinar la cantidad exacta de pigmento que se debe usar en una obra de arte para maximizar la saturación.', 'A', 'El texto indica que ''La teoría del color ayuda a artistas, diseñadores gráficos y equipos de producto a comprender cómo interactúan los colores para lograr la armonía cromática. Este marco conceptual permite a los creativos elegir una paleta de colores que despierte emociones y deje una huella duradera en el público.''');


--
-- Name: material_estudio_id_seq; Type: SEQUENCE SET; Schema: public; Owner: user_ana
--

SELECT pg_catalog.setval('public.material_estudio_id_seq', 2, true);


--
-- PostgreSQL database dump complete
--