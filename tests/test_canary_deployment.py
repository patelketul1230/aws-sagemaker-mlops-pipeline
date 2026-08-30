import pytest
from src.mlops.canary_deployment import CanaryDeploymentManager

def test_canary_traffic_shift_success():
    manager = CanaryDeploymentManager()
    res = manager.execute_canary_traffic_shift(new_model_version=2, simulate_alarm_trigger=False)
    assert res["status"] == "COMPLETED"
    assert res["current_weight"] == 1.0
    assert len(res["canary_steps"]) == 3

def test_canary_traffic_shift_alarm_rollback():
    manager = CanaryDeploymentManager()
    res = manager.execute_canary_traffic_shift(new_model_version=2, simulate_alarm_trigger=True)
    assert res["status"] == "ROLLED_BACK"
    assert "High5xxErrorRateAlarm" in res["trigger_alarm"]
