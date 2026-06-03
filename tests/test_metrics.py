import sys
import os

sys.path.append(
    os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )
)

from app.metrics import get_metrics

def test_metrics():

    result = get_metrics("STORE_BLR_001")

    assert "total_visitors" in result
    assert "purchases" in result
    assert "revenue" in result

    print("Metrics Test Passed")

test_metrics()