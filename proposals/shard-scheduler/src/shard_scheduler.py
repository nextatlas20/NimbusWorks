"""Shard scheduler: round-robin assignment of work units to shards."""


class ShardScheduler:
    def __init__(self, shard_count):
        if shard_count < 1:
            raise ValueError("shard_count must be at least 1")
        self.shard_count = shard_count
        self._next_shard = 0

    def assign(self, work_unit):
        shard = self._next_shard
        self._next_shard = (self._next_shard + 1) % self.shard_count
        return {"work_unit": work_unit, "shard": shard}
