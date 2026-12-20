from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("core", "0001_initial"),
    ]

    operations = [
        migrations.AddField(
            model_name="eplleaguetable",
            name="position",
            field=models.PositiveIntegerField(default=0),
            preserve_default=False,
        ),
    ]
