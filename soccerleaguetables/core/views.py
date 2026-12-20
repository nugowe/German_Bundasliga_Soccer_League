from django.http import HttpResponse
from django.shortcuts import render
from datetime import datetime, time, timedelta

from django.utils import timezone

from .models import BundLeagueTable, BundSeasonDetails, BundTeam, BundMatch

# Create your views here.
def index(request):
    return render(request, "core/bundasliga.html")


def season_countdown(request):
    """Return the HTMX fragment showing days left in the current season."""
    season = BundSeasonDetails.objects.order_by("-end_date").first()
    season_end = (
        datetime.combine(
            datetime.fromisoformat(season.end_date).date(),
            time.max,
            tzinfo=timezone.get_current_timezone(),
        )
        if season and season.end_date
        else datetime.fromisoformat("2026-05-16T23:59:59+00:00")
    )
    remaining = season_end - timezone.now()

    if remaining.total_seconds() <= 0:
        days = hours = minutes = seconds = 0
    else:
        total_seconds = int(remaining.total_seconds())
        days, remainder = divmod(total_seconds, 86400)
        hours, remainder = divmod(remainder, 3600)
        minutes, seconds = divmod(remainder, 60)

    return HttpResponse(
        f'''<div id="season-countdown" class="card mx-auto w-fit border border-primary/20 bg-base-100 shadow-lg"
                    hx-get="/season-countdown/" hx-trigger="every 1s" hx-swap="outerHTML">
                <div class="card-body items-center gap-4 px-6 py-5 text-center sm:px-8">
                    <span class="text-sm font-extrabold uppercase tracking-[0.18em] text-primary">Time left in the current season</span>
                    <div class="grid grid-flow-col auto-cols-max gap-3 text-center">
                        <div class="flex flex-col rounded-xl bg-primary/10 px-3 py-2">
                            <span class="font-mono text-4xl font-black leading-none text-base-content sm:text-5xl">{days:02d}</span>
                            <span class="mt-1 text-[0.65rem] font-bold uppercase tracking-widest text-base-content/60">days</span>
                        </div>
                        <div class="flex flex-col rounded-xl bg-primary/10 px-3 py-2">
                            <span class="font-mono text-4xl font-black leading-none text-base-content sm:text-5xl">{hours:02d}</span>
                            <span class="mt-1 text-[0.65rem] font-bold uppercase tracking-widest text-base-content/60">hours</span>
                        </div>
                        <div class="flex flex-col rounded-xl bg-primary/10 px-3 py-2">
                            <span class="font-mono text-4xl font-black leading-none text-base-content sm:text-5xl">{minutes:02d}</span>
                            <span class="mt-1 text-[0.65rem] font-bold uppercase tracking-widest text-base-content/60">minutes</span>
                        </div>
                        <div class="flex flex-col rounded-xl bg-primary/10 px-3 py-2">
                            <span class="font-mono text-4xl font-black leading-none text-base-content sm:text-5xl">{seconds:02d}</span>
                            <span class="mt-1 text-[0.65rem] font-bold uppercase tracking-widest text-base-content/60">seconds</span>
                        </div>
                    </div>
                </div>
            </div>'''
    )


def standings(request):
    """Render the complete Bundesliga standings page for HTMX navigation."""
    table = BundLeagueTable.objects.order_by("position")
    return render(request, "core/standings_page.html", {"standings": table})


def teams(request):
    return render(request, "core/teams.html", {"teams": BundTeam.objects.order_by("name")})


def matches(request):
    return render(
        request,
        "core/matches.html",
        {"matches": BundMatch.objects.select_related("home_team", "away_team")},
    )
