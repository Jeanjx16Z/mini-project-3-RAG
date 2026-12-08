"""Synchronize the THR corpus and rank evidence in Qdrant Cloud."""

from urllib.parse import urlsplit
from uuid import NAMESPACE_URL, uuid5

import numpy as np
from qdrant_client import QdrantClient, models

from .retrieval import Retriever


COLLECTION = "mini_project_3_thr"


class CloudRetriever(Retriever):
    def __init__(self, host, key):
        super().__init__()
        url = host if "://" in host else "https://" + host
        endpoint = urlsplit(url)
        if endpoint.scheme != "https" or not (endpoint.hostname or "").endswith(".cloud.qdrant.io"):
            raise ValueError("Endpoint HTTPS Qdrant Cloud diperlukan")
        self.client = QdrantClient(url=url, api_key=key, timeout=30)

    def sync(self):
        if len(self.ids) != 14:
            raise ValueError("Korpus lokal harus berisi 14 chunk")
        if not self.client.collection_exists(COLLECTION):
            self.client.create_collection(COLLECTION, vectors_config=models.VectorParams(
                size=self.vectors.shape[1], distance=models.Distance.COSINE))
        config = self.client.get_collection(COLLECTION).config.params.vectors
        if not isinstance(config, models.VectorParams) or config.size != self.vectors.shape[1] or config.distance != models.Distance.COSINE:
            raise ValueError("Konfigurasi vektor collection tidak cocok")
        records, offset = self.client.scroll(COLLECTION, limit=15, with_vectors=True)
        if offset is not None or len(records) > 14:
            raise ValueError("Collection berisi point tambahan")
        seen = set()
        vectors = dict(zip(self.ids, self.vectors, strict=True))
        for record in records:
            payload = record.payload or {}
            cid = payload.get("chunk_id")
            if cid not in vectors or cid in seen:
                raise ValueError("Point asing atau duplikat dalam collection")
            if (any(payload.get(k) != v for k, v in self.chunks[cid].items())
                    or not np.allclose(record.vector, vectors[cid], atol=1e-5)):
                raise ValueError("Isi point berbeda dari korpus lokal")
            seen.add(cid)
        missing = [
            models.PointStruct(id=str(uuid5(NAMESPACE_URL, COLLECTION + "/" + cid)),
                               vector=vector.tolist(), payload=self.chunks[cid])
            for cid, vector in vectors.items() if cid not in seen
        ]
        if missing:
            if {str(p.id) for p in missing} & {str(p.id) for p in records}:
                raise ValueError("ID point bertabrakan")
            self.client.upsert(COLLECTION, points=missing, wait=True)
        count = self.client.count(COLLECTION, exact=True).count
        if count != len(self.ids):
            raise ValueError("Jumlah point belum cocok dengan korpus")
        return count

    def ranked_hits(self, query):
        points = self.client.query_points(COLLECTION, query=query.tolist(), limit=3,
                                          with_payload=True).points
        if len(points) != 3:
            raise ValueError("Qdrant tidak mengembalikan tiga hasil")
        return [{**point.payload, "rank": rank, "score": point.score}
                for rank, point in enumerate(points, start=1)]
