from rest_framework import serializers

from .models import Collection


class CollectionSummarySerializer(serializers.ModelSerializer):
    company_count = serializers.SerializerMethodField()
    engaged = serializers.SerializerMethodField()
    engagement_rate = serializers.SerializerMethodField()

    class Meta:
        model = Collection
        fields = "__all__"

    def get_company_count(self, obj):
        return obj.companies.count()

    def get_engaged(self, obj):
        active = obj.companies.filter(status="active")
        return sum(1 for c in active if c.replied or c.opened)

    def get_engagement_rate(self, obj):
        active = obj.companies.filter(status="active")
        total = active.count()
        engaged = self.get_engaged(obj)
        return round(engaged / max(total, 1) * 100, 1)
