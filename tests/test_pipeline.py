import os

def test_pipeline():

    assert os.path.exists("events.jsonl")
    assert os.path.exists("purchase_events.jsonl")

    print("Pipeline Test Passed")

test_pipeline()