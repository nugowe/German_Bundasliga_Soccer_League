from celery import shared_task
from django.core.management import call_command


@shared_task
def fetch_latest_epl_league_data():
    call_command('leaguetables_to_database')

    return "EPL league data fetched and stored in the database successfully."


@shared_task
def fetch_latest_bundesliga_data():
    call_command('bundesliga_to_database')

    return "Bundesliga teams and matches fetched and stored in the database successfully."
