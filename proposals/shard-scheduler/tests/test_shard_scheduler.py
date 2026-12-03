from src.shard_scheduler import ShardScheduler


def test_round_robin():
    scheduler = ShardScheduler(2)
    assert scheduler.assign("a")["shard"] == 0
    assert scheduler.assign("b")["shard"] == 1
    assert scheduler.assign("c")["shard"] == 0
