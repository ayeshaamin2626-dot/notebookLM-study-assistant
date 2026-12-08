""" 
 an AI study assistant for your PDF documents.
"""                      
Run:
    streamlit run app.py

Required secret:
    GEMINI_API_KEY = "your-key"
Optional:
    GEMINI_MODEL = "gemini-3.6-flash"
"""

from __future__ import annotations

import os
import re
from dataclasses import dataclass
from typing import Iterable

import streamlit as st
from pypdf import PdfReader
from google import genai
from google.genai import types


# ----------------------------- Configuration -----------------------------

APP_TITLE = "StudySpace"
DEFAULT_MODEL = "gemini-3.8-flash"
MAX_FILE_MB = 25
MAX_FILES = 10
MAX_PAGES_PER_FILE = 500
CHUNK_CHARS = 7_000
MAX_CONTEXT_CHARS = 55_000
MAX_RETRIEVED_CHUNKS = 9


@dataclass
class DocumentChunk:
    """A searchable piece of text with a precise PDF page reference."""

    filename: str
    page_number: int
    text: str


# ------------------------------- PDF tools --------------------------------

def extract_pdf(uploaded_file, filename: str | None = None) -> tuple[list[DocumentChunk], int]:
    """Extract text page by page so generated answers can cite page numbers."""
    source_filename = filename or getattr(uploaded_file, "name", "uploaded.pdf")
    reader = PdfReader(uploaded_file)
    if reader.is_encrypted:
        try:
            if not reader.decrypt(""):
                raise ValueError("This PDF is password-protected.")
        except Exception as exc:
            raise ValueError("This PDF is password-protected or cannot be opened.") from exc

    if len(reader.pages) == 0:
        raise ValueError("This PDF contains no pages.")
    if len(reader.pages) > MAX_PAGES_PER_FILE:
        raise ValueError(
            f"This PDF has {len(reader.pages)} pages. The limit is "
            f"{MAX_PAGES_PER_FILE} pages per file."
        )

    chunks: list[DocumentChunk] = []
    extracted_chars = 0

    for page_index, page in enumerate(reader.pages, start=1):
        try:
            page_text = page.extract_text() or ""
        except Exception:
            page_text = ""

        page_text = re.sub(r"[ \t]+", " ", page_text)
        page_text = re.sub(r"\n{3,}", "\n\n", page_text).strip()
        if not page_text:
            continue

        extracted_chars += len(page_text)
        # Keep every chunk tied to its original page for citations.
        for start in range(0, len(page_text), CHUNK_CHARS):
            piece = page_text[start : start + CHUNK_CHARS].strip()
            if piece:
                chunks.append(
                    DocumentChunk(
                        filename=source_filename,
                        page_number=page_index,
                        text=piece,
                    )
                )

    if not chunks:
        raise ValueError(
