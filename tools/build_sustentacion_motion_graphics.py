# -*- coding: utf-8 -*-
"""
Generador de Motion Graphics HTML para Sustentación Parcial Corte II 2026-2
Formato visual institucional: Universidad de Pamplona (presentacion_formato_original.pptx)
Cobertura completa: Avance 1 al Avance 5 + 12 criterios de evaluación (evaluacion parcial.jpg)
Autor único en presentación: Juan Diego Torres Molina
Sin emojis, sin contadores numéricos ni temporizadores en pantalla.
"""
import base64
import os
import re
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS_DIR = os.path.join(ROOT, "docs")
PPTX_ORIGINAL = os.path.join(DOCS_DIR, "presentacion_formato_original.pptx")
OUTPUT_HTML = os.path.join(DOCS_DIR, "sustentacion_motion_graphics.html")


def load_pptx_media_b64(pptx_path, media_name):
    ext = media_name.split(".")[-1].lower()
    mime = "image/jpeg" if ext in ("jpg", "jpeg") else "image/png"
    with zipfile.ZipFile(pptx_path, "r") as zf:
        raw = zf.read(f"ppt/media/{media_name}")
    return f"data:{mime};base64,{base64.b64encode(raw).decode('ascii')}"


img_cover_b64 = load_pptx_media_b64(PPTX_ORIGINAL, "image1.jpeg")
img_content_b64 = load_pptx_media_b64(PPTX_ORIGINAL, "image2.jpeg")

HTML_TEMPLATE = r"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#faf8f5">
<title>Sustentación Proyecto de Aula — Avances 1 al 5 · Juan Diego Torres Molina</title>
<style>
:root {
  --bg: #faf8f5;
  --panel: rgba(255, 255, 255, 0.90);
  --panel-strong: rgba(255, 255, 255, 0.96);
  --ink: #18202c;
  --muted: #526071;
  --crimson: #9e1b24;
  --crimson-dark: #6e1018;
  --crimson-soft: rgba(158, 27, 36, 0.08);
  --gold: #b8860b;
  --gold-bright: #d4a017;
  --gold-soft: rgba(184, 134, 11, 0.12);
  --navy: #1e3a5f;
  --navy-soft: rgba(30, 58, 95, 0.09);
  --teal: #0f766e;
  --teal-soft: rgba(15, 118, 110, 0.10);
  --line: rgba(24, 32, 44, 0.11);
  --line-crimson: rgba(158, 27, 36, 0.22);
  --shadow: 0 16px 42px rgba(24, 32, 44, 0.07);
  --ease: cubic-bezier(.2, .75, .2, 1);
}

* { box-sizing: border-box; }
html, body {
  margin: 0;
  width: 100%;
  height: 100%;
  overflow: hidden;
  background: var(--bg);
  color: var(--ink);
  font-family: "Calibri", "Segoe UI", Inter, system-ui, -apple-system, sans-serif;
  font-synthesis: none;
  -webkit-font-smoothing: antialiased;
}

button { font: inherit; }
button:focus-visible { outline: 2px solid var(--crimson); outline-offset: 3px; }
svg { display: block; }

/* Fondo institucional de la plantilla original */
.template-bg {
  position: fixed;
  inset: 0;
  background-size: 100% 100%;
  background-position: center;
  background-repeat: no-repeat;
  pointer-events: none;
  z-index: 0;
  transition: opacity .55s var(--ease);
}
.template-bg.cover {
  background-image: url('__IMG_COVER__');
  opacity: 1;
}
.template-bg.content {
  background-image: url('__IMG_CONTENT__');
  opacity: 0;
}

/* Lienzo de partículas sutiles en tonos institucionales */
#ambient {
  position: fixed;
  inset: 0;
  width: 100%;
  height: 100%;
  opacity: .55;
  pointer-events: none;
  z-index: 1;
}

/* Barra de progreso superior minimalista */
.progress-top {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  height: 4px;
  background: rgba(158, 27, 36, 0.08);
  z-index: 30;
}
.progress-fill {
  height: 100%;
  width: 8.33%;
  background: linear-gradient(90deg, var(--crimson), var(--gold-bright));
  box-shadow: 0 0 12px rgba(158, 27, 36, 0.35);
  transition: width .55s var(--ease);
}

/* Navegación superior discreta */
.topbar {
  position: fixed;
  z-index: 25;
  left: 4.5vw;
  top: 14px;
  display: flex;
  align-items: center;
  gap: 14px;
}
.brand-pill {
  display: inline-flex;
  align-items: center;
  gap: 9px;
  padding: 5px 13px;
  border-radius: 999px;
  background: rgba(255, 255, 255, 0.88);
  border: 1px solid var(--line-crimson);
  box-shadow: 0 4px 14px rgba(24, 32, 44, 0.05);
  font-size: 11px;
  font-weight: 700;
  letter-spacing: .14em;
  text-transform: uppercase;
  color: var(--crimson);
  backdrop-filter: blur(8px);
}
.brand-dot {
  width: 7px;
  height: 7px;
  border-radius: 50%;
  background: var(--crimson);
  box-shadow: 0 0 8px var(--crimson);
}
.section-pill {
  font-size: 11px;
  font-weight: 700;
  letter-spacing: .12em;
  text-transform: uppercase;
  color: var(--muted);
  background: rgba(255, 255, 255, 0.78);
  padding: 5px 12px;
  border-radius: 999px;
  border: 1px solid var(--line);
}

/* Escenario de diapositivas */
.deck {
  position: fixed;
  inset: 0;
  z-index: 5;
}
.slide {
  position: absolute;
  inset: 0;
  padding: 54px 5.2vw 11.2vh;
  display: flex;
  align-items: center;
  justify-content: center;
  visibility: hidden;
  opacity: 0;
  transform: translate3d(4vw, 0, 0) scale(.985);
  transition: opacity .6s var(--ease), transform .6s var(--ease), visibility .6s;
  pointer-events: none;
}
.slide[data-bg="cover"] {
  padding: 25.5vh 5.5vw 13.5vh;
}
.slide.past {
  transform: translate3d(-4vw, 0, 0) scale(.985);
}
.slide.active {
  visibility: visible;
  opacity: 1;
  transform: none;
  pointer-events: auto;
  z-index: 2;
}
.slide-inner {
  width: min(1360px, 100%);
  margin: auto;
  position: relative;
}

/* Animaciones escalonadas de entrada (Motion Graphics) */
.reveal {
  opacity: 0;
  transform: translateY(22px);
  filter: blur(4px);
}
.active .reveal {
  animation: reveal .7s var(--ease) forwards;
  animation-delay: calc(90ms + var(--i, 0) * 85ms);
}
@keyframes reveal {
  to { opacity: 1; transform: none; filter: none; }
}

/* Tipografía editorial */
.slide-head {
  display: flex;
  align-items: flex-end;
  justify-content: space-between;
  gap: 20px;
  margin-bottom: 18px;
  padding-right: 9.5vw; /* Espacio libre para el escudo superior derecho de la plantilla */
}
.chapter {
  display: inline-flex;
  align-items: center;
  gap: 10px;
  color: var(--crimson);
  font-size: 11px;
  font-weight: 800;
  letter-spacing: .18em;
  text-transform: uppercase;
  margin-bottom: 6px;
}
.chapter:before {
  content: "";
  width: 26px;
  height: 2px;
  background: linear-gradient(90deg, var(--crimson), var(--gold));
}
.chapter .num {
  color: var(--gold);
  font-weight: 900;
}

h1, h2, h3, h4, p { margin-top: 0; }
h1 {
  font-size: clamp(32px, 3.8vw, 56px);
  line-height: 1.04;
  letter-spacing: -.035em;
  color: var(--crimson);
  margin-bottom: 14px;
  font-weight: 800;
}
h2 {
  font-size: clamp(24px, 2.65vw, 40px);
  line-height: 1.08;
  letter-spacing: -.03em;
  color: var(--ink);
  margin: 0;
  font-weight: 800;
}
h3 {
  font-size: 16px;
  line-height: 1.25;
  margin-bottom: 6px;
  letter-spacing: -.01em;
  color: var(--ink);
  font-weight: 700;
}
p {
  line-height: 1.5;
  color: var(--muted);
  margin-bottom: 0;
}
.lead {
  font-size: clamp(14px, 1.25vw, 18px);
  max-width: 680px;
  line-height: 1.5;
  color: var(--muted);
}

.accent { color: var(--crimson); }
.gold { color: var(--gold); }
.navy { color: var(--navy); }
.teal { color: var(--teal); }
.muted { color: var(--muted); }
.mono { font-family: "SFMono-Regular", Consolas, "Liberation Mono", monospace; }

.eyebrow {
  font-size: 10px;
  text-transform: uppercase;
  letter-spacing: .16em;
  font-weight: 800;
  color: var(--crimson);
}

.tag {
  display: inline-flex;
  align-items: center;
  gap: 7px;
  border: 1px solid var(--line-crimson);
  border-radius: 999px;
  padding: 5px 11px;
  font-size: 11px;
  font-weight: 600;
  color: var(--ink);
  background: rgba(255, 255, 255, 0.85);
  white-space: nowrap;
}
.tag:before {
  content: "";
  width: 6px;
  height: 6px;
  border-radius: 50%;
  background: var(--crimson);
}
.tag.gold-tag { border-color: rgba(184, 134, 11, 0.35); }
.tag.gold-tag:before { background: var(--gold-bright); }
.tag.navy-tag { border-color: rgba(30, 58, 95, 0.3); }
.tag.navy-tag:before { background: var(--navy); }

.glass {
  border: 1px solid var(--line);
  border-top: 2px solid var(--crimson);
  background: var(--panel);
  backdrop-filter: blur(10px);
  border-radius: 16px;
  box-shadow: var(--shadow);
}
.glass.gold-top { border-top-color: var(--gold-bright); }
.glass.navy-top { border-top-color: var(--navy); }
.glass.teal-top { border-top-color: var(--teal); }

.watermark {
  position: absolute;
  right: 2vw;
  top: 52%;
  transform: translateY(-50%);
  font-size: min(26vw, 340px);
  font-weight: 900;
  line-height: 1;
  color: transparent;
  -webkit-text-stroke: 1.5px rgba(158, 27, 36, 0.05);
  pointer-events: none;
  z-index: -1;
  letter-spacing: -.08em;
}

/* ESCENA 1: PORTADA + LOCKER 3D ANIMADO */
.cover-grid {
  display: grid;
  grid-template-columns: 1.2fr .8fr;
  align-items: center;
  gap: 3.5vw;
}
.cover-title .thin {
  display: block;
  color: var(--ink);
  font-weight: 700;
  font-size: 0.72em;
  margin-bottom: 4px;
}
.cover-sub {
  display: flex;
  gap: 8px;
  flex-wrap: wrap;
  margin: 16px 0 20px;
}
.cover-foot {
  display: flex;
  align-items: center;
  gap: 24px;
  flex-wrap: wrap;
  padding-top: 14px;
  border-top: 1px solid var(--line);
}
.author-block {
  font-size: 13px;
  line-height: 1.45;
  color: var(--muted);
}
.author-block strong {
  display: block;
  font-size: 16px;
  color: var(--crimson-dark);
  font-weight: 800;
}
.primary-btn {
  border: 0;
  border-radius: 999px;
  padding: 11px 20px;
  background: linear-gradient(135deg, var(--crimson), var(--crimson-dark));
  color: #ffffff;
  font-weight: 700;
  font-size: 12px;
  letter-spacing: .04em;
  cursor: pointer;
  display: inline-flex;
  align-items: center;
  gap: 12px;
  box-shadow: 0 10px 26px rgba(158, 27, 36, 0.25);
  transition: transform .25s, box-shadow .25s;
}
.primary-btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 14px 32px rgba(158, 27, 36, 0.35);
}
.ghost-btn {
  border: 1px solid var(--line-crimson);
  border-radius: 999px;
  padding: 8px 14px;
  background: rgba(255, 255, 255, 0.85);
  color: var(--crimson);
  font-weight: 700;
  font-size: 11px;
  cursor: pointer;
  display: inline-flex;
  align-items: center;
  gap: 7px;
  transition: all .2s;
}
.ghost-btn:hover {
  background: var(--crimson);
  color: #ffffff;
}

/* Maqueta 3D animada en CSS */
.hero-machine {
  height: min(40vh, 360px);
  position: relative;
  display: grid;
  place-items: center;
  perspective: 1000px;
}
.orbit {
  position: absolute;
  width: 310px;
  height: 310px;
  border: 1.5px solid rgba(158, 27, 36, 0.18);
  border-radius: 50%;
  animation: spin 24s linear infinite;
}
.orbit:before, .orbit:after {
  content: "";
  position: absolute;
  width: 9px;
  height: 9px;
  border-radius: 50%;
  background: var(--crimson);
  box-shadow: 0 0 14px var(--crimson);
}
.orbit:before { left: 12%; top: 16%; }
.orbit:after {
  right: 6%;
  bottom: 28%;
  background: var(--gold-bright);
  box-shadow: 0 0 14px var(--gold-bright);
}
.orbit.two {
  width: 235px;
  height: 235px;
  animation-direction: reverse;
  animation-duration: 16s;
  border-style: dashed;
  border-color: rgba(184, 134, 11, 0.32);
}
@keyframes spin { to { transform: rotate(360deg); } }

.locker {
  width: 175px;
  height: 245px;
  position: relative;
  transform: rotateY(-10deg) rotateX(3deg);
  transform-style: preserve-3d;
  filter: drop-shadow(0 22px 32px rgba(24, 32, 44, 0.18));
}
.locker-back {
  position: absolute;
  inset: 0;
  border-radius: 16px;
  background: linear-gradient(145deg, #2b3545, #151c27);
  border: 1.5px solid var(--gold);
  box-shadow: inset 0 0 0 7px #1e2634;
}
.locker-inner {
  position: absolute;
  inset: 20px;
  background: radial-gradient(circle at 50% 38%, rgba(212, 160, 23, 0.18), transparent 58%), #0d131c;
  border: 1px solid rgba(212, 160, 23, 0.35);
  border-radius: 8px;
  overflow: hidden;
  display: grid;
  place-items: center;
}
.locker-inner .hammer {
  width: 86px;
  height: 86px;
  color: var(--gold-bright);
  filter: drop-shadow(0 0 18px rgba(212, 160, 23, 0.38));
  animation: hoverTool 3.8s ease-in-out infinite;
}
@keyframes hoverTool { 50% { transform: translateY(-7px) rotate(-4deg); } }
.scan {
  position: absolute;
  left: 8%;
  right: 8%;
  height: 2px;
  background: var(--crimson);
  box-shadow: 0 0 14px 2px var(--crimson);
  animation: scan 3.1s ease-in-out infinite;
}
@keyframes scan {
  0%, 100% { top: 16%; opacity: .25; }
  50% { top: 82%; opacity: 1; }
}
.locker-door {
  position: absolute;
  inset: 0;
  border-radius: 16px;
  border: 1.5px solid rgba(158, 27, 36, 0.45);
  background: linear-gradient(135deg, rgba(158, 27, 36, 0.82), rgba(99, 12, 24, 0.86));
  transform-origin: left;
  animation: door 8s var(--ease) infinite;
  backdrop-filter: blur(2px);
}
.locker-door:before {
  content: "";
  position: absolute;
  inset: 15px;
  border: 1px solid rgba(255, 255, 255, 0.24);
  border-radius: 8px;
  background: rgba(255, 255, 255, 0.04);
}
.locker-door:after {
  content: "";
  position: absolute;
  right: 15px;
  top: 44%;
  width: 6px;
  height: 34px;
  border-radius: 3px;
  background: var(--gold-bright);
  box-shadow: 0 0 12px var(--gold-bright);
}
@keyframes door {
  0%, 20%, 84%, 100% { transform: rotateY(0); }
  36%, 66% { transform: rotateY(-104deg); }
}
.machine-label {
  position: absolute;
  right: 0;
  top: 10%;
  padding: 7px 11px;
  border: 1px solid var(--line-crimson);
  border-radius: 9px;
  background: var(--panel-strong);
  color: var(--crimson-dark);
  font-size: 10px;
  font-weight: 800;
  letter-spacing: .11em;
  text-transform: uppercase;
  box-shadow: var(--shadow);
  animation: float 4s ease-in-out infinite;
}
.machine-label.two {
  left: -10px;
  right: auto;
  top: auto;
  bottom: 12%;
  border-color: rgba(184, 134, 11, 0.4);
  color: var(--ink);
  animation-delay: -2s;
}
@keyframes float { 50% { transform: translateY(-6px); } }

/* ESCENA 2: ESTRUCTURA DEL ANTEPROYECTO (5 AVANCES EN CADENA ANIMADA) */
.journey-five {
  display: grid;
  grid-template-columns: repeat(5, 1fr);
  gap: 12px;
  margin-top: 18px;
  position: relative;
}
.journey-five:before {
  content: "";
  position: absolute;
  top: 34px;
  left: 8%;
  right: 8%;
  height: 2px;
  background: rgba(158, 27, 36, 0.14);
}
.journey-five:after {
  content: "";
  position: absolute;
  top: 34px;
  left: 8%;
  width: 84%;
  height: 2px;
  background: linear-gradient(90deg, var(--crimson), var(--gold-bright), var(--navy));
  transform-origin: left;
  animation: flowLine 5.5s var(--ease) infinite;
}
@keyframes flowLine {
  0% { transform: scaleX(0); opacity: 0; }
  20%, 75% { transform: scaleX(1); opacity: 1; }
  100% { transform: scaleX(1); opacity: 0; }
}
.stage-card {
  padding: 16px 14px;
  text-align: center;
  position: relative;
}
.stage-num {
  width: 54px;
  height: 54px;
  border-radius: 50%;
  display: grid;
  place-items: center;
  margin: 0 auto 12px;
  background: #ffffff;
  border: 2px solid var(--crimson);
  color: var(--crimson);
  font-size: 18px;
  font-weight: 900;
  box-shadow: 0 0 0 6px var(--bg), 0 8px 20px rgba(158, 27, 36, 0.12);
  position: relative;
  z-index: 2;
}
.stage-card:nth-child(2) .stage-num { border-color: var(--gold); color: var(--gold); }
.stage-card:nth-child(3) .stage-num { border-color: var(--navy); color: var(--navy); }
.stage-card:nth-child(4) .stage-num { border-color: var(--teal); color: var(--teal); }
.stage-card:nth-child(5) .stage-num { border-color: var(--crimson-dark); color: var(--crimson-dark); }
.stage-card p { font-size: 12px; line-height: 1.45; }
.stage-card small {
  display: inline-block;
  margin-top: 10px;
  padding: 3px 9px;
  border-radius: 999px;
  background: var(--crimson-soft);
  color: var(--crimson);
  font-weight: 800;
  font-size: 9px;
  letter-spacing: .12em;
  text-transform: uppercase;
}
.pillars-strip {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 12px;
  margin-top: 14px;
}
.pillar-mini {
  padding: 13px 16px;
  display: flex;
  align-items: center;
  gap: 13px;
}
.icon-box {
  width: 38px;
  height: 38px;
  flex: 0 0 auto;
  border-radius: 10px;
  background: var(--crimson-soft);
  color: var(--crimson);
  display: grid;
  place-items: center;
}
.icon-box svg { width: 20px; height: 20px; }
.icon-box.gold-box { background: var(--gold-soft); color: var(--gold); }
.icon-box.navy-box { background: var(--navy-soft); color: var(--navy); }
.icon-box.teal-box { background: var(--teal-soft); color: var(--teal); }

/* ESCENA 3: PLANTEAMIENTO DEL PROBLEMA */
.problem-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 14px;
  margin-top: 14px;
}
.problem-card {
  padding: 18px 20px;
  position: relative;
  overflow: hidden;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  min-height: 175px;
}
.problem-card .qnum {
  font-size: 56px;
  font-weight: 900;
  line-height: 1;
  color: rgba(158, 27, 36, 0.07);
  position: absolute;
  right: 14px;
  top: 8px;
}
.problem-card p { font-size: 12.5px; }
.research-question-box {
  margin-top: 14px;
  padding: 16px 22px;
  border-left: 4px solid var(--crimson);
  background: linear-gradient(90deg, rgba(158, 27, 36, 0.06), rgba(255, 255, 255, 0.92));
  border-radius: 0 14px 14px 0;
  box-shadow: var(--shadow);
  display: grid;
  grid-template-columns: auto 1fr;
  gap: 16px;
  align-items: center;
}
.rq-text {
  font-size: 14px;
  line-height: 1.5;
  color: var(--ink);
  font-weight: 600;
}

/* ESCENA 4: OBJETIVOS Y JUSTIFICACIÓN */
.obj-just-grid {
  display: grid;
  grid-template-columns: 1.15fr .85fr;
  gap: 18px;
}
.og-card {
  padding: 16px 20px;
  margin-bottom: 12px;
  background: linear-gradient(135deg, rgba(158, 27, 36, 0.07), rgba(255, 255, 255, 0.95));
}
.og-card p {
  font-size: 13.5px;
  color: var(--ink);
  font-weight: 600;
  line-height: 1.48;
}
.oe-chain {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 10px;
}
.oe-item {
  padding: 13px 15px;
  position: relative;
}
.oe-id {
  font-size: 10px;
  font-weight: 900;
  letter-spacing: .14em;
  color: var(--crimson);
  text-transform: uppercase;
  display: block;
  margin-bottom: 4px;
}
.oe-item p { font-size: 12px; line-height: 1.42; color: var(--muted); }
.just-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 10px;
}
.just-card {
  padding: 15px 16px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}
.just-card p { font-size: 12px; line-height: 1.45; }

/* ESCENA 5: MARCO TEÓRICO, CONCEPTUAL Y NORMATIVO */
.theory-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 14px;
}
.theory-card {
  padding: 16px 18px;
}
.formula-pill {
  display: inline-block;
  padding: 5px 10px;
  border-radius: 8px;
  background: var(--crimson-soft);
  color: var(--crimson-dark);
  font-family: "SFMono-Regular", Consolas, monospace;
  font-size: 12px;
  font-weight: 700;
  margin: 6px 0 10px;
}
.theory-card p { font-size: 12px; line-height: 1.48; }
.context-norm-strip {
  display: grid;
  grid-template-columns: 1fr 1fr 1fr;
  gap: 12px;
  margin-top: 12px;
}
.cn-box {
  padding: 12px 15px;
}
.cn-box p { font-size: 11.5px; line-height: 1.42; }

/* ESCENA 6: METODOLOGÍA Y CRONOGRAMA ANIMADO */
.phase-flow {
  display: grid;
  grid-template-columns: repeat(5, 1fr);
  gap: 10px;
  margin-top: 10px;
  position: relative;
}
.phase-flow:before {
  content: "";
  position: absolute;
  left: 4%;
  right: 4%;
  top: 14px;
  height: 2px;
  background: rgba(158, 27, 36, 0.14);
}
.phase-flow:after {
  content: "";
  position: absolute;
  left: 4%;
  top: 14px;
  height: 2px;
  width: 92%;
  background: linear-gradient(90deg, var(--crimson), var(--gold-bright));
  transform-origin: left;
  animation: flowLine 5s var(--ease) infinite;
}
.phase {
  position: relative;
  padding-top: 32px;
}
.phase:before {
  content: "";
  position: absolute;
  top: 8px;
  left: 16px;
  width: 12px;
  height: 12px;
  border: 2.5px solid var(--crimson);
  background: #ffffff;
  border-radius: 50%;
  box-shadow: 0 0 10px rgba(158, 27, 36, 0.25);
  z-index: 2;
}
.phase:nth-child(n+4):before { border-color: var(--gold); }
.phase-card {
  padding: 13px 14px;
  min-height: 142px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}
.phase-card .phase-id {
  font-size: 10px;
  font-weight: 800;
  color: var(--crimson);
  letter-spacing: .14em;
}
.phase-card h3 { font-size: 15px; margin: 4px 0; }
.phase-card p { font-size: 11.5px; line-height: 1.4; }
.phase-card .product {
  display: block;
  color: var(--navy);
  font-weight: 700;
  font-size: 10.5px;
  margin-top: 8px;
  padding-top: 6px;
  border-top: 1px dashed var(--line);
}
.gantt-panel {
  margin-top: 12px;
  padding: 13px 18px;
  display: grid;
  grid-template-columns: 1.25fr .75fr;
  gap: 18px;
  align-items: center;
}
.gantt-rows {
  display: grid;
  gap: 6px;
}
.gantt-row {
  display: grid;
  grid-template-columns: 170px repeat(6, 1fr);
  align-items: center;
  gap: 6px;
  font-size: 11px;
}
.gantt-row strong {
  font-size: 11px;
  color: var(--ink);
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}
.gantt-cell {
  height: 14px;
  border-radius: 4px;
  background: rgba(24, 32, 44, 0.05);
  overflow: hidden;
  position: relative;
}
.gantt-cell.on:after {
  content: "";
  position: absolute;
  inset: 0;
  background: linear-gradient(90deg, var(--crimson), var(--gold-bright));
  border-radius: 4px;
  transform-origin: left;
  animation: growBar 1.1s var(--ease) forwards;
}
@keyframes growBar { from { transform: scaleX(0); } to { transform: scaleX(1); } }

/* ESCENA 7: ANÁLISIS — ACTORES Y REQUERIMIENTOS */
.analysis-grid {
  display: grid;
  grid-template-columns: .82fr 1.18fr;
  gap: 16px;
}
.actors-panel { padding: 16px 18px; }
.actor-row {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 9px 0;
  border-bottom: 1px solid var(--line);
}
.actor-row:last-child { border: 0; padding-bottom: 0; }
.actor-row strong { font-size: 13px; display: block; color: var(--ink); }
.actor-row small { font-size: 11.5px; color: var(--muted); }
.rules-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 10px;
}
.rule-card {
  padding: 14px 16px;
}
.rule-id {
  font-size: 10px;
  font-weight: 800;
  letter-spacing: .12em;
  color: var(--crimson);
}
.rule-card h3 { font-size: 15px; margin: 5px 0; }
.rule-card p { font-size: 11.8px; line-height: 1.42; }
.rnf-strip {
  grid-column: 1 / -1;
  padding: 12px 16px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 8px;
}

/* ESCENA 8: CICLO INTERACTIVO Y CASOS DE USO */
.cycle-layout {
  display: grid;
  grid-template-columns: 1fr 290px;
  gap: 16px;
  align-items: stretch;
}
.cycle-stage {
  padding: 20px 22px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}
.cycle-track {
  display: grid;
  grid-template-columns: repeat(5, 1fr);
  position: relative;
  margin: 22px 0 18px;
}
.cycle-track:before {
  content: "";
  position: absolute;
  left: 10%;
  right: 10%;
  top: 25px;
  height: 2px;
  background: var(--line);
}
.cycle-node {
  text-align: center;
  position: relative;
  opacity: .42;
  transition: opacity .35s, transform .35s;
  cursor: pointer;
}
.cycle-node.active, .cycle-node.done { opacity: 1; }
.cycle-node.active { transform: translateY(-4px); }
.cycle-dot {
  width: 50px;
  height: 50px;
  margin: 0 auto 10px;
  border-radius: 50%;
  border: 2px solid var(--line);
  background: #ffffff;
  color: var(--muted);
  display: grid;
  place-items: center;
  position: relative;
  z-index: 1;
  transition: .35s;
}
.cycle-dot svg { width: 22px; height: 22px; }
.cycle-node.active .cycle-dot {
  border-color: var(--crimson);
  color: var(--crimson);
  box-shadow: 0 0 24px rgba(158, 27, 36, 0.22);
}
.cycle-node.done .cycle-dot {
  border-color: var(--gold);
  background: var(--gold-soft);
  color: var(--gold);
}
.cycle-node strong { font-size: 12px; display: block; color: var(--ink); }
.cycle-node small { font-size: 10px; color: var(--muted); display: block; margin-top: 3px; }
.cycle-caption {
  padding-top: 12px;
  border-top: 1px solid var(--line);
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 14px;
}
.cycle-message { font-size: 12.5px; color: var(--muted); min-height: 38px; }
.cycle-message strong { color: var(--crimson); display: block; font-size: 15px; margin-bottom: 2px; }
.cycle-side {
  padding: 18px 20px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}
.cycle-state {
  font-size: 24px;
  font-weight: 800;
  letter-spacing: -.03em;
  margin-top: 4px;
  color: var(--crimson);
}
.mini-ledger {
  border-top: 1px solid var(--line);
  padding-top: 12px;
  margin-top: 12px;
  font-size: 11.5px;
  color: var(--muted);
  line-height: 1.9;
}
.mini-ledger span { color: var(--ink); font-weight: 700; float: right; }
.uc-strip {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 10px;
  margin-top: 12px;
}
.uc-mini {
  padding: 10px 13px;
}
.uc-mini strong { font-size: 12px; color: var(--crimson-dark); display: block; }
.uc-mini p { font-size: 11px; line-height: 1.38; margin-top: 2px; }

/* ESCENA 9: DOS AUTÓMATAS FINITOS COORDINADOS + SIMULADOR */
.automata-grid {
  display: grid;
  grid-template-columns: 1.08fr .92fr;
  gap: 16px;
}
.machine-card {
  padding: 16px 18px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}
.machine-top {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  gap: 12px;
}
.machine-top h3 { font-size: 17px; margin: 0; }
.machine-top p { font-size: 11.5px; margin-top: 2px; }
.automaton-svg {
  width: 100%;
  height: 215px;
  margin: 6px 0;
}
.automaton-svg .edge {
  fill: none;
  stroke: rgba(24, 32, 44, 0.25);
  stroke-width: 1.6;
  marker-end: url(#arrow);
}
.automaton-svg .edge.safe { stroke: rgba(158, 27, 36, 0.65); }
.automaton-svg .edge.alert { stroke: rgba(184, 134, 11, 0.7); }
.automaton-svg .node circle {
  fill: #ffffff;
  stroke: #64748b;
  stroke-width: 1.8;
  transition: all .3s;
}
.automaton-svg .node text {
  fill: var(--ink);
  font-size: 10px;
  font-weight: 700;
  text-anchor: middle;
}
.automaton-svg .node.start circle {
  stroke: var(--crimson);
  fill: rgba(158, 27, 36, 0.08);
}
.automaton-svg .node.review circle {
  stroke: var(--gold);
  fill: rgba(184, 134, 11, 0.08);
}
.automaton-svg .node.active-sim circle {
  stroke: var(--crimson);
  stroke-width: 3;
  fill: #fef3c7;
  filter: drop-shadow(0 0 10px rgba(158, 27, 36, 0.45));
}
.automaton-svg .edge-text {
  font-size: 8.5px;
  fill: var(--muted);
  font-weight: 600;
  text-anchor: middle;
}
.token {
  fill: var(--crimson);
  filter: drop-shadow(0 0 6px var(--crimson));
}
.token.gold-token {
  fill: var(--gold-bright);
  filter: drop-shadow(0 0 6px var(--gold-bright));
}
.sim-bar {
  display: flex;
  flex-wrap: wrap;
  gap: 5px;
  padding-top: 8px;
  border-top: 1px solid var(--line);
}
.sim-btn {
  border: 1px solid var(--line-crimson);
  background: #ffffff;
  color: var(--crimson-dark);
  border-radius: 6px;
  padding: 4px 8px;
  font-size: 10px;
  font-weight: 700;
  cursor: pointer;
  transition: all .18s;
}
.sim-btn:hover {
  background: var(--crimson);
  color: #ffffff;
}
.sim-status {
  font-size: 11px;
  font-family: "SFMono-Regular", Consolas, monospace;
  color: var(--ink);
  background: rgba(24, 32, 44, 0.04);
  padding: 5px 9px;
  border-radius: 6px;
  margin-top: 6px;
}

/* ESCENA 10: ARQUITECTURA + VISIÓN ARTIFICIAL */
.arch-vision-grid {
  display: grid;
  grid-template-columns: 1.18fr .82fr;
  gap: 16px;
}
.arch-card {
  padding: 16px 18px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}
.arch-svg { width: 100%; height: 270px; }
.arch-svg .box {
  fill: #ffffff;
  stroke: rgba(24, 32, 44, 0.22);
  stroke-width: 1.5;
}
.arch-svg .box.engine {
  stroke: var(--crimson);
  stroke-width: 2;
  fill: rgba(158, 27, 36, 0.05);
}
.arch-svg .box-title {
  fill: var(--ink);
  font-size: 12px;
  font-weight: 800;
  text-anchor: middle;
}
.arch-svg .box-sub {
  fill: var(--muted);
  font-size: 9px;
  text-anchor: middle;
}
.arch-svg .wire {
  fill: none;
  stroke: rgba(24, 32, 44, 0.28);
  stroke-width: 1.5;
  marker-end: url(#arrow);
}
.arch-svg .wire.vision { stroke: rgba(184, 134, 11, 0.75); }
.arch-svg .packet {
  fill: var(--crimson);
  filter: drop-shadow(0 0 5px var(--crimson));
}
.arch-svg .packet.gold-pkt {
  fill: var(--gold-bright);
  filter: drop-shadow(0 0 5px var(--gold-bright));
}

.vision-card {
  padding: 16px 18px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}
.camera-mini {
  position: relative;
  height: 135px;
  border-radius: 12px;
  background: radial-gradient(circle at 50% 45%, #233042, #0d131c 75%);
  overflow: hidden;
  border: 1px solid rgba(24, 32, 44, 0.2);
}
.camera-top {
  position: absolute;
  top: 8px;
  left: 12px;
  right: 12px;
  display: flex;
  justify-content: space-between;
  font-size: 9px;
  letter-spacing: .12em;
  color: #cbd5e1;
}
.rec-dot {
  color: #f87171;
  font-weight: 700;
}
.rec-dot:before {
  content: "";
  display: inline-block;
  width: 6px;
  height: 6px;
  border-radius: 50%;
  background: #ef4444;
  margin-right: 5px;
  animation: blink 1.2s infinite;
}
@keyframes blink { 50% { opacity: .2; } }
.roi-box {
  position: absolute;
  inset: 24px 28%;
  border: 1px solid var(--gold-bright);
  border-radius: 6px;
  display: grid;
  place-items: center;
}
.roi-box .hammer {
  width: 54px;
  height: 54px;
  color: var(--gold-bright);
}
.camera-scan {
  position: absolute;
  left: 0;
  right: 0;
  height: 1.5px;
  background: var(--crimson);
  box-shadow: 0 0 10px var(--crimson);
  animation: scanCamera 2.8s ease-in-out infinite;
}
@keyframes scanCamera { 0%, 100% { top: 8%; } 50% { top: 92%; } }
.gate-list {
  display: grid;
  gap: 6px;
  margin-top: 8px;
}
.gate-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 5px 0;
  border-bottom: 1px solid var(--line);
  font-size: 11.5px;
}
.gate-item:last-child { border: 0; }
.gate-val {
  font-family: "SFMono-Regular", Consolas, monospace;
  font-weight: 800;
  color: var(--crimson);
}

/* ESCENA 11: DATOS E INTERFACES */
.data-ui-grid {
  display: grid;
  grid-template-columns: .95fr 1.05fr;
  gap: 16px;
}
.schema-stack {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 8px;
}
.table-card {
  padding: 11px 13px;
  position: relative;
}
.table-card h3 {
  font: 800 13px "SFMono-Regular", Consolas, monospace;
  color: var(--crimson);
  margin: 0 0 4px;
}
.table-card p { font-size: 11px; line-height: 1.38; }
.table-card .key {
  position: absolute;
  right: 10px;
  top: 10px;
  font-size: 8.5px;
  font-weight: 700;
  color: var(--muted);
}
.invariant-box {
  margin-top: 8px;
  padding: 10px 12px;
  background: var(--crimson-soft);
  border-left: 3px solid var(--crimson);
  font: 600 10.5px/1.45 "SFMono-Regular", Consolas, monospace;
  color: var(--crimson-dark);
  border-radius: 0 8px 8px 0;
}
.ui-preview-card {
  padding: 16px 18px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}
.ui-tabs {
  display: flex;
  gap: 6px;
  margin-bottom: 10px;
}
.ui-tab {
  border: 1px solid var(--line);
  background: #ffffff;
  color: var(--muted);
  border-radius: 8px;
  padding: 5px 11px;
  font-size: 11px;
  font-weight: 700;
  cursor: pointer;
}
.ui-tab.active {
  background: var(--crimson);
  color: #ffffff;
  border-color: var(--crimson);
}
.wireframe-stage {
  border: 1px solid var(--line);
  border-radius: 12px;
  background: #ffffff;
  padding: 14px;
  min-height: 195px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}
.wf-bar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding-bottom: 8px;
  border-bottom: 1px solid var(--line);
  font-size: 11px;
  font-weight: 800;
  color: var(--crimson-dark);
}
.wf-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 8px;
  margin: 10px 0;
}
.wf-box {
  padding: 8px 10px;
  border-radius: 8px;
  background: #f8fafc;
  border: 1px solid var(--line);
  font-size: 11px;
}

/* ESCENA 12: CIERRE, EVIDENCIA Y DEFENSA DE JURADO */
.final-grid {
  display: grid;
  grid-template-columns: .9fr 1.1fr;
  gap: 18px;
  align-items: stretch;
}
.evidence-summary {
  padding: 18px 20px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}
.defense-panel {
  padding: 18px 20px;
}
.qa-item {
  border: 1px solid var(--line);
  border-radius: 10px;
  padding: 10px 13px;
  margin-bottom: 8px;
  background: #ffffff;
  cursor: pointer;
  transition: border-color .2s, box-shadow .2s;
}
.qa-item:last-child { margin-bottom: 0; }
.qa-item:hover {
  border-color: var(--crimson);
  box-shadow: 0 4px 14px rgba(158, 27, 36, 0.08);
}
.qa-q {
  font-size: 12.5px;
  font-weight: 800;
  color: var(--crimson-dark);
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 8px;
}
.qa-a {
  display: none;
  margin-top: 6px;
  padding-top: 6px;
  border-top: 1px dashed var(--line);
  font-size: 11.8px;
  line-height: 1.45;
  color: var(--muted);
}
.qa-item.open .qa-a { display: block; }

/* Flechas laterales discretas y controles */
.nav-arrow {
  position: fixed;
  z-index: 25;
  top: 50%;
  transform: translateY(-50%);
  width: 42px;
  height: 42px;
  border-radius: 50%;
  border: 1px solid var(--line-crimson);
  background: rgba(255, 255, 255, 0.88);
  color: var(--crimson);
  cursor: pointer;
  display: grid;
  place-items: center;
  backdrop-filter: blur(8px);
  box-shadow: 0 6px 18px rgba(24, 32, 44, 0.08);
  transition: .22s;
}
.nav-arrow:hover {
  background: var(--crimson);
  color: #ffffff;
  transform: translateY(-50%) scale(1.07);
}
.nav-arrow.prev { left: 14px; }
.nav-arrow.next { right: 14px; }
.nav-arrow:disabled { opacity: .22; pointer-events: none; }

.quick-actions {
  position: fixed;
  z-index: 25;
  left: 4.5vw;
  bottom: 18px;
  display: flex;
  gap: 8px;
}
.action-pill {
  border: 1px solid var(--line);
  background: rgba(255, 255, 255, 0.9);
  color: var(--ink);
  border-radius: 999px;
  padding: 5px 12px;
  font-size: 10.5px;
  font-weight: 700;
  letter-spacing: .08em;
  text-transform: uppercase;
  cursor: pointer;
  backdrop-filter: blur(8px);
  transition: all .2s;
}
.action-pill:hover {
  border-color: var(--crimson);
  color: var(--crimson);
}

/* Modal de Índice y Rúbrica Oficial */
.overlay {
  position: fixed;
  z-index: 50;
  inset: 0;
  background: rgba(24, 32, 44, 0.72);
  backdrop-filter: blur(14px);
  padding: 4vw 5vw;
  overflow: auto;
}
.overlay[hidden] { display: none; }
.overlay-box {
  max-width: 1220px;
  margin: auto;
  background: #ffffff;
  border-radius: 20px;
  padding: 26px 30px;
  border-top: 4px solid var(--crimson);
  box-shadow: 0 24px 60px rgba(0, 0, 0, 0.25);
}
.overlay-head {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 18px;
  padding-bottom: 12px;
  border-bottom: 1px solid var(--line);
}
.close-btn {
  border: 1px solid var(--line);
  background: #f8fafc;
  color: var(--ink);
  width: 36px;
  height: 36px;
  border-radius: 50%;
  cursor: pointer;
  font-weight: 800;
}
.overview-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 10px;
}
.overview-item {
  text-align: left;
  border: 1px solid var(--line);
  border-top: 2px solid var(--crimson);
  background: #faf8f5;
  color: var(--ink);
  border-radius: 12px;
  padding: 13px 15px;
  cursor: pointer;
  transition: .2s;
}
.overview-item:hover, .overview-item.current {
  border-color: var(--crimson);
  background: #ffffff;
  transform: translateY(-2px);
  box-shadow: var(--shadow);
}
.overview-item span {
  font: 800 10px "SFMono-Regular", Consolas, monospace;
  color: var(--crimson);
  text-transform: uppercase;
}
.overview-item strong {
  display: block;
  font-size: 13px;
  margin-top: 6px;
}
.overview-item small {
  display: block;
  color: var(--muted);
  font-size: 10.5px;
  margin-top: 4px;
}

@media (max-width: 980px) {
  .cover-grid, .obj-just-grid, .theory-grid, .analysis-grid, .cycle-layout, .automata-grid, .arch-vision-grid, .data-ui-grid, .final-grid {
    grid-template-columns: 1fr;
  }
  .journey-five, .phase-flow { grid-template-columns: 1fr 1fr; }
  .slide { overflow-y: auto; align-items: flex-start; }
}
</style>
</head>
<body>

<!-- Definición de iconos vectoriales limpios (Cero emojis) -->
<svg width="0" height="0" aria-hidden="true" style="position:absolute">
  <defs>
    <marker id="arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse">
      <path d="M0 0L10 5L0 10Z" fill="#9e1b24"/>
    </marker>
    <symbol id="i-hammer" viewBox="0 0 64 64">
      <path d="M13 12h29l8 8-7 8-8-7-5 5 23 25-8 8-23-27-5 5-9-10 10-10 5 5 5-5-10-5Z" fill="none" stroke="currentColor" stroke-width="3" stroke-linejoin="round"/>
    </symbol>
    <symbol id="i-user" viewBox="0 0 24 24">
      <circle cx="12" cy="8" r="4" fill="none" stroke="currentColor" stroke-width="1.8"/>
      <path d="M4 21c.6-5 3.2-7 8-7s7.4 2 8 7" fill="none" stroke="currentColor" stroke-width="1.8"/>
    </symbol>
    <symbol id="i-eye" viewBox="0 0 24 24">
      <path d="M2 12s3.5-6 10-6 10 6 10 6-3.5 6-10 6S2 12 2 12Z" fill="none" stroke="currentColor" stroke-width="1.8"/>
      <circle cx="12" cy="12" r="3" fill="none" stroke="currentColor" stroke-width="1.8"/>
    </symbol>
    <symbol id="i-shield" viewBox="0 0 24 24">
      <path d="M12 2 20 5v6c0 5-3 8-8 11-5-3-8-6-8-11V5l8-3Z" fill="none" stroke="currentColor" stroke-width="1.8"/>
      <path d="m8 12 3 3 5-6" fill="none" stroke="currentColor" stroke-width="1.8"/>
    </symbol>
    <symbol id="i-box" viewBox="0 0 24 24">
      <path d="m3 7 9-5 9 5v10l-9 5-9-5V7Z" fill="none" stroke="currentColor" stroke-width="1.8"/>
      <path d="m3 7 9 5 9-5M12 12v10" fill="none" stroke="currentColor" stroke-width="1.8"/>
    </symbol>
    <symbol id="i-camera" viewBox="0 0 24 24">
      <path d="M3 7h4l2-3h6l2 3h4v13H3V7Z" fill="none" stroke="currentColor" stroke-width="1.8"/>
      <circle cx="12" cy="13" r="4" fill="none" stroke="currentColor" stroke-width="1.8"/>
    </symbol>
    <symbol id="i-db" viewBox="0 0 24 24">
      <ellipse cx="12" cy="5" rx="9" ry="3" fill="none" stroke="currentColor" stroke-width="1.8"/>
      <path d="M3 5v7c0 1.7 4 3 9 3s9-1.3 9-3V5M3 12v7c0 1.7 4 3 9 3s9-1.3 9-3v-7" fill="none" stroke="currentColor" stroke-width="1.8"/>
    </symbol>
    <symbol id="i-check" viewBox="0 0 24 24">
      <circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="1.8"/>
      <path d="m7 12 3 3 7-7" fill="none" stroke="currentColor" stroke-width="1.8"/>
    </symbol>
    <symbol id="i-cpu" viewBox="0 0 24 24">
      <rect x="5" y="5" width="14" height="14" rx="2" fill="none" stroke="currentColor" stroke-width="1.8"/>
      <path d="M9 1v4m6-4v4M9 19v4m6-4v4M1 9h4m-4 6h4m14-6h4m-4 6h4" stroke="currentColor" stroke-width="1.8"/>
      <rect x="9" y="9" width="6" height="6" fill="none" stroke="currentColor" stroke-width="1.8"/>
    </symbol>
    <symbol id="i-layers" viewBox="0 0 24 24">
      <path d="m12 2 10 5-10 5L2 7l10-5Zm10 10-10 5-10-5m20 5-10 5-10-5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/>
    </symbol>
    <symbol id="i-monitor" viewBox="0 0 24 24">
      <rect x="2" y="3" width="20" height="14" rx="2" fill="none" stroke="currentColor" stroke-width="1.8"/>
      <path d="M8 22h8m-4-5v5" stroke="currentColor" stroke-width="1.8"/>
    </symbol>
  </defs>
</svg>

<!-- Fondos de la plantilla original Universidad de Pamplona -->
<div class="template-bg cover" id="bgCover"></div>
<div class="template-bg content" id="bgContent"></div>
<canvas id="ambient" aria-hidden="true"></canvas>

<div class="progress-top"><div class="progress-fill" id="progressFill"></div></div>

<header class="topbar">
  <div class="brand-pill"><span class="brand-dot"></span>Universidad de Pamplona</div>
  <div class="section-pill" id="sectionName">Apertura · Avances 1 al 5</div>
</header>

<main class="deck" id="deck">

  <!-- ESCENA 1: PORTADA INSTITUCIONAL + MAQUETA 3D ANIMADA -->
  <section class="slide active" data-bg="cover" data-section="Apertura · Portada" data-title="Sistema de préstamo de herramientas con autómatas y visión artificial" data-rubric="Estructura del anteproyecto y Presentación">
    <div class="slide-inner cover-grid">
      <div>
        <div class="chapter reveal" style="--i:0">Sustentación Proyecto de Aula · Corte II 2026-2</div>
        <h1 class="cover-title reveal" style="--i:1">
          <span class="thin">Sistema de préstamo de herramientas con</span>
          Autómatas Finitos y Visión Artificial
        </h1>
        <p class="lead reveal" style="--i:2">
          Modelo determinista de inventario y operación física con <strong class="accent">verificación visual YOLO11n-cls</strong>, trazabilidad en SQLite e inspección humana obligatoria.
        </p>
        <div class="cover-sub reveal" style="--i:3">
          <span class="tag">01 · Formulación</span>
          <span class="tag gold-tag">02 · Marco Teórico</span>
          <span class="tag navy-tag">03 · Metodología</span>
          <span class="tag">04 · Análisis</span>
          <span class="tag gold-tag">05 · Diseño</span>
        </div>
        <div class="cover-foot reveal" style="--i:4">
          <button class="primary-btn" id="startBtn">Iniciar sustentación <span>→</span></button>
          <div class="author-block">
            <strong>Juan Diego Torres Molina</strong>
            Ingeniería de Sistemas · Teoría de Autómatas
          </div>
        </div>
      </div>

      <div class="hero-machine reveal" style="--i:2">
        <div class="orbit"></div>
        <div class="orbit two"></div>
        <div class="locker">
          <div class="locker-back"></div>
          <div class="locker-inner">
            <svg class="hammer"><use href="#i-hammer"/></svg>
            <div class="scan"></div>
          </div>
          <div class="locker-door"></div>
        </div>
        <div class="machine-label">AFD · Decisión determinista</div>
        <div class="machine-label two">SQLite · Trazabilidad única</div>
      </div>
    </div>
  </section>

  <!-- ESCENA 2: ESTRUCTURA DEL ANTEPROYECTO Y RESUMEN -->
  <section class="slide" data-bg="content" data-section="Criterio 01 · Estructura" data-title="Estructura del anteproyecto y coherencia organizacional" data-rubric="Estructura del anteproyecto">
    <div class="slide-inner">
      <div class="slide-head">
        <div>
          <div class="chapter reveal" style="--i:0"><span class="num">01</span> Estructura del Anteproyecto</div>
          <h2 class="reveal" style="--i:1">Cinco avances conectados en una <span class="accent">única línea de diseño.</span></h2>
        </div>
        <span class="tag reveal" style="--i:2">Cobertura íntegra Avance 1 a Avance 5</span>
      </div>

      <div class="journey-five">
        <article class="stage-card glass reveal" style="--i:2">
          <div class="stage-num">01</div>
          <h3>Formulación</h3>
          <p>Problema de control en laboratorio, pregunta de investigación, justificación y objetivos.</p>
          <small>Avance 1</small>
        </article>
        <article class="stage-card glass gold-top reveal" style="--i:3">
          <div class="stage-num">02</div>
          <h3>Fundamentación</h3>
          <p>Teoría de AFD, lenguajes regulares, transductores, visión YOLO11 y marco normativo.</p>
          <small>Avance 2</small>
        </article>
        <article class="stage-card glass navy-top reveal" style="--i:4">
          <div class="stage-num">03</div>
          <h3>Metodología</h3>
          <p>Investigación aplicada e iterativa en cinco fases con productos, pruebas y cronograma.</p>
          <small>Avance 3</small>
        </article>
        <article class="stage-card glass teal-top reveal" style="--i:5">
          <div class="stage-num">04</div>
          <h3>Análisis</h3>
          <p>Actores, frontera del sistema, requisitos RF01–RF10, RNF01–RNF07 y casos de uso.</p>
          <small>Avance 4</small>
        </article>
        <article class="stage-card glass reveal" style="--i:6">
          <div class="stage-num">05</div>
          <h3>Diseño</h3>
          <p>Arquitectura en 3 capas, dos máquinas de estados, modelo relacional SQLite e interfaces.</p>
          <small>Avance 5</small>
        </article>
      </div>

      <div class="pillars-strip">
        <div class="pillar-mini glass reveal" style="--i:7">
          <div class="icon-box"><svg><use href="#i-cpu"/></svg></div>
          <div>
            <h3>Resumen ejecutivo</h3>
            <p>Dos autómatas coordinan inventario y operación física; la cámara verifica la herramienta antes de autorizar cada transición.</p>
          </div>
        </div>
        <div class="pillar-mini glass gold-top reveal" style="--i:8">
          <div class="icon-box gold-box"><svg><use href="#i-eye"/></svg></div>
          <div>
            <h3>Alcance controlado</h3>
            <p>Acotado deliberadamente a una unidad de martillo con puerta y sensores simulados, portal web local y monitor en tablet.</p>
          </div>
        </div>
        <div class="pillar-mini glass navy-top reveal" style="--i:9">
          <div class="icon-box navy-box"><svg><use href="#i-db"/></svg></div>
          <div>
            <h3>Palabras clave</h3>
            <p>Autómatas finitos · Lenguajes regulares · Visión artificial · YOLO11n-cls · Trazabilidad SQLite.</p>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- ESCENA 3: AVANCE 1 — CLARIDAD DEL PROBLEMA -->
  <section class="slide" data-bg="content" data-section="Avance 01 · El Problema" data-title="Planteamiento del problema y pregunta de investigación" data-rubric="Claridad del problema">
    <div class="slide-inner">
      <div class="watermark">?</div>
      <div class="slide-head">
        <div>
          <div class="chapter reveal" style="--i:0"><span class="num">02</span> Avance 1 · Planteamiento del Problema</div>
          <h2 class="reveal" style="--i:1">Prestar es sencillo.<br><span class="accent">Garantizar custodia y retorno</span> es el problema.</h2>
        </div>
        <span class="tag reveal" style="--i:2">Claridad y pertinencia del problema</span>
      </div>

      <div class="problem-grid">
        <article class="problem-card glass reveal" style="--i:2">
          <span class="qnum">01</span>
          <div class="icon-box"><svg><use href="#i-box"/></svg></div>
          <div>
            <h3>Préstamos simultáneos</h3>
            <p>En el control manual tradicional (planillas o memoria) no existe bloqueo lógico que impida asignar dos veces la misma unidad ni certeza de disponibilidad en tiempo real.</p>
          </div>
        </article>
        <article class="problem-card glass gold-top reveal" style="--i:3">
          <span class="qnum">02</span>
          <div class="icon-box gold-box"><svg><use href="#i-user"/></svg></div>
          <div>
            <h3>Responsabilidad difusa</h3>
            <p>Sin un registro transaccional acoplado al retiro físico, resulta imposible reconstruir con certeza quién retiró una herramienta, en qué instante y bajo qué autorización.</p>
          </div>
        </article>
        <article class="problem-card glass navy-top reveal" style="--i:4">
          <span class="qnum">03</span>
          <div class="icon-box navy-box"><svg><use href="#i-shield"/></svg></div>
          <div>
            <h3>Devoluciones sin verificar</h3>
            <p>Cerrar el compartimiento no prueba que la herramienta haya sido devuelta ni que esté íntegra; requiere evidencia visual posterior al cierre e inspección humana.</p>
          </div>
        </article>
      </div>

      <div class="research-question-box reveal" style="--i:5">
        <span class="eyebrow">Pregunta de<br>Investigación</span>
        <div class="rq-text">
          ¿Cómo garantizar que cada préstamo y devolución de una herramienta en un laboratorio sea autorizado, único y verificado visualmente, mediante un modelo de control determinista (autómatas finitos) combinado con visión artificial en tiempo real, antes de invertir en el mobiliario físico?
        </div>
      </div>
    </div>
  </section>

  <!-- ESCENA 4: AVANCE 1 — OBJETIVOS Y JUSTIFICACIÓN -->
  <section class="slide" data-bg="content" data-section="Avance 01 · Objetivos y Justificación" data-title="Objetivos y justificación en cuatro dimensiones" data-rubric="Objetivos y Claridad">
    <div class="slide-inner">
      <div class="slide-head">
        <div>
          <div class="chapter reveal" style="--i:0"><span class="num">03</span> Avance 1 · Objetivos y Justificación</div>
          <h2 class="reveal" style="--i:1">Metas verificables y <span class="accent">justificación multidimensional.</span></h2>
        </div>
        <span class="tag gold-tag reveal" style="--i:2">Coherencia Problema → Objetivos</span>
      </div>

      <div class="obj-just-grid">
        <div>
          <article class="og-card glass reveal" style="--i:2">
            <span class="eyebrow">Objetivo General</span>
            <p>Diseñar e implementar un prototipo de sistema de préstamo de herramientas basado en autómatas finitos y visión artificial, que autorice, registre y verifique cada retiro y devolución en un laboratorio, garantizando un control confiable del inventario.</p>
          </article>
          <div class="oe-chain">
            <article class="oe-item glass reveal" style="--i:3">
              <span class="oe-id">OE 01 · Modelado Formal</span>
              <h3>Autómatas y trazas</h3>
              <p>Modelar el inventario y la operación física como AFD con reconocedor formal de trazas regulares válidas.</p>
            </article>
            <article class="oe-item glass gold-top reveal" style="--i:4">
              <span class="oe-id">OE 02 · Software y Datos</span>
              <h3>Controlador y SQLite</h3>
              <p>Implementar el motor de reglas, la persistencia transaccional en SQLite y el portal web con monitor sincronizado.</p>
            </article>
            <article class="oe-item glass navy-top reveal" style="--i:5">
              <span class="oe-id">OE 03 · Visión Artificial</span>
              <h3>Dataset y YOLO11n-cls</h3>
              <p>Construir un dataset propio de cinco clases y ajustar un modelo YOLO11n-cls con evaluación documentada.</p>
            </article>
            <article class="oe-item glass teal-top reveal" style="--i:6">
              <span class="oe-id">OE 04 · Validación</span>
              <h3>Diez ciclos completos</h3>
              <p>Validar el prototipo mediante diez ciclos de préstamo y devolución con cámara real y sensores simulados.</p>
            </article>
          </div>
        </div>

        <div class="just-grid">
          <article class="just-card glass reveal" style="--i:3">
            <div>
              <span class="eyebrow">Justificación Técnica</span>
              <h3>Cero ambigüedad</h3>
              <p>El AFD rechaza determinísticamente cualquier evento fuera de secuencia y exige evidencia visual fresca posterior al cierre.</p>
            </div>
            <span class="tag">Determinismo formal</span>
          </article>
          <article class="just-card glass gold-top reveal" style="--i:4">
            <div>
              <span class="eyebrow">Justificación Práctica</span>
              <h3>Custodia única</h3>
              <p>Una restricción de unicidad en SQLite impide dos préstamos activos del mismo martillo sin requerir vigilancia humana continua.</p>
            </div>
            <span class="tag gold-tag">Índice único parcial</span>
          </article>
          <article class="just-card glass navy-top reveal" style="--i:5">
            <div>
              <span class="eyebrow">Justificación Académica</span>
              <h3>Teoría aplicada</h3>
              <p>Articula lenguajes regulares, máquinas de estados con salida y clasificación neuronal en un problema de ingeniería medible.</p>
            </div>
            <span class="tag navy-tag">Hopcroft · Sipser · YOLO</span>
          </article>
          <article class="just-card glass teal-top reveal" style="--i:6">
            <div>
              <span class="eyebrow">Justificación Económica</span>
              <h3>Bajo costo y local</h3>
              <p>Opera sin internet con computador local y celular como cámara; valida toda la lógica antes de fabricar el gabinete físico.</p>
            </div>
            <span class="tag">100 % Red Local</span>
          </article>
        </div>
      </div>
    </div>
  </section>

  <!-- ESCENA 5: AVANCE 2 — MARCO TEÓRICO, CONTEXTUAL Y NORMATIVO -->
  <section class="slide" data-bg="content" data-section="Avance 02 · Fundamentación" data-title="Marco teórico, conceptual, contextual y normativo" data-rubric="Marco teórico">
    <div class="slide-inner">
      <div class="slide-head">
        <div>
          <div class="chapter reveal" style="--i:0"><span class="num">04</span> Avance 2 · Fundamentación Teórica</div>
          <h2 class="reveal" style="--i:1">Bases formales: <span class="accent">autómatas, transductores y visión.</span></h2>
        </div>
        <span class="tag reveal" style="--i:2">Sustento conceptual y normativo IEEE</span>
      </div>

      <div class="theory-grid">
        <article class="theory-card glass reveal" style="--i:2">
          <span class="eyebrow">Teoría de Autómatas [1], [2]</span>
          <h3>AFD y Lenguajes Regulares</h3>
          <div class="formula-pill">M = (Q, Σ, δ, q₀, F)</div>
          <p>El inventario se modela con <strong>5 estados</strong> y <strong>7 eventos verificados</strong>. Un AFD reconocedor con estado sumidero <code>Error</code> acepta únicamente las trazas que culminan en <code>Disponible</code>, validando ciclos completos.</p>
        </article>

        <article class="theory-card glass gold-top reveal" style="--i:3">
          <span class="eyebrow">Máquinas con Salidas [2]</span>
          <h3>Controlador Transductor</h3>
          <div class="formula-pill">Inactiva → ... → Completada</div>
          <p>El autómata de operación coordina el paso físico (apertura, espera, cierre y ventana de verificación) actuando sobre entradas discretizadas de puerta, presencia y observación visual.</p>
        </article>

        <article class="theory-card glass navy-top reveal" style="--i:4">
          <span class="eyebrow">Visión por Computadora [3]–[6]</span>
          <h3>Clasificación YOLO11n-cls</h3>
          <div class="formula-pill">5 Clases · Umbral ≥ 0,85</div>
          <p>Clasifica la región de interés en <code>martillo</code>, <code>destornillador</code>, <code>alicate</code>, <code>vacio</code> y <code>otros</code>. Exige estabilidad temporal (≥ 5 cuadros consecutivos y ≥ 2,0 s) para descartar reflejos o cruces de mano.</p>
        </article>
      </div>

      <div class="context-norm-strip">
        <div class="cn-box glass reveal" style="--i:5">
          <span class="eyebrow">Antecedentes</span>
          <h3>Comercial vs. Científico</h3>
          <p><strong>AutoCrib</strong> registra entregas por código de barras sin verificar visualmente el objeto; <strong>ResNet / YOLO</strong> aportan clasificación profunda, integrada aquí con reglas de estado.</p>
        </div>
        <div class="cn-box glass gold-top reveal" style="--i:6">
          <span class="eyebrow">Marco Contextual</span>
          <h3>Universidad de Pamplona</h3>
          <p>Orientado a laboratorios académicos de herramientas menores. Prototipo acotado a estación local, cámara por DroidCam/USB y monitor de solo lectura en tablet.</p>
        </div>
        <div class="cn-box glass navy-top reveal" style="--i:7">
          <span class="eyebrow">Marco Normativo y Ético</span>
          <h3>Ley 1581 de 2012 y ODS</h3>
          <p>Minimización de datos personales: captura exclusiva del compartimiento sin rostros ni nube externa. Alineado con ODS 4, ODS 9 y ODS 12.</p>
        </div>
      </div>
    </div>
  </section>

  <!-- ESCENA 6: AVANCE 3 — METODOLOGÍA Y CRONOGRAMA -->
  <section class="slide" data-bg="content" data-section="Avance 03 · Metodología" data-title="Tipo de proyecto, metodología seleccionada y fases" data-rubric="Metodología">
    <div class="slide-inner">
      <div class="slide-head">
        <div>
          <div class="chapter reveal" style="--i:0"><span class="num">05</span> Avance 3 · Metodología</div>
          <h2 class="reveal" style="--i:1">Investigación aplicada e iterativa en <span class="accent">cinco fases verificables.</span></h2>
        </div>
        <span class="tag gold-tag reveal" style="--i:2">Tipo · Metodología · Fases · Cronograma</span>
      </div>

      <div class="phase-flow">
        <article class="phase reveal" style="--i:2">
          <div class="phase-card glass">
            <div>
              <span class="phase-id">FASE 01 · MODELADO</span>
              <h3>Modelado Formal</h3>
              <p>Definir estados, alfabeto Σ, tablas de transición δ y AFD reconocedor de trazas.</p>
            </div>
            <span class="product">Producto: Tablas y app/automata.py</span>
          </div>
        </article>
        <article class="phase reveal" style="--i:3">
          <div class="phase-card glass gold-top">
            <div>
              <span class="phase-id">FASE 02 · CONSTRUCCIÓN</span>
              <h3>Implementación</h3>
              <p>Desarrollar motor, persistencia SQLite, portal web local, monitor y simulador.</p>
            </div>
            <span class="product">Producto: Prototipo + 47 pruebas</span>
          </div>
        </article>
        <article class="phase reveal" style="--i:4">
          <div class="phase-card glass navy-top">
            <div>
              <span class="phase-id">FASE 03 · VISIÓN</span>
              <h3>Dataset y Modelo</h3>
              <p>Capturar dataset propio (5 clases, ~100 img/clase), entrenar y evaluar YOLO11n-cls.</p>
            </div>
            <span class="product">Producto: Modelo y matriz confusión</span>
          </div>
        </article>
        <article class="phase reveal" style="--i:5">
          <div class="phase-card glass teal-top">
            <div>
              <span class="phase-id">FASE 04 · VALIDACIÓN</span>
              <h3>Pruebas en Ciclo</h3>
              <p>Ejecutar diez ciclos completos con cámara real, midiendo latencia y exactitud.</p>
            </div>
            <span class="product">Producto: Informe experimental</span>
          </div>
        </article>
        <article class="phase reveal" style="--i:6">
          <div class="phase-card glass">
            <div>
              <span class="phase-id">FASE 05 · CIERRE</span>
              <h3>Documentación</h3>
              <p>Consolidar trazabilidad IEEE, instrumentos de evidencia y sustentación académica.</p>
            </div>
            <span class="product">Producto: Documento y defensa</span>
          </div>
        </article>
      </div>

      <div class="gantt-panel glass reveal" style="--i:7">
        <div>
          <span class="eyebrow">Cronograma de Ejecución (Meses M1 a M6)</span>
          <div class="gantt-rows" style="margin-top:8px">
            <div class="gantt-row">
              <strong>Actividad</strong>
              <span class="mono" style="text-align:center;font-weight:700">M1</span>
              <span class="mono" style="text-align:center;font-weight:700">M2</span>
              <span class="mono" style="text-align:center;font-weight:700">M3</span>
              <span class="mono" style="text-align:center;font-weight:700">M4</span>
              <span class="mono" style="text-align:center;font-weight:700">M5</span>
              <span class="mono" style="text-align:center;font-weight:700">M6</span>
            </div>
            <div class="gantt-row">
              <strong>1. Modelado de autómatas</strong>
              <div class="gantt-cell on"></div><div class="gantt-cell"></div><div class="gantt-cell"></div><div class="gantt-cell"></div><div class="gantt-cell"></div><div class="gantt-cell"></div>
            </div>
            <div class="gantt-row">
              <strong>2. Implementación prototipo</strong>
              <div class="gantt-cell on"></div><div class="gantt-cell on"></div><div class="gantt-cell"></div><div class="gantt-cell"></div><div class="gantt-cell"></div><div class="gantt-cell"></div>
            </div>
            <div class="gantt-row">
              <strong>3. Dataset y entrenamiento</strong>
              <div class="gantt-cell"></div><div class="gantt-cell"></div><div class="gantt-cell on"></div><div class="gantt-cell on"></div><div class="gantt-cell"></div><div class="gantt-cell"></div>
            </div>
            <div class="gantt-row">
              <strong>4. Validación ciclos reales</strong>
              <div class="gantt-cell"></div><div class="gantt-cell"></div><div class="gantt-cell"></div><div class="gantt-cell on"></div><div class="gantt-cell on"></div><div class="gantt-cell"></div>
            </div>
            <div class="gantt-row">
              <strong>5. Redacción y sustentación</strong>
              <div class="gantt-cell"></div><div class="gantt-cell"></div><div class="gantt-cell"></div><div class="gantt-cell"></div><div class="gantt-cell on"></div><div class="gantt-cell on"></div>
            </div>
          </div>
        </div>
        <div style="border-left:1px solid var(--line);padding-left:16px">
          <span class="eyebrow">Enfoque y Rigor Metodológico</span>
          <h3 style="margin-top:4px">Diseño experimental e incremental</h3>
          <p style="font-size:12px">Combina especificación formal de estados, pruebas automatizadas de software e instrumentos de observación (I-01 a I-05), diferenciando capacidades implementadas de validaciones físicas en campo.</p>
        </div>
      </div>
    </div>
  </section>

  <!-- ESCENA 7: AVANCE 4 — ANÁLISIS DE ACTORES Y REQUERIMIENTOS -->
  <section class="slide" data-bg="content" data-section="Avance 04 · Análisis y Requisitos" data-title="Actores, alcance y requerimientos funcionales y no funcionales" data-rubric="Análisis">
    <div class="slide-inner">
      <div class="slide-head">
        <div>
          <div class="chapter reveal" style="--i:0"><span class="num">06</span> Avance 4 · Análisis del Sistema</div>
          <h2 class="reveal" style="--i:1">Las necesidades del contexto convertidas en <span class="accent">reglas verificables.</span></h2>
        </div>
        <span class="tag reveal" style="--i:2">10 RF · 7 RNF · 11 Casos de Uso</span>
      </div>

      <div class="analysis-grid">
        <div class="actors-panel glass reveal" style="--i:2">
          <span class="eyebrow">Actores y Límite del Sistema</span>
          <div class="actor-row">
            <div class="icon-box"><svg><use href="#i-user"/></svg></div>
            <div>
              <strong>Solicitante / Estudiante</strong>
              <small>Solicita préstamo, retira y devuelve la unidad asignada (RF02–RF05).</small>
            </div>
          </div>
          <div class="actor-row">
            <div class="icon-box gold-box"><svg><use href="#i-shield"/></svg></div>
            <div>
              <strong>Encargado de Laboratorio (ADMIN)</strong>
              <small>Inspecciona devoluciones, aprueba disponibilidad, reporta daño o recupera incidencias (RF06, RF10).</small>
            </div>
          </div>
          <div class="actor-row">
            <div class="icon-box navy-box"><svg><use href="#i-monitor"/></svg></div>
            <div>
              <strong>Observador Autorizado (Monitor)</strong>
              <small>Consulta estado de inventario y operación en solo lectura sin exponer datos sensibles (RF01, RF09).</small>
            </div>
          </div>
          <div class="actor-row">
            <div class="icon-box teal-box"><svg><use href="#i-camera"/></svg></div>
            <div>
              <strong>Subsistema Visión y Sensores</strong>
              <small>Aporta observaciones visuales y señales discretas de puerta/presencia; no toma decisiones autónomas.</small>
            </div>
          </div>
        </div>

        <div class="rules-grid">
          <article class="rule-card glass reveal" style="--i:3">
            <span class="rule-id">RF02 · RF03 · RESERVA Y RETIRO</span>
            <h3>Un préstamo, un responsable</h3>
            <p>Admite reserva solo en estado Disponible con martillo presente; registra el préstamo únicamente tras confirmar retiro, cierre y casilla vacía.</p>
          </article>
          <article class="rule-card glass gold-top reveal" style="--i:4">
            <span class="rule-id">RF04 · RF05 · DEVOLUCIÓN TITULAR</span>
            <h3>Retorno verificado a revisión</h3>
            <p>Solo el titular del préstamo activo puede iniciar devolución; tras confirmar martillo post-cierre, la unidad pasa a En revisión.</p>
          </article>
          <article class="rule-card glass navy-top reveal" style="--i:5">
            <span class="rule-id">RF06 · INSPECCIÓN HUMANA</span>
            <h3>Aprobación antes de prestar</h3>
            <p>El encargado dictamina Aprobar (vuelve a Disponible) o Daño (pasa a Fuera de servicio); una reparación exige nueva revisión.</p>
          </article>
          <article class="rule-card glass teal-top reveal" style="--i:6">
            <span class="rule-id">RF07 · RF08 · RF10 · AUDITORÍA</span>
            <h3>Rechazo sin mutación e incidencias</h3>
            <p>Toda acción inválida preserva el estado previo y registra el intento rechazado; las anomalías físicas activan el estado Incidencia.</p>
          </article>
          <div class="rnf-strip glass reveal" style="--i:7">
            <span class="tag">RNF01 · Determinismo total</span>
            <span class="tag gold-tag">RNF02 · Unicidad préstamo activo</span>
            <span class="tag navy-tag">RNF03 · Separación de roles</span>
            <span class="tag">RNF04 · Transacciones atómicas</span>
            <span class="tag gold-tag">RNF06 · Evidencia post-cierre</span>
            <span class="tag navy-tag">RNF07 · Autonomía local LAN</span>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- ESCENA 8: AVANCE 4 — PROCESOS Y CASOS DE USO (ANIMACIÓN DEL CICLO) -->
  <section class="slide" data-bg="content" data-section="Avance 04 · Procesos y Casos de Uso" data-title="Flujo del ciclo de préstamo, devolución y casos de uso" data-rubric="Análisis y Uso de recursos visuales">
    <div class="slide-inner">
      <div class="slide-head">
        <div>
          <div class="chapter reveal" style="--i:0"><span class="num">07</span> Avance 4 · Procesos y Casos de Uso</div>
          <h2 class="reveal" style="--i:1">Un ciclo completo gobernado por <span class="accent">cinco compromisos.</span></h2>
        </div>
        <button class="ghost-btn reveal" style="--i:2" id="replayCycle">Reproducir secuencia</button>
      </div>

      <div class="cycle-layout">
        <div class="cycle-stage glass reveal" style="--i:2">
          <span class="eyebrow">Recorrido nominal del ciclo (Haga clic en cualquier etapa)</span>
          <div class="cycle-track" id="cycleTrack">
            <div class="cycle-node" data-step="0">
              <div class="cycle-dot"><svg><use href="#i-box"/></svg></div>
              <strong>Disponible</strong>
              <small>Martillo presente</small>
            </div>
            <div class="cycle-node" data-step="1">
              <div class="cycle-dot"><svg><use href="#i-user"/></svg></div>
              <strong>Reservada</strong>
              <small>Titular validado</small>
            </div>
            <div class="cycle-node" data-step="2">
              <div class="cycle-dot"><svg><use href="#i-hammer"/></svg></div>
              <strong>Prestada</strong>
              <small>Vacío post-cierre</small>
            </div>
            <div class="cycle-node" data-step="3">
              <div class="cycle-dot"><svg><use href="#i-eye"/></svg></div>
              <strong>En revisión</strong>
              <small>Retorno verificado</small>
            </div>
            <div class="cycle-node" data-step="4">
              <div class="cycle-dot"><svg><use href="#i-check"/></svg></div>
              <strong>Disponible</strong>
              <small>Aprobación ADMIN</small>
            </div>
          </div>
          <div class="cycle-caption">
            <div class="cycle-message" id="cycleMessage">
              <strong>Disponible</strong>La unidad está presente y verificada; lista para recibir una solicitud autorizada.
            </div>
            <span class="tag gold-tag">Trazabilidad completa</span>
          </div>
        </div>

        <aside class="cycle-side glass gold-top reveal" style="--i:3">
          <div>
            <span class="eyebrow">Inspector de Estado</span>
            <div class="cycle-state" id="cycleState">Disponible</div>
            <div class="mini-ledger">
              Préstamo activo <span id="loanState">No</span><br>
              Evidencia exigida <span id="evidState">Martillo</span><br>
              Inspección encargado <span id="reviewState">No requerida</span>
            </div>
          </div>
          <span class="tag navy-tag" style="justify-content:center">Excepción → Incidencia segura</span>
        </aside>
      </div>

      <div class="uc-strip">
        <article class="uc-mini glass reveal" style="--i:4">
          <strong>CU01 · Consultar estado</strong>
          <p>Visualiza inventario, operación y vigencia en portal o monitor.</p>
        </article>
        <article class="uc-mini glass gold-top reveal" style="--i:5">
          <strong>CU02 · Solicitar y retirar</strong>
          <p>Reserva, abre, confirma retiro con vacío post-cierre y crea préstamo.</p>
        </article>
        <article class="uc-mini glass navy-top reveal" style="--i:6">
          <strong>CU03 · Devolver unidad</strong>
          <p>Valida titular, confirma martillo post-cierre y transita a En revisión.</p>
        </article>
        <article class="uc-mini glass teal-top reveal" style="--i:7">
          <strong>CU04–CU06 · Revisar y auditar</strong>
          <p>Aprueba, reporta daño/reparación, recupera incidencia y consulta historial.</p>
        </article>
      </div>
    </div>
  </section>

  <!-- ESCENA 9: AVANCE 5 — DOS AUTÓMATAS COORDINADOS + SIMULADOR -->
  <section class="slide" data-bg="content" data-section="Avance 05 · Modelos de Autómatas" data-title="Diseño funcional: dos máquinas deterministas coordinadas" data-rubric="Diseño y Dominio del tema">
    <div class="slide-inner">
      <div class="slide-head">
        <div>
          <div class="chapter reveal" style="--i:0"><span class="num">08</span> Avance 5 · Diseño Funcional y Autómatas</div>
          <h2 class="reveal" style="--i:1">Dos máquinas deterministas.<br><span class="accent">Una única autoridad de estado.</span></h2>
        </div>
        <span class="tag reveal" style="--i:2">Simulación interactiva en vivo</span>
      </div>

      <div class="automata-grid">
        <article class="machine-card glass reveal" style="--i:2">
          <div class="machine-top">
            <div>
              <span class="eyebrow">Autómata 01 · Condición Administrativa</span>
              <h3>Máquina de Inventario (5 estados · 7 eventos)</h3>
            </div>
            <span class="formula-pill" style="margin:0">q₀ = F = Disponible</span>
          </div>

          <svg class="automaton-svg" id="invSvg" viewBox="0 0 520 225" aria-label="Autómata de inventario">
            <path class="edge safe" d="M87 95C115 58 145 48 162 54"/>
            <path class="edge" d="M172 86C145 118 118 134 91 132"/>
            <path class="edge safe" d="M225 58C310 30 405 56 437 88"/>
            <path class="edge safe" d="M432 140C400 174 353 171 329 154"/>
            <path class="edge safe" d="M272 152C205 198 118 182 82 144"/>
            <path class="edge alert" d="M285 162L250 188"/>
            <path class="edge alert" d="M220 185C210 158 235 140 267 135"/>
            <text class="edge-text" x="126" y="40">solicitud_verificada</text>
            <text class="edge-text" x="340" y="38">retiro_verificado</text>
            <text class="edge-text" x="395" y="178">devolucion_verificada</text>
            <text class="edge-text" x="155" y="188">aprobacion</text>
            <text class="edge-text" x="126" y="129">cancelacion</text>
            <text class="edge-text" x="288" y="210">dano / reparacion</text>
            <g class="node start active-sim" data-state="Disponible" transform="translate(58 115)"><circle r="32"/><text y="3">Disponible</text></g>
            <g class="node" data-state="Reservada" transform="translate(195 64)"><circle r="32"/><text y="3">Reservada</text></g>
            <g class="node" data-state="Prestada" transform="translate(458 115)"><circle r="32"/><text y="3">Prestada</text></g>
            <g class="node review" data-state="En revisión" transform="translate(300 130)"><circle r="32"/><text y="-2">En</text><text y="10">revisión</text></g>
            <g class="node review" data-state="Fuera de servicio" transform="translate(230 202)"><circle r="19"/><text y="3">Fuera</text></g>
            <circle class="token" r="4.5">
              <animateMotion dur="7s" repeatCount="indefinite" path="M87 95C115 58 145 48 162 54L225 58C310 30 405 56 437 88L432 140C400 174 353 171 329 154L272 152C205 198 118 182 82 144Z"/>
            </circle>
          </svg>

          <div>
            <div class="sim-bar">
              <button class="sim-btn" data-ev="solicitud_verificada">solicitud_verificada</button>
              <button class="sim-btn" data-ev="retiro_verificado">retiro_verificado</button>
              <button class="sim-btn" data-ev="cancelacion_verificada">cancelacion</button>
              <button class="sim-btn" data-ev="devolucion_verificada">devolucion_verificada</button>
              <button class="sim-btn" data-ev="aprobacion">aprobacion</button>
              <button class="sim-btn" data-ev="dano">dano</button>
              <button class="sim-btn" data-ev="reparacion">reparacion</button>
            </div>
            <div class="sim-status" id="simStatus">Estado actual: Disponible · Pruebe un evento para verificar δ(q, σ)</div>
          </div>
        </article>

        <article class="machine-card glass gold-top reveal" style="--i:3">
          <div class="machine-top">
            <div>
              <span class="eyebrow">Autómata 02 · Secuencia Física</span>
              <h3>Máquina de Operación (8 estados + modos)</h3>
            </div>
            <span class="formula-pill" style="margin:0">Transductor</span>
          </div>

          <svg class="automaton-svg" viewBox="0 0 520 225" aria-label="Autómata de operación">
            <path class="edge safe" d="M62 64H118"/>
            <path class="edge safe" d="M170 46L248 36"/>
            <path class="edge safe" d="M170 84L248 102"/>
            <path class="edge safe" d="M310 40C355 36 390 46 413 60"/>
            <path class="edge safe" d="M310 104C355 112 390 102 413 88"/>
            <path class="edge safe" d="M440 102V132L390 150"/>
            <path class="edge safe" d="M330 164H250"/>
            <path class="edge safe" d="M200 140C160 92 100 92 60 92L35 89"/>
            <path class="edge alert" d="M330 178C270 214 150 214 95 186"/>
            <path class="edge" d="M70 135V112L140 88"/>
            <text class="edge-text" x="90" y="52">iniciar</text>
            <text class="edge-text" x="207" y="34">abrir</text>
            <text class="edge-text" x="380" y="34">retiro / depósito</text>
            <text class="edge-text" x="455" y="130">cierre</text>
            <text class="edge-text" x="290" y="152">verificar</text>
            <text class="edge-text" x="130" y="84">finalizar</text>
            <text class="edge-text" x="220" y="214">fallo → Incidencia → reintento</text>
            <g class="node start" transform="translate(35 64)"><circle r="25"/><text y="3">Inactiva</text></g>
            <g class="node" transform="translate(145 64)"><circle r="25"/><text y="3">Abriendo</text></g>
            <g class="node" transform="translate(280 36)"><circle r="28"/><text y="-2">Esperando</text><text y="9">retiro</text></g>
            <g class="node" transform="translate(280 106)"><circle r="28"/><text y="-2">Esperando</text><text y="9">depósito</text></g>
            <g class="node" transform="translate(440 74)"><circle r="25"/><text y="3">Cerrando</text></g>
            <g class="node" transform="translate(360 164)"><circle r="28"/><text y="3">Verificando</text></g>
            <g class="node" transform="translate(220 164)"><circle r="28"/><text y="3">Completada</text></g>
            <g class="node review" transform="translate(70 164)"><circle r="28"/><text y="3">Incidencia</text></g>
            <circle class="token gold-token" r="4.5">
              <animateMotion dur="8s" repeatCount="indefinite" path="M62 64H118L170 46L248 36L310 40C355 36 390 46 413 60L440 102V132L390 150L330 164H250L200 140C160 92 100 92 60 92L35 89"/>
            </circle>
          </svg>

          <div class="sim-status">
            <strong>Invariante:</strong> Un fallo en cualquier etapa activa conserva el inventario previo y exige nueva evidencia tras cerrar.
          </div>
        </article>
      </div>
    </div>
  </section>

  <!-- ESCENA 10: AVANCE 5 — ARQUITECTURA Y VERIFICACIÓN VISUAL -->
  <section class="slide" data-bg="content" data-section="Avance 05 · Arquitectura y Visión" data-title="Arquitectura desacoplada en tres capas y puerta de evidencia visual" data-rubric="Diseño y Recursos visuales">
    <div class="slide-inner">
      <div class="slide-head">
        <div>
          <div class="chapter reveal" style="--i:0"><span class="num">09</span> Avance 5 · Arquitectura y Verificación Visual</div>
          <h2 class="reveal" style="--i:1">La cámara observa.<br><span class="accent">El motor de reglas decide.</span></h2>
        </div>
        <span class="tag navy-tag reveal" style="--i:2">Desacoplamiento Presentación · Reglas · Datos</span>
      </div>

      <div class="arch-vision-grid">
        <div class="arch-card glass reveal" style="--i:2">
          <div>
            <span class="eyebrow">Arquitectura en Tres Capas (Flujo de paquetes en vivo)</span>
            <h3>Autoridad centralizada en Engine</h3>
          </div>
          <svg class="arch-svg" viewBox="0 0 920 310" aria-label="Arquitectura del sistema">
            <path class="wire" d="M185 85H295"/>
            <path class="wire" d="M185 215H295V145"/>
            <path class="wire" d="M435 115H520"/>
            <path class="wire vision" d="M735 75H655"/>
            <path class="wire" d="M655 155H735V205"/>
            <path class="wire" d="M520 155V240H460"/>
            <rect class="box" x="25" y="50" width="160" height="68" rx="12"/>
            <text class="box-title" x="105" y="79">Control Local</text>
            <text class="box-sub" x="105" y="98">Token + origen · :8000</text>
            <rect class="box" x="25" y="180" width="160" height="68" rx="12"/>
            <text class="box-title" x="105" y="209">Monitor Tablet</text>
            <text class="box-sub" x="105" y="228">Solo lectura · 500 ms</text>
            <rect class="box" x="295" y="75" width="140" height="76" rx="12"/>
            <text class="box-title" x="365" y="108">Flask / Waitress</text>
            <text class="box-sub" x="365" y="127">API REST · Roles</text>
            <rect class="box engine" x="520" y="65" width="135" height="102" rx="12"/>
            <text class="box-title" x="587" y="98">Engine</text>
            <text class="box-sub" x="587" y="117">AFD + RLock</text>
            <text class="box-sub" x="587" y="133">Idempotencia</text>
            <text class="box-sub" x="587" y="149">Watchdog</text>
            <rect class="box" x="735" y="40" width="165" height="68" rx="12"/>
            <text class="box-title" x="817" y="69">Cámara / Visión</text>
            <text class="box-sub" x="817" y="88">OpenCV · YOLO11n-cls</text>
            <rect class="box" x="735" y="180" width="165" height="68" rx="12"/>
            <text class="box-title" x="817" y="209">HardwareAdapter</text>
            <text class="box-sub" x="817" y="228">Puerta y presencia</text>
            <rect class="box" x="295" y="210" width="165" height="66" rx="12"/>
            <text class="box-title" x="377" y="238">SQLite WAL</text>
            <text class="box-sub" x="377" y="257">Estado · Préstamos · Eventos</text>
            <circle class="packet" r="4"><animateMotion dur="2.8s" repeatCount="indefinite" path="M185 85H295H435H520"/></circle>
            <circle class="packet gold-pkt" r="4"><animateMotion dur="3.2s" repeatCount="indefinite" path="M735 75H655"/></circle>
            <circle class="packet" r="4"><animateMotion dur="2.8s" repeatCount="indefinite" path="M520 155V240H460"/></circle>
          </svg>
          <div style="display:flex;gap:8px;flex-wrap:wrap">
            <span class="tag">Prototipo :8000 · SQLite</span>
            <span class="tag gold-tag">Simulador :8001 · Memoria</span>
            <span class="tag navy-tag">Monitor sin permisos de escritura</span>
          </div>
        </div>

        <div class="vision-card glass gold-top reveal" style="--i:3">
          <div>
            <span class="eyebrow">Compuerta de Evidencia Visual</span>
            <h3>Criterios antes de autorizar δ</h3>
          </div>
          <div class="camera-mini">
            <div class="camera-top"><span class="rec-dot">ESCENA CONTROLADA</span><span>ROI LOCAL</span></div>
            <div class="roi-box">
              <svg class="hammer"><use href="#i-hammer"/></svg>
              <div class="camera-scan"></div>
            </div>
          </div>
          <div class="gate-list">
            <div class="gate-item"><span>Confianza mínima por cuadro</span><span class="gate-val">≥ 0,85</span></div>
            <div class="gate-item"><span>Estabilidad temporal continua</span><span class="gate-val">≥ 2,0 s</span></div>
            <div class="gate-item"><span>Observaciones consecutivas</span><span class="gate-val">≥ 5 cuadros</span></div>
            <div class="gate-item"><span>Frescura máxima y post-cierre</span><span class="gate-val">≤ 1,5 s</span></div>
            <div class="gate-item"><span>Plazo máximo antes de Incidencia</span><span class="gate-val">12,0 s</span></div>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- ESCENA 11: AVANCE 5 — DISEÑO DE DATOS E INTERFACES -->
  <section class="slide" data-bg="content" data-section="Avance 05 · Datos e Interfaces" data-title="Modelo relacional SQLite e interfaces diferenciadas por rol" data-rubric="Diseño">
    <div class="slide-inner">
      <div class="slide-head">
        <div>
          <div class="chapter reveal" style="--i:0"><span class="num">10</span> Avance 5 · Diseño de Datos e Interfaces</div>
          <h2 class="reveal" style="--i:1">El estado cambia.<br><span class="accent">La trazabilidad permanece.</span></h2>
        </div>
        <span class="tag reveal" style="--i:2">Integridad relacional + Separación de vistas</span>
      </div>

      <div class="data-ui-grid">
        <div class="glass reveal" style="--i:2;padding:16px 18px;display:flex;flex-direction:column;justify-content:space-between">
          <div>
            <span class="eyebrow">Esquema Relacional y Persistencia Atómica</span>
            <h3 style="margin-bottom:10px">Tablas y restricción de unicidad</h3>
            <div class="schema-stack">
              <article class="table-card glass">
                <span class="key">PK · code</span>
                <h3>users</h3>
                <p>Identidad autorizada y rol (solicitante / encargado).</p>
              </article>
              <article class="table-card glass gold-top">
                <span class="key">PK · id</span>
                <h3>loans</h3>
                <p>Titular, herramienta, retiro y fecha de devolución.</p>
              </article>
              <article class="table-card glass navy-top">
                <span class="key">PK · seq</span>
                <h3>events</h3>
                <p>Auditoría inmutable de eventos aceptados y rechazados.</p>
              </article>
              <article class="table-card glass teal-top">
                <span class="key">PK · UUID</span>
                <h3>state / requests</h3>
                <p>Estado serializado e idempotencia ante reintentos.</p>
              </article>
            </div>
          </div>
          <div class="invariant-box">
            CREATE UNIQUE INDEX one_active_loan<br>
            ON loans(tool) WHERE returned_at IS NULL;
          </div>
        </div>

        <div class="ui-preview-card glass gold-top reveal" style="--i:3">
          <div>
            <span class="eyebrow">Prototipos de Interfaz por Rol (D5, D6, D7)</span>
            <div class="ui-tabs" style="margin-top:6px">
              <button class="ui-tab active" data-wf="d5">D5 · Panel Operación</button>
              <button class="ui-tab" data-wf="d6">D6 · Revisión Encargado</button>
              <button class="ui-tab" data-wf="d7">D7 · Monitor Consulta</button>
            </div>
          </div>

          <div class="wireframe-stage" id="wfStage">
            <div class="wf-bar">
              <span id="wfTitle">D5 · PANEL DE SOLICITUD Y DEVOLUCIÓN (PORTAL :8000)</span>
              <span class="tag" id="wfRole">Rol: Solicitante</span>
            </div>
            <div class="wf-grid" id="wfBody">
              <div class="wf-box"><strong>Estado Inventario:</strong> Disponible<br><strong>Operación:</strong> Inactiva</div>
              <div class="wf-box"><strong>Cámara ROI:</strong> Martillo estable (≥ 2,0 s, conf 0,94)</div>
              <div class="wf-box"><strong>Acciones habilitadas:</strong> Solicitar préstamo · Solicitar cierre · Cancelar reserva</div>
              <div class="wf-box"><strong>Retroalimentación:</strong> Motivo explícito en caso de rechazo (RF07)</div>
            </div>
            <div style="font-size:11px;color:var(--muted)" id="wfFoot">
              Los botones se habilitan según el estado del AFD, pero el servidor revalida cada petición con token y rol.
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- ESCENA 12: CIERRE, EVIDENCIA Y DEFENSA ANTE JURADO -->
  <section class="slide" data-bg="cover" data-section="Cierre · Evidencia y Defensa" data-title="Estado de la evidencia y defensa ante preguntas del jurado" data-rubric="Dominio del tema y Capacidad de respuesta">
    <div class="slide-inner">
      <div class="slide-head" style="padding-right:0">
        <div>
          <div class="chapter reveal" style="--i:0"><span class="num">11</span> Síntesis Final y Defensa</div>
          <h2 class="reveal" style="--i:1">Autómatas que gobiernan. <span class="accent">Evidencia que habilita.</span></h2>
        </div>
        <button class="ghost-btn reveal" style="--i:2" id="restartBtn">Volver al inicio</button>
      </div>

      <div class="final-grid">
        <div class="evidence-summary glass reveal" style="--i:2">
          <div>
            <span class="eyebrow">Disciplina de la Evidencia y Validación</span>
            <h3 style="font-size:20px;margin:6px 0 10px">Qué está demostrado y cómo cierra el ciclo</h3>
            <div class="actor-row">
              <div class="icon-box"><svg><use href="#i-check"/></svg></div>
              <div>
                <strong>47 pruebas automatizadas aprobadas (0,62 s)</strong>
                <small>Verifican transiciones de ambos AFD, rechazos deterministas, unicidad en SQLite, permisos e idempotencia.</small>
              </div>
            </div>
            <div class="actor-row">
              <div class="icon-box gold-box"><svg><use href="#i-layers"/></svg></div>
              <div>
                <strong>Trazabilidad completa de Avance 1 a Avance 5</strong>
                <small>Cada necesidad del problema se enlaza con un objetivo, requisito RF/RNF, caso de uso y componente formal.</small>
              </div>
            </div>
            <div class="actor-row">
              <div class="icon-box navy-box"><svg><use href="#i-camera"/></svg></div>
              <div>
                <strong>Ruta experimental en laboratorio</strong>
                <small>Captura de dataset por sesiones independientes, ajuste de YOLO11n-cls y ejecución de diez ciclos reales.</small>
              </div>
            </div>
          </div>
          <div style="padding-top:10px;border-top:1px solid var(--line);display:flex;justify-content:space-between;align-items:center">
            <strong style="color:var(--crimson-dark);font-size:14px">Juan Diego Torres Molina</strong>
            <span class="tag gold-tag">Sustentación 2026-2</span>
          </div>
        </div>

        <div class="defense-panel glass gold-top reveal" style="--i:3">
          <span class="eyebrow">Capacidad de Respuesta · Preguntas Clave de Sustentación</span>
          <h3 style="margin:4px 0 10px">Haga clic en una pregunta para desplegar el argumento formal</h3>

          <div class="qa-item open">
            <div class="qa-q"><span>1. ¿Por qué separar el sistema en dos autómatas y no usar uno solo?</span><span>+</span></div>
            <div class="qa-a">Porque responden a dominios distintos: el autómata de inventario modela la situación administrativa de la unidad (5 estados), mientras el de operación coordina los pasos físicos transitorios de puerta y verificación (8 estados). Separarlos evita el producto cartesiano de estados y conserva el inventario intacto ante fallos físicos.</div>
          </div>

          <div class="qa-item">
            <div class="qa-q"><span>2. ¿Por qué una devolución verificada lleva a 'En revisión' y no a 'Disponible'?</span><span>+</span></div>
            <div class="qa-a">Porque la clasificación visual con YOLO11n-cls confirma compatibilidad de categoría visual ('martillo'), pero no certifica ausencia de fisuras, desgaste mecánico ni identidad de ejemplar. Solo la inspección del encargado restablece 'Disponible'.</div>
          </div>

          <div class="qa-item">
            <div class="qa-q"><span>3. ¿Cómo se garantiza que jamás existan dos préstamos activos del mismo martillo?</span><span>+</span></div>
            <div class="qa-a">Mediante doble barrera: en la capa lógica, el AFD solo acepta 'solicitud_verificada' desde el estado 'Disponible' bajo bloqueo RLock; en la capa de datos, SQLite impone un índice único parcial sobre 'loans(tool) WHERE returned_at IS NULL'.</div>
          </div>

          <div class="qa-item">
            <div class="qa-q"><span>4. ¿Por qué la cadena vacía ε es aceptada en el reconocedor formal de trazas?</span><span>+</span></div>
            <div class="qa-a">En el reconocedor académico M = (Q ∪ {Error}, Σ, δ, Disponible, {Disponible}), el estado inicial coincide con el estado de aceptación porque un inventario que inicia disponible y realizó cero préstamos se encuentra en un estado administrativo válido y cerrado.</div>
          </div>
        </div>
      </div>
    </div>
  </section>

</main>

<!-- Controles de navegación limpios (Sin contadores ni relojes) -->
<button class="nav-arrow prev" id="prevBtn" aria-label="Anterior">←</button>
<button class="nav-arrow next" id="nextBtn" aria-label="Siguiente">→</button>

<div class="quick-actions">
  <button class="action-pill" id="overviewBtn">Mapa de Avances y Rúbrica (O)</button>
  <button class="action-pill" id="fullscreenBtn">Pantalla Completa (F)</button>
</div>

<!-- Overlay de Mapa General y Cobertura de Rúbrica -->
<section class="overlay" id="overview" hidden aria-label="Mapa de sustentación">
  <div class="overlay-box">
    <div class="overlay-head">
      <div>
        <span class="eyebrow">Cobertura de Evaluación · Avance 1 al Avance 5</span>
        <h2 style="font-size:26px">Mapa de Escenas y Criterios de la Rúbrica</h2>
      </div>
      <button class="close-btn" id="closeOverview" aria-label="Cerrar">×</button>
    </div>
    <div class="overview-grid" id="overviewGrid"></div>
  </div>
</section>

<script>
(() => {
  const slides = [...document.querySelectorAll('.slide')];
  const progressFill = document.getElementById('progressFill');
  const sectionName = document.getElementById('sectionName');
  const bgCover = document.getElementById('bgCover');
  const bgContent = document.getElementById('bgContent');
  const overview = document.getElementById('overview');
  const overviewGrid = document.getElementById('overviewGrid');
  const reduceMotion = matchMedia('(prefers-reduced-motion: reduce)').matches;

  let index = 0;
  let cycleInterval = null;
  let cycleStep = 0;

  // Datos del ciclo interactivo (Escena 8)
  const cycleData = [
    ['Disponible', 'La unidad está presente y verificada; lista para recibir una solicitud autorizada.', 'No', 'Martillo', 'No requerida'],
    ['Reservada', 'El solicitante queda asignado como titular; se ordena apertura del compartimiento.', 'Reserva', 'Retiro', 'No requerida'],
    ['Prestada', 'Tras confirmar puerta cerrada y casilla vacía estable, se registra el préstamo activo.', 'Sí (Activo)', 'Vacío confirmado', 'Pendiente al retorno'],
    ['En revisión', 'El titular devuelve la herramienta y la cámara confirma martillo; aún no es prestable.', 'Cerrado', 'Martillo post-cierre', 'Obligatoria (ADMIN)'],
    ['Disponible', 'El encargado inspecciona físicamente la herramienta y aprueba su reincorporación.', 'No', 'Martillo', 'Aprobada']
  ];

  function updateCycle(step) {
    cycleStep = step;
    const nodes = [...document.querySelectorAll('.cycle-node')];
    nodes.forEach((n, i) => {
      n.classList.toggle('active', i === cycleStep);
      n.classList.toggle('done', i < cycleStep);
    });
    const d = cycleData[cycleStep];
    document.getElementById('cycleState').textContent = d[0];
    document.getElementById('cycleMessage').innerHTML = `<strong>${d[0]}</strong>${d[1]}`;
    document.getElementById('loanState').textContent = d[2];
    document.getElementById('evidState').textContent = d[3];
    document.getElementById('reviewState').textContent = d[4];
  }

  function startCycle() {
    clearInterval(cycleInterval);
    updateCycle(0);
    if (!reduceMotion) {
      cycleInterval = setInterval(() => {
        updateCycle((cycleStep + 1) % cycleData.length);
      }, 1900);
    }
  }

  document.querySelectorAll('.cycle-node').forEach(node => {
    node.addEventListener('click', () => {
      clearInterval(cycleInterval);
      updateCycle(Number(node.dataset.step));
    });
  });

  document.getElementById('replayCycle').addEventListener('click', startCycle);

  // Simulador interactivo del AFD de Inventario (Escena 9)
  const transitions = {
    'Disponible': { 'solicitud_verificada': 'Reservada' },
    'Reservada': { 'retiro_verificado': 'Prestada', 'cancelacion_verificada': 'Disponible' },
    'Prestada': { 'devolucion_verificada': 'En revisión' },
    'En revisión': { 'aprobacion': 'Disponible', 'dano': 'Fuera de servicio' },
    'Fuera de servicio': { 'reparacion': 'En revisión' }
  };
  let simState = 'Disponible';

  function renderSimState(msg) {
    document.querySelectorAll('#invSvg .node').forEach(n => {
      n.classList.toggle('active-sim', n.dataset.state === simState);
    });
    document.getElementById('simStatus').textContent = msg;
  }

  document.querySelectorAll('.sim-btn').forEach(btn => {
    btn.addEventListener('click', () => {
      const ev = btn.dataset.ev;
      const next = (transitions[simState] || {})[ev];
      if (next) {
        const prev = simState;
        simState = next;
        renderSimState(`Transición aceptada: δ(${prev}, ${ev}) = ${next}`);
      } else {
        renderSimState(`Rechazo determinista: δ(${simState}, ${ev}) no definida · Estado permanece en ${simState}`);
      }
    });
  });

  // Selector de prototipos de interfaz (Escena 11)
  const wfData = {
    d5: {
      title: 'D5 · PANEL DE SOLICITUD Y DEVOLUCIÓN (PORTAL :8000)',
      role: 'Rol: Solicitante',
      boxes: [
        '<strong>Estado Inventario:</strong> Disponible<br><strong>Operación:</strong> Inactiva',
        '<strong>Cámara ROI:</strong> Martillo estable (≥ 2,0 s, conf 0,94)',
        '<strong>Acciones habilitadas:</strong> Solicitar préstamo · Solicitar cierre · Cancelar reserva',
        '<strong>Retroalimentación:</strong> Motivo explícito en caso de rechazo (RF07)'
      ],
      foot: 'Los botones se habilitan según el estado del AFD, pero el servidor revalida cada petición con token y rol.'
    },
    d6: {
      title: 'D6 · PANEL DE REVISIÓN E HISTORIAL (ENCARGADO ADMIN)',
      role: 'Rol: Encargado',
      boxes: [
        '<strong>Unidad en revisión:</strong> Martillo #01<br><strong>Último titular:</strong> Código verificado',
        '<strong>Dictamen de inspección:</strong> Aprobar → Disponible · Daño → Fuera de servicio',
        '<strong>Gestión de anomalías:</strong> Examinar Incidencia · Autorizar recuperación',
        '<strong>Auditoría:</strong> Consulta de trazas aceptadas (accepted=1) y rechazadas (accepted=0)'
      ],
      foot: 'Exclusivo para el encargado con operación Inactiva; exige motivo registrado en cada decisión técnica.'
    },
    d7: {
      title: 'D7 · MONITOR DE CONSULTA SINCRONIZADO (TABLET EN RED)',
      role: 'Rol: Observador',
      boxes: [
        '<strong>Disponibilidad administrativa:</strong> Visible con etiqueta y color semántico',
        '<strong>Etapa operativa actual:</strong> Sincronización cada 500 ms sin botones de mutación',
        '<strong>Privacidad por diseño:</strong> No expone identidad ni código personal del solicitante',
        '<strong>Vigencia de datos:</strong> Aviso automático ante pérdida de conexión local'
      ],
      foot: 'Carece de credenciales de escritura (RF09, RNF03); cualquier intento de mutación es rechazado por la API.'
    }
  };

  document.querySelectorAll('.ui-tab').forEach(tab => {
    tab.addEventListener('click', () => {
      document.querySelectorAll('.ui-tab').forEach(t => t.classList.remove('active'));
      tab.classList.add('active');
      const d = wfData[tab.dataset.wf];
      document.getElementById('wfTitle').textContent = d.title;
      document.getElementById('wfRole').textContent = d.role;
      document.getElementById('wfBody').innerHTML = d.boxes.map(b => `<div class="wf-box">${b}</div>`).join('');
      document.getElementById('wfFoot').textContent = d.foot;
    });
  });

  // Acordeón de defensa ante el jurado (Escena 12)
  document.querySelectorAll('.qa-item').forEach(item => {
    item.addEventListener('click', () => {
      item.classList.toggle('open');
    });
  });

  // Navegación entre escenas
  function go(next) {
    next = Math.max(0, Math.min(slides.length - 1, next));
    clearInterval(cycleInterval);

    slides.forEach((slide, i) => {
      slide.classList.toggle('active', i === next);
      slide.classList.toggle('past', i < next);
      slide.setAttribute('aria-hidden', i === next ? 'false' : 'true');
    });

    index = next;
    progressFill.style.width = `${((index + 1) / slides.length) * 100}%`;
    sectionName.textContent = slides[index].dataset.section;
    document.getElementById('prevBtn').disabled = index === 0;
    document.getElementById('nextBtn').disabled = index === slides.length - 1;

    const isCover = slides[index].dataset.bg === 'cover';
    bgCover.style.opacity = isCover ? '1' : '0';
    bgContent.style.opacity = isCover ? '0' : '1';

    document.querySelectorAll('.overview-item').forEach((item, i) => {
      item.classList.toggle('current', i === index);
    });

    if (index === 7) startCycle();
    history.replaceState(null, '', `#${index + 1}`);
  }

  // Construcción del mapa de escenas
  slides.forEach((slide, i) => {
    const btn = document.createElement('button');
    btn.className = 'overview-item';
    btn.innerHTML = `
      <span>Escena ${String(i + 1).padStart(2, '0')} · ${slide.dataset.section}</span>
      <strong>${slide.dataset.title}</strong>
      <small>Criterio: ${slide.dataset.rubric}</small>
    `;
    btn.addEventListener('click', () => {
      overview.hidden = true;
      go(i);
    });
    overviewGrid.appendChild(btn);
  });

  document.getElementById('startBtn').addEventListener('click', () => go(1));
  document.getElementById('restartBtn').addEventListener('click', () => go(0));
  document.getElementById('prevBtn').addEventListener('click', () => go(index - 1));
  document.getElementById('nextBtn').addEventListener('click', () => go(index + 1));
  document.getElementById('overviewBtn').addEventListener('click', () => { overview.hidden = !overview.hidden; });
  document.getElementById('closeOverview').addEventListener('click', () => { overview.hidden = true; });

  async function toggleFullscreen() {
    try {
      if (!document.fullscreenElement) await document.documentElement.requestFullscreen();
      else await document.exitFullscreen();
    } catch (e) {}
  }
  document.getElementById('fullscreenBtn').addEventListener('click', toggleFullscreen);

  document.addEventListener('keydown', e => {
    if (e.key === 'Escape') { overview.hidden = true; return; }
    if (!overview.hidden) return;
    if (['ArrowRight', 'ArrowDown', 'PageDown', ' '].includes(e.key)) {
      e.preventDefault();
      go(index + 1);
    } else if (['ArrowLeft', 'ArrowUp', 'PageUp'].includes(e.key)) {
      e.preventDefault();
      go(index - 1);
    } else if (e.key === 'Home') {
      go(0);
    } else if (e.key === 'End') {
      go(slides.length - 1);
    } else if (e.key.toLowerCase() === 'o') {
      overview.hidden = !overview.hidden;
    } else if (e.key.toLowerCase() === 'f') {
      toggleFullscreen();
    }
  });

  let wheelLock = false;
  document.addEventListener('wheel', e => {
    if (wheelLock || Math.abs(e.deltaY) < 24 || !overview.hidden) return;
    wheelLock = true;
    go(index + (e.deltaY > 0 ? 1 : -1));
    setTimeout(() => { wheelLock = false; }, 650);
  }, { passive: true });

  // Red de partículas sutiles en tonos institucionales
  const canvas = document.getElementById('ambient');
  const ctx = canvas.getContext('2d');
  let particles = [];

  function resize() {
    const dpr = Math.min(devicePixelRatio || 1, 2);
    canvas.width = innerWidth * dpr;
    canvas.height = innerHeight * dpr;
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    particles = Array.from({ length: Math.min(40, Math.floor(innerWidth / 34)) }, () => ({
      x: Math.random() * innerWidth,
      y: Math.random() * innerHeight,
      vx: (Math.random() - .5) * .11,
      vy: (Math.random() - .5) * .11,
      r: Math.random() * 1.4 + .4
    }));
  }

  function draw() {
    ctx.clearRect(0, 0, innerWidth, innerHeight);
    for (const p of particles) {
      p.x += p.vx;
      p.y += p.vy;
      if (p.x < 0) p.x = innerWidth;
      if (p.x > innerWidth) p.x = 0;
      if (p.y < 0) p.y = innerHeight;
      if (p.y > innerHeight) p.y = 0;
      ctx.beginPath();
      ctx.arc(p.x, p.y, p.r, 0, Math.PI * 2);
      ctx.fillStyle = 'rgba(158, 27, 36, 0.22)';
      ctx.fill();
    }
    for (let i = 0; i < particles.length; i++) {
      for (let j = i + 1; j < particles.length; j++) {
        const a = particles[i], b = particles[j];
        const d = Math.hypot(a.x - b.x, a.y - b.y);
        if (d < 110) {
          ctx.beginPath();
          ctx.moveTo(a.x, a.y);
          ctx.lineTo(b.x, b.y);
          ctx.strokeStyle = `rgba(184, 134, 11, ${0.08 * (1 - d / 110)})`;
          ctx.stroke();
        }
      }
    }
    if (!reduceMotion) requestAnimationFrame(draw);
  }

  addEventListener('resize', resize);
  resize();
  draw();

  const initialHash = Number(location.hash.slice(1));
  go(Number.isFinite(initialHash) && initialHash >= 1 && initialHash <= slides.length ? initialHash - 1 : 0);
})();
</script>
</body>
</html>
"""

html_final = (
    HTML_TEMPLATE
    .replace("__IMG_COVER__", img_cover_b64)
    .replace("__IMG_CONTENT__", img_content_b64)
)

with open(OUTPUT_HTML, "w", encoding="utf-8") as f:
    f.write(html_final)

print(f"Generado exitosamente: {OUTPUT_HTML} ({os.path.getsize(OUTPUT_HTML)} bytes)")
