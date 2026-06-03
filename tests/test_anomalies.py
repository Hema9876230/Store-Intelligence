import sys
import os

sys.path.append(
    os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )
)

from app.anomalies import get_anomalies

def test_anomalies():

    result = get_anomalies("STORE_BLR_001")

    assert "anomalies" in result

    print("Anomalies Test Passed")

test_anomalies()