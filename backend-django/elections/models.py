from django.db import models


class Alliance(models.Model):
    """Political alliance (UDF, LDF, NDA, OTH)"""
    code = models.CharField(max_length=10, primary_key=True)
    name = models.CharField(max_length=100)
    color = models.CharField(max_length=20, default='#888888')
    
    class Meta:
        ordering = ['code']
        
    def __str__(self):
        return self.name


class Party(models.Model):
    """Political party"""
    code = models.CharField(max_length=20, primary_key=True)
    name = models.CharField(max_length=200, blank=True)
    alliance = models.ForeignKey(
        Alliance, 
        on_delete=models.SET_NULL, 
        null=True, 
        related_name='parties'
    )
    
    class Meta:
        ordering = ['code']
        verbose_name_plural = 'Parties'
        
    def __str__(self):
        return f"{self.code} ({self.alliance.code if self.alliance else 'OTH'})"


class District(models.Model):
    """Kerala district"""
    code = models.CharField(max_length=10, primary_key=True)
    name = models.CharField(max_length=100)
    number = models.IntegerField(null=True, blank=True)
    
    class Meta:
        ordering = ['number', 'name']
        
    def __str__(self):
        return self.name


class AssemblyConstituency(models.Model):
    """Assembly Constituency for future mapping"""
    code = models.CharField(max_length=10, primary_key=True)
    name = models.CharField(max_length=200)
    number = models.IntegerField(null=True, blank=True)
    district = models.ForeignKey(
        District, 
        on_delete=models.CASCADE, 
        related_name='assembly_constituencies'
    )
    
    class Meta:
        ordering = ['number', 'name']
        verbose_name = 'Assembly Constituency'
        verbose_name_plural = 'Assembly Constituencies'
        
    def __str__(self):
        return f"{self.number}. {self.name}"


class LocalBody(models.Model):
    """Local body (Panchayat, Municipality, Corporation)"""
    LB_TYPE_CHOICES = [
        ('P', 'Panchayat'),
        ('M', 'Municipality'),
        ('C', 'Corporation'),
    ]
    
    code = models.CharField(max_length=10, primary_key=True)
    name = models.CharField(max_length=200)
    lb_type = models.CharField(max_length=1, choices=LB_TYPE_CHOICES)
    district = models.ForeignKey(
        District, 
        on_delete=models.CASCADE, 
        related_name='local_bodies'
    )
    total_wards = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['name']
        verbose_name = 'Local Body'
        verbose_name_plural = 'Local Bodies'
        
    def __str__(self):
        return f"{self.name} ({self.get_lb_type_display()})"


class Ward(models.Model):
    """Ward within a local body"""
    code = models.CharField(max_length=20, primary_key=True)
    name = models.CharField(max_length=200, blank=True)
    number = models.IntegerField(null=True, blank=True)
    local_body = models.ForeignKey(
        LocalBody, 
        on_delete=models.CASCADE, 
        related_name='wards'
    )
    assembly_constituency = models.ForeignKey(
        AssemblyConstituency, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True,
        related_name='wards'
    )
    total_voters = models.IntegerField(null=True, blank=True)
    total_polled = models.IntegerField(null=True, blank=True)
    polling_percentage = models.FloatField(null=True, blank=True)
    
    class Meta:
        ordering = ['number']
        indexes = [
            models.Index(fields=['local_body']),
            models.Index(fields=['assembly_constituency']),
        ]
        
    def __str__(self):
        return f"Ward {self.number} - {self.local_body.name}"


class Result(models.Model):
    """Election result for a candidate in a ward"""
    ward = models.ForeignKey(
        Ward, 
        on_delete=models.CASCADE, 
        related_name='results'
    )
    party = models.ForeignKey(
        Party, 
        on_delete=models.CASCADE, 
        related_name='results'
    )
    candidate_name_ml = models.CharField(max_length=200, blank=True)  # Malayalam
    candidate_name_en = models.CharField(max_length=200, blank=True)  # English
    votes = models.IntegerField(default=0)
    rank = models.IntegerField(null=True, blank=True)
    is_winner = models.BooleanField(default=False)
    
    # Attribution fields for independent analysis
    is_attributed = models.BooleanField(default=False)
    attributed_alliance = models.ForeignKey(
        Alliance,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='attributed_results'
    )
    
    election_year = models.IntegerField(default=2025)
    last_updated = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['ward', 'rank']
        indexes = [
            models.Index(fields=['ward', 'party']),
            models.Index(fields=['party', 'is_winner']),
            models.Index(fields=['election_year']),
        ]
        
    def __str__(self):
        return f"{self.candidate_name_en or self.candidate_name_ml} ({self.party.code}) - {self.votes} votes"
