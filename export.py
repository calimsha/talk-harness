#!/usr/bin/env python3
"""Export talk.pdf, talk-with-notes.pdf and talk.pptx from the running deck.

Needs the deck served on 127.0.0.1:8765 and a Chromium reachable by the omp browser helper;
the renders are pixel captures of each slide, so the PDF/PPTX match the HTML exactly but are
not editable text. See the session that produced them for the capture + python-pptx steps.
"""
