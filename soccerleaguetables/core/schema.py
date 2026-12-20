from ninja import ModelSchema

from .models import BundLeagueTable, BundSeasonDetails, BundTeam, BundMatch


class BundLeagueTableSchemaIn(ModelSchema):
    class Meta:
        model = BundLeagueTable
        fields = ["team_name", "team_crest", "played_games", "won", "drawn", "won", "drawn", "lost", "goals_difference", "goals_against", "goals_for", "form", "points"]


class BundLeagueTableSchemaOut(ModelSchema):
    class Meta:
        model = BundLeagueTable
        fields = ["id", "team_name", "team_crest", "played_games", "won", "drawn", "won", "drawn", "lost", "goals_difference", "goals_against", "goals_for", "form", "points"]



class BundSeasonDetailsSchemaIn(ModelSchema):
    class Meta:
        model = BundSeasonDetails
        fields = ["start_date", "end_date", "match_day", "country_emblem", "winner"]


class BundSeasonDetailsSchemaOut(ModelSchema):
    class Meta:
        model = BundSeasonDetails
        fields = ["id","start_date", "end_date", "match_day", "country_emblem", "winner"]


class BundTeamSchemaOut(ModelSchema):
    class Meta:
        model = BundTeam
        fields = "__all__"


class BundMatchSchemaOut(ModelSchema):
    class Meta:
        model = BundMatch
        fields = "__all__"
