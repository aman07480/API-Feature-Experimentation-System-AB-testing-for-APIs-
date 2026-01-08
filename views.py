class PricingAPIView(APIView):

    def get(self, request):
        variant = request.experiments.get("pricing_test")

        price = 100 if variant == "A" else 90

        return Response({
            "price": price,
            "experiment_variant": variant
        })
