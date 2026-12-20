from django.conf import settings
from django.core.management.base import BaseCommand
from django.db import transaction
from django.utils.dateparse import parse_datetime
import requests

from core.models import BundMatch, BundTeam


BASE_URL = "https://api.football-data.org/v4/competitions/BL1"


def api_get(path, params=None):
    response = requests.get(
        f"{BASE_URL}/{path}",
        headers={"X-Auth-Token": settings.EPL_X_AUTH_KEY},
        params=params,
        timeout=30,
    )
    response.raise_for_status()
    return response.json()


def save_team(data):
    team, _ = BundTeam.objects.update_or_create(
        external_id=data["id"],
        defaults={
            "name": data.get("name", ""),
            "short_name": data.get("shortName", ""),
            "tla": data.get("tla", ""),
            "crest": data.get("crest", ""),
            "address": data.get("address", ""),
            "website": data.get("website", ""),
            "founded": data.get("founded"),
            "club_colors": data.get("clubColors", ""),
            "venue": data.get("venue", ""),
            "last_updated": parse_datetime(data["lastUpdated"]) if data.get("lastUpdated") else None,
        },
    )
    return team


class Command(BaseCommand):
    help = "Import Bundesliga teams and matches from football-data.org."

    @transaction.atomic
    def handle(self, *args, **kwargs):
        self.stdout.write("Fetching Bundesliga teams...")
        teams = api_get("teams")["teams"]
        for team_data in teams:
            save_team(team_data)

        self.stdout.write("Fetching Bundesliga matches...")
        matches = api_get("matches", {"limit": 500})["matches"]
        for match_data in matches:
            home_team = save_team(match_data["homeTeam"])
            away_team = save_team(match_data["awayTeam"])
            season = match_data.get("season") or {}
            score = match_data.get("score") or {}
            full_time = score.get("fullTime") or {}
            BundMatch.objects.update_or_create(
                external_id=match_data["id"],
                defaults={
                    "season_id": season.get("id"),
                    "utc_date": parse_datetime(match_data["utcDate"]),
                    "status": match_data.get("status", ""),
                    "matchday": match_data.get("matchday"),
                    "stage": match_data.get("stage", ""),
                    "group": match_data.get("group") or "",
                    "venue": match_data.get("venue") or "",
                    "home_team": home_team,
                    "away_team": away_team,
                    "home_score": full_time.get("home"),
                    "away_score": full_time.get("away"),
                    "last_updated": parse_datetime(match_data["lastUpdated"])
                    if match_data.get("lastUpdated")
                    else None,
                },
            )

        self.stdout.write(self.style.SUCCESS(
            f"Imported {len(teams)} teams and {len(matches)} matches."
        ))
