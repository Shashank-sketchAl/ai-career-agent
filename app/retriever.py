"""Retrieve study notes for the candidate's skill gaps (RAG)."""

import json
from pathlib import Path

import chromadb

from semantic_matcher import generate_embeddings

NOTES_PATH = Path(__file__).with_name("skill_notes.json")
MAX_DISTANCE = 0.35  # cosine distance; tune this with your own tests

_collection = None


def _get_collection():
    """Embed the notes once, then reuse the in-memory index."""
    global _collection

    if _collection is None:
        notes = json.loads(NOTES_PATH.read_text(encoding="utf-8"))
        collection = chromadb.EphemeralClient().get_or_create_collection(
            name="skill_notes",
            metadata={"hnsw:space": "cosine"},
        )
        collection.upsert(
            ids=[note["skill"] for note in notes],
            documents=[note["note"] for note in notes],
            metadatas=[{"skill": n["skill"], "link": n["link"]} for n in notes],
            embeddings=generate_embeddings(
                [f'{n["skill"]}: {n["note"]}' for n in notes]
            ),
        )
        _collection = collection

    return _collection


def retrieve_notes(skills, per_skill=2):
    """Return the closest notes for each skill, without duplicates."""
    if not skills:
        return []

    result = _get_collection().query(
        query_embeddings=generate_embeddings(skills),
        n_results=per_skill,
    )

    found = {}

    for documents, metadatas, distances in zip(
        result["documents"], result["metadatas"], result["distances"]
    ):
        for text, meta, distance in zip(documents, metadatas, distances):
            if distance <= MAX_DISTANCE:
                found[meta["skill"]] = {**meta, "note": text}

    return list(found.values())
