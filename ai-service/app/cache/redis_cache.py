# app/cache/redis_cache.py

import hashlib
import json
import re

import redis
from redis.exceptions import RedisError


class RedisCache:

    def __init__(
        self,
        host="localhost",
        port=6379,
        db=0,
        ttl_seconds=3600
    ):
        self.client = redis.Redis(
            host=host,
            port=port,
            db=db,
            decode_responses=True
        )

        self.ttl_seconds = ttl_seconds

    @staticmethod
    def normalize_question(
        question: str
    ) -> str:

        question = question.lower().strip()

        question = re.sub(
            r"\s+",
            " ",
            question
        )

        return question

    def make_key(
        self,
        question: str
    ) -> str:

        normalized = (
            self.normalize_question(
                question
            )
        )

        digest = hashlib.sha256(
            normalized.encode("utf-8")
        ).hexdigest()

        return f"rag:answer:{digest}"

    def get(
        self,
        question: str
    ):

        key = self.make_key(
            question
        )

        try:
            value = self.client.get(
                key
            )
        except RedisError:
            return None

        if value is None:
            return None

        return json.loads(
            value
        )

    def set(
        self,
        question: str,
        response
    ):

        key = self.make_key(
            question
        )

        try:
            self.client.setex(
                key,
                self.ttl_seconds,
                json.dumps(response)
            )
        except RedisError:
            return False

        return True