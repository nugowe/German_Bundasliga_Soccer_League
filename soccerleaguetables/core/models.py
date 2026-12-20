from django.db import models

# Create your models here.
class BundLeagueTable(models.Model):
    position = models.PositiveIntegerField()
    team_name = models.CharField(max_length=50)
    team_crest = models.CharField(max_length=50)
    played_games = models.CharField(max_length=50)
    won = models.CharField(max_length=50)
    drawn = models.CharField(max_length=50)
    lost = models.CharField(max_length=50)
    goals_difference = models.CharField(max_length=50)
    goals_against = models.CharField(max_length=50)
    goals_for = models.CharField(max_length=50)
    form = models.CharField(max_length=50)
    points =  models.CharField(max_length = 50)

class BundSeasonDetails(models.Model):
    start_date = models.CharField(max_length = 50)
    end_date = models.CharField(max_length = 50)
    match_day = models.CharField(max_length = 50)
    country_emblem = models.CharField(max_length = 50)
    winner = models.CharField(max_length = 50)


class BundTeam(models.Model):
    external_id = models.PositiveIntegerField(unique=True)
    name = models.CharField(max_length=100)
    short_name = models.CharField(max_length=100, blank=True)
    tla = models.CharField(max_length=10, blank=True)
    crest = models.URLField(max_length=500, blank=True)
    address = models.CharField(max_length=255, blank=True)
    website = models.URLField(max_length=500, blank=True)
    founded = models.PositiveIntegerField(null=True, blank=True)
    club_colors = models.CharField(max_length=150, blank=True)
    venue = models.CharField(max_length=150, blank=True)
    last_updated = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return self.name


class BundMatch(models.Model):
    external_id = models.PositiveIntegerField(unique=True)
    season_id = models.PositiveIntegerField(null=True, blank=True)
    utc_date = models.DateTimeField()
    status = models.CharField(max_length=30)
    matchday = models.PositiveIntegerField(null=True, blank=True)
    stage = models.CharField(max_length=50, blank=True)
    group = models.CharField(max_length=50, blank=True)
    venue = models.CharField(max_length=150, blank=True)
    home_team = models.ForeignKey(BundTeam, on_delete=models.CASCADE, related_name="home_matches")
    away_team = models.ForeignKey(BundTeam, on_delete=models.CASCADE, related_name="away_matches")
    home_score = models.PositiveIntegerField(null=True, blank=True)
    away_score = models.PositiveIntegerField(null=True, blank=True)
    last_updated = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ["utc_date"]

    def __str__(self):
        return f"{self.home_team} vs {self.away_team}"
