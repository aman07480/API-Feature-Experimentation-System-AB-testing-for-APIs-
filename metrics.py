# experiments/metrics.py
from experiments.models import ExperimentAssignment

def log_event(experiment_key, variant, event):
    print(f"{experiment_key}:{variant} → {event}")
