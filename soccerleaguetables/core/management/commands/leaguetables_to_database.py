from django.core.management.base import BaseCommand
from core.models import BundLeagueTable, BundSeasonDetails
from django.conf import settings
import requests

def fetch_Bund_tables():
    """ This Function is for extracting league details from the football.org endpoint """
    URL = "https://api.football-data.org/v4/competitions/BL1/standings"
    headers = {"X-Auth-Token": settings.EPL_X_AUTH_KEY}
    response = requests.get(URL, headers=headers, timeout=30)
    response.raise_for_status()
    return response.json()

class Command(BaseCommand):
    help = "This command fetches the English Premier League (Bund) league table data from the football-data.org API and stores it in the database."

    def handle(self, *args, **kwargs):
        self.stdout.write("Starting data processing...")
        Bund_data = fetch_Bund_tables()

        standings = next(
            (standing["table"] for standing in Bund_data["standings"]
             if standing.get("type") == "TOTAL"),
            Bund_data["standings"][0]["table"],
        )

        for team in standings:
            team_name = team["team"]["name"]
            BundLeagueTable.objects.update_or_create(
                team_name=team_name,
                defaults={
                    "position": team["position"],
                    "team_crest": team["team"].get("crest") or "",
                    "played_games": str(team.get("playedGames") or 0),
                    "won": str(team.get("won") or 0),
                    "drawn": str(team.get("draw") or 0),
                    "lost": str(team.get("lost") or 0),
                    "goals_difference": str(team.get("goalDifference") or 0),
                    "goals_against": str(team.get("goalsAgainst") or 0),
                    "goals_for": str(team.get("goalsFor") or 0),
                    "form": team.get("form") or "",
                    "points": str(team.get("points") or 0),
                },
            )

        season = Bund_data["season"]
        winner = season.get("winner")
        winner_name = winner.get("name", "") if isinstance(winner, dict) else (winner or "")
        area = Bund_data.get("area") or Bund_data.get("competition", {}).get("area") or {}
        country_emblem = area.get("flag") or ""

        BundSeasonDetails.objects.update_or_create(
            start_date=season["startDate"],
            end_date=season["endDate"],
            defaults={
                "match_day": str(season.get("currentMatchday") or ""),
                "country_emblem": country_emblem,
                "winner": winner_name,
            },
        )

        self.stdout.write(
            self.style.SUCCESS("Processing completed!")
        )
