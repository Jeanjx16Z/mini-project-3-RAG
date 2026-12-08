"""Build the local THR embedding index from the ingestion output."""

import json
from pathlib import Path

import numpy as np
from sentence_transformers import SentenceTransformer


MODEL_NAME = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
DATA_DIR = Path("data/processed")


def encode_chunk(text, model):
    """Pool normalized embeddings by token count when a chunk needs splitting."""
    words = text.split()
    start = 0
    passages = []
    weights = []
    while start < len(words):
        end = len(words)
        while end > start:
            passage = " ".join(words[start:end])
            tokens = model.tokenizer(passage, truncation=False)["input_ids"]
            if len(tokens) <= model.max_seq_length:
                break
            end -= 1
        else:
            raise ValueError("A single word exceeds the model token limit")
        passages.append(passage)
        weights.append(len(tokens) - model.tokenizer.num_special_tokens_to_add(pair=False))
        start = end

    vectors = model.encode(passages, normalize_embeddings=True, convert_to_numpy=True)
    pooled = np.average(vectors, axis=0, weights=weights)
    norm = np.linalg.norm(pooled)
    if not np.isfinite(norm) or norm == 0:
        raise ValueError("Invalid embedding for chunk")
    return (pooled / norm).astype(np.float32)


def main():
    with (DATA_DIR / "thr_chunks.jsonl").open(encoding="utf-8") as source:
        chunks = [json.loads(line) for line in source]
    ids = [chunk["chunk_id"] for chunk in chunks]
    if not ids or len(set(ids)) != len(ids):
        raise ValueError("Expected a nonempty corpus with unique chunk IDs")

    model = SentenceTransformer(MODEL_NAME, device="cpu")
    embeddings = np.stack([encode_chunk(chunk["text"], model) for chunk in chunks])
    np.savez_compressed(
        DATA_DIR / "thr_index.npz",
        embeddings=embeddings,
        chunk_ids=np.asarray(ids, dtype=str),
        model_name=np.asarray(MODEL_NAME),
    )


if __name__ == "__main__":
    main()
