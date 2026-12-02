import pytest
import desktop.exitcleanup as mod

CASES = [
    ("exc_cancelable_flow", (1,)),
    ("exc_task_checkpoint", (1,)),
    ("exc_stage_rollback", (1,)),
    ("exc_single_instance", (1,)),
    ("exc_timeout_degrade", (1,)),
    ("exc_result_visible", (1,)),
    ("load_exitcleanup", (1,)),
    ("build_exitcleanup", (1,)),
    ("render_exitcleanup", (1,)),
    ("validate_exitcleanup", (1,)),
    ("metrics_exitcleanup", (1,)),
    ("audit_exitcleanup", (1,)),
    ("fallback_exitcleanup", (1,)),
    ("determinism_exitcleanup", (1,)),
    ("replay_exitcleanup", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
