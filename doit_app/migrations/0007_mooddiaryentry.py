from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("doit_app", "0006_projectfolder_savedlist_project_folder"),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name="MoodDiaryEntry",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True,
                        primary_key=True,
                        serialize=False,
                        verbose_name="ID",
                    ),
                ),
                ("entry_date", models.DateField()),
                ("sleep_hours", models.PositiveSmallIntegerField(blank=True, null=True)),
                ("sleep_quality", models.PositiveSmallIntegerField(blank=True, null=True)),
                ("showered", models.BooleanField(default=False)),
                ("changed_clothes", models.BooleanField(default=False)),
                ("brushed_teeth", models.BooleanField(default=False)),
                (
                    "appetite",
                    models.CharField(
                        blank=True,
                        choices=[
                            ("normal", "Normal"),
                            ("reduced", "Reduced"),
                            ("increased", "Increased"),
                        ],
                        default="",
                        max_length=20,
                    ),
                ),
                ("energy", models.PositiveSmallIntegerField(blank=True, null=True)),
                ("task_initiation", models.BooleanField(default=False)),
                (
                    "thought_pattern",
                    models.CharField(
                        blank=True,
                        choices=[
                            ("normal", "Normal"),
                            ("rumination", "Increased Rumination"),
                            ("selfcritical", "Self-Critical"),
                            ("hopeless", "Hopeless"),
                        ],
                        default="",
                        max_length=20,
                    ),
                ),
                ("suicidal_thoughts", models.BooleanField(default=False)),
                ("updated_at", models.DateTimeField(auto_now=True)),
                (
                    "user",
                    models.ForeignKey(
                        on_delete=models.deletion.CASCADE,
                        related_name="mood_diary_entries",
                        to=settings.AUTH_USER_MODEL,
                    ),
                ),
            ],
            options={
                "ordering": ["-entry_date", "-updated_at"],
                "unique_together": {("user", "entry_date")},
            },
        ),
    ]
