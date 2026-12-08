"""Retrieve HR policy chunks from the saved cosine similarity index."""

import argparse
import json

import numpy as np
from sentence_transformers import SentenceTransformer

from .embeddings import DATA_DIR, encode_chunk


class Retriever:
    def __init__(self):
        with np.load(DATA_DIR / "thr_index.npz", allow_pickle=False) as index:
            vectors = index["embeddings"]
            self.ids = index["chunk_ids"].tolist()
            model_name = index["model_name"].item()
        with (DATA_DIR / "thr_chunks.jsonl").open(encoding="utf-8") as source:
            chunks = [json.loads(line) for line in source]
        self.chunks = {chunk["chunk_id"]: chunk for chunk in chunks}
        self.corpus = chunks
        self.positions = {chunk["chunk_id"]: i for i, chunk in enumerate(chunks)}
        if (len(self.ids) != len(vectors) or len(self.ids) != len(self.chunks)
                or len(chunks) != len(self.chunks) or set(self.ids) != self.chunks.keys()):
            raise ValueError("ID pada indeks dan korpus tidak konsisten")
        norms = np.linalg.norm(vectors, axis=1, keepdims=True)
        if not np.isfinite(norms).all() or np.any(norms == 0):
            raise ValueError("Norma vektor indeks tidak valid")
        self.vectors = vectors / norms
        self.model = SentenceTransformer(model_name, device="cpu", local_files_only=True)

    def search(self, question, neighbors=0):
        if neighbors not in (0, 1):
            raise ValueError("neighbors harus 0 atau 1")
        if not question.strip():
            raise ValueError("Pertanyaan kosong")
        query = encode_chunk(question, self.model)
        hits = self.ranked_hits(query)
        return self.add_neighbors(hits) if neighbors else hits

    def ranked_hits(self, query):
        scores = self.vectors @ query
        order = np.argsort(-scores, kind="stable")[:3]
        return [
            {**self.chunks[self.ids[i]], "rank": rank, "score": float(scores[i])}
            for rank, i in enumerate(order, start=1)
        ]
    def add_neighbors(self, hits):
        results = {
            hit["chunk_id"]: {**hit, "label": "berperingkat", "relations": []}
            for hit in hits
        }
        for hit in hits:
            position = self.positions[hit["chunk_id"]]
            for offset, direction in [(-1, "sebelum"), (1, "sesudah")]:
                index = position + offset
                if not 0 <= index < len(self.corpus):
                    continue
                chunk = self.corpus[index]
                if chunk["source"] != hit["source"]:
                    continue
                entry = results.setdefault(
                    chunk["chunk_id"], {**chunk, "label": "tetangga", "relations": []}
                )
                entry["relations"].append({"position": direction, "rank": hit["rank"]})
        return list(results.values())


def main():
    parser = argparse.ArgumentParser(description="Cari tiga chunk kebijakan HR.")
    parser.add_argument("question", help="Pertanyaan dalam tanda kutip")
    parser.add_argument("--neighbors", type=int, choices=(0, 1), default=0,
                        help="Tambahkan chunk sebelum dan sesudah setiap hasil")
    args = parser.parse_args()
    for result in Retriever().search(args.question, neighbors=args.neighbors):
        print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    main()
