from django.shortcuts import get_object_or_404
from ninja import Router
from .models import BundLeagueTable, BundSeasonDetails, BundTeam, BundMatch
from .schema import (
    BundLeagueTableSchemaIn,
    BundLeagueTableSchemaOut,
    BundSeasonDetailsSchemaIn,
    BundSeasonDetailsSchemaOut,
    BundTeamSchemaOut,
    BundMatchSchemaOut,
)


router = Router(tags=["bund"])


@router.get("/leaguestatus_bund", response=list[BundLeagueTableSchemaOut])
def list_Bund_table(request):
    return BundLeagueTable.objects.all()



@router.get("/bundseason_details", response=list[BundSeasonDetailsSchemaOut])
def list_Bund_table(request):
    return BundSeasonDetails.objects.all()


@router.get("/teams", response=list[BundTeamSchemaOut])
def list_bund_teams(request):
    return BundTeam.objects.order_by("name")


@router.get("/matches", response=list[BundMatchSchemaOut])
def list_bund_matches(request):
    return BundMatch.objects.select_related("home_team", "away_team").order_by("utc_date")


