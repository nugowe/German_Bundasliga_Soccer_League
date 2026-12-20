from unittest.mock import patch

from django.core.management import call_command
from django.test import TestCase

from core.models import EplLeagueTable, EplSeasonDetails


class LeaguetablesToDatabaseCommandTests(TestCase):
    def setUp(self):
        self.api_data = {
            "area": {"flag": "https://example.com/england.png"},
            "season": {
                "startDate": "2025-08-15",
                "endDate": "2026-05-24",
                "currentMatchday": 12,
                "winner": None,
            },
            "standings": [
                {
                    "type": "TOTAL",
                    "table": [
                        {
                            "position": 1,
                            "team": {
                                "name": "Arsenal",
                                "crest": "https://example.com/arsenal.png",
                            },
                            "playedGames": 12,
                            "won": 9,
                            "draw": 2,
                            "lost": 1,
                            "goalDifference": 20,
                            "goalsAgainst": 8,
                            "goalsFor": 28,
                            "form": "W,W,W",
                            "points": 29,
                        }
                    ],
                }
            ],
        }

    @patch(
        "core.management.commands.leaguetables_to_database.fetch_epl_tables"
    )
    def test_command_creates_and_updates_league_and_season_data(self, fetch):
        fetch.return_value = self.api_data

        call_command("leaguetables_to_database")

        team = EplLeagueTable.objects.get(team_name="Arsenal")
        self.assertEqual(team.position, 1)
        self.assertEqual(team.points, "29")
        self.assertEqual(team.goals_for, "28")

        season = EplSeasonDetails.objects.get()
        self.assertEqual(season.start_date, "2025-08-15")
        self.assertEqual(season.match_day, "12")
        self.assertEqual(season.country_emblem, "https://example.com/england.png")
        self.assertEqual(season.winner, "")

    @patch(
        "core.management.commands.leaguetables_to_database.fetch_epl_tables"
    )
    def test_command_is_idempotent_and_updates_existing_team(self, fetch):
        fetch.return_value = self.api_data
        call_command("leaguetables_to_database")

        self.api_data["standings"][0]["table"][0]["points"] = 30
        call_command("leaguetables_to_database")

        self.assertEqual(EplLeagueTable.objects.count(), 1)
        self.assertEqual(EplLeagueTable.objects.get().points, "30")
        self.assertEqual(EplSeasonDetails.objects.count(), 1)
