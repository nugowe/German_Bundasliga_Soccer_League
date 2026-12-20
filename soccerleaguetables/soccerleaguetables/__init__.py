# This will make sure the app is always imported when
# Django starts so that shared_task will use this app.
try:
    from .celery import app as celery_app
except ModuleNotFoundError:
    # Allow Django's web process to run when the optional Celery dependency
    # is not installed. Celery workers still require the celery package.
    celery_app = None

__all__ = ('celery_app',)
