"""
Serializers for Kerala Elections API
"""
from rest_framework import serializers
from elections.models import Alliance, Party, District, LocalBody, Ward, Result


class AllianceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Alliance
        fields = ['code', 'name', 'color']


class PartySerializer(serializers.ModelSerializer):
    alliance_code = serializers.CharField(source='alliance.code', read_only=True)
    
    class Meta:
        model = Party
        fields = ['code', 'name', 'alliance_code']


class DistrictSerializer(serializers.ModelSerializer):
    class Meta:
        model = District
        fields = ['code', 'name', 'number']


class DistrictWithStatsSerializer(serializers.ModelSerializer):
    """District with alliance statistics"""
    stats = serializers.SerializerMethodField()
    
    class Meta:
        model = District
        fields = ['code', 'name', 'number', 'stats']
    
    def get_stats(self, obj):
        # This will be populated by the view
        return getattr(obj, '_stats', {})


class LocalBodySerializer(serializers.ModelSerializer):
    district_code = serializers.CharField(source='district.code', read_only=True)
    district_name = serializers.CharField(source='district.name', read_only=True)
    lb_type_display = serializers.CharField(source='get_lb_type_display', read_only=True)
    
    class Meta:
        model = LocalBody
        fields = ['code', 'name', 'lb_type', 'lb_type_display', 'district_code', 'district_name', 'total_wards']


class LocalBodyWithStatsSerializer(serializers.ModelSerializer):
    """Local body with alliance summary"""
    district_code = serializers.CharField(source='district.code', read_only=True)
    lb_type_display = serializers.CharField(source='get_lb_type_display', read_only=True)
    alliance_summary = serializers.SerializerMethodField()
    winning_alliance = serializers.SerializerMethodField()
    total_votes = serializers.SerializerMethodField()
    
    class Meta:
        model = LocalBody
        fields = [
            'code', 'name', 'lb_type', 'lb_type_display', 
            'district_code', 'total_wards',
            'alliance_summary', 'winning_alliance', 'total_votes'
        ]
    
    def get_alliance_summary(self, obj):
        return getattr(obj, '_alliance_summary', {})
    
    def get_winning_alliance(self, obj):
        return getattr(obj, '_winning_alliance', None)
    
    def get_total_votes(self, obj):
        return getattr(obj, '_total_votes', 0)


class WardSerializer(serializers.ModelSerializer):
    local_body_code = serializers.CharField(source='local_body.code', read_only=True)
    local_body_name = serializers.CharField(source='local_body.name', read_only=True)
    
    class Meta:
        model = Ward
        fields = ['code', 'name', 'number', 'local_body_code', 'local_body_name']


class ResultSerializer(serializers.ModelSerializer):
    ward_code = serializers.CharField(source='ward.code', read_only=True)
    party_code = serializers.CharField(source='party.code', read_only=True)
    alliance_code = serializers.CharField(source='party.alliance.code', read_only=True)
    
    class Meta:
        model = Result
        fields = [
            'id', 'ward_code', 'party_code', 'alliance_code',
            'candidate_name_ml', 'candidate_name_en', 
            'votes', 'rank', 'is_winner',
            'is_attributed', 'election_year'
        ]


class WardResultSerializer(serializers.Serializer):
    """Ward with winner and NDA performance"""
    ward_code = serializers.CharField()
    ward_name = serializers.CharField()
    ward_number = serializers.IntegerField()
    total_votes = serializers.IntegerField()
    winner = serializers.DictField(allow_null=True)
    nda = serializers.DictField(allow_null=True)


class PartyResultSerializer(serializers.Serializer):
    """Aggregated party results"""
    party_code = serializers.CharField()
    seats_won = serializers.IntegerField()
    total_votes = serializers.IntegerField()
    attributed_alliance = serializers.CharField(allow_null=True)
    attributed_to = serializers.DictField(required=False)


class AllianceStatsSerializer(serializers.Serializer):
    """Alliance-level statistics"""
    alliance = serializers.CharField()
    seats = serializers.IntegerField()
    votes = serializers.IntegerField()
    vote_share = serializers.FloatField()


class StatisticsSerializer(serializers.Serializer):
    """Overall statistics"""
    total_districts = serializers.IntegerField()
    total_local_bodies = serializers.IntegerField()
    total_wards = serializers.IntegerField()
    total_votes = serializers.IntegerField()
    party_summary = PartyResultSerializer(many=True)


class NDADeepDiveSerializer(serializers.Serializer):
    """NDA deep dive statistics"""
    seats_won = serializers.IntegerField()
    seats_second = serializers.IntegerField()
    seats_third = serializers.IntegerField()
    vote_share_50_plus = serializers.IntegerField()
    vote_share_30_49 = serializers.IntegerField()
    vote_share_20_29 = serializers.IntegerField()
    vote_share_10_19 = serializers.IntegerField()
    bodies_number_one = serializers.IntegerField()
    bodies_second = serializers.IntegerField()
    bodies_major = serializers.IntegerField()
    bodies_minor = serializers.IntegerField()
    bodies_rep = serializers.IntegerField()
    bodies_no_rep = serializers.IntegerField()
    pushed_ldf_out = serializers.IntegerField()
    pushed_udf_out = serializers.IntegerField()
    three_way_fight = serializers.IntegerField()
    total_wards = serializers.IntegerField()


class DetailedStatsSerializer(serializers.Serializer):
    """Detailed stats including alliance grid and NDA deep dive"""
    alliance_stats = AllianceStatsSerializer(many=True)
    nda_deep_dive = NDADeepDiveSerializer()
