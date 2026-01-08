# experiments/middleware.py
from experiments.models import Experiment, ExperimentAssignment
from experiments.assigner import assign_variant

class ExperimentMiddleware:

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        request.experiments = {}

        for exp in Experiment.objects.filter(is_active=True):
            assignment, _ = ExperimentAssignment.objects.get_or_create(
                experiment=exp,
                user_id=request.user.id,
                defaults={
                    "variant": assign_variant(
                        request.user.id,
                        exp.variants
                    )
                }
            )
            request.experiments[exp.key] = assignment.variant

        return self.get_response(request)
