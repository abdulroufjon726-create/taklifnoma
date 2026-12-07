# Taklifnomaga rasm va jamoa albomi (mehmon rasmlari).

import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("invitations", "0006_keepaliveping"),
    ]

    operations = [
        migrations.AddField(
            model_name="invitation",
            name="photo",
            field=models.TextField(blank=True, default=""),
        ),
        migrations.AddField(
            model_name="invitation",
            name="photo_position",
            field=models.CharField(default="bottom", max_length=20),
        ),
        migrations.AddField(
            model_name="invitation",
            name="photo_round",
            field=models.CharField(default="md", max_length=10),
        ),
        migrations.AddField(
            model_name="invitation",
            name="photo_size",
            field=models.CharField(default="md", max_length=10),
        ),
        migrations.AddField(
            model_name="invitation",
            name="guest_photos",
            field=models.BooleanField(default=False),
        ),
        migrations.AddField(
            model_name="invitation",
            name="guest_photo_round",
            field=models.CharField(default="full", max_length=10),
        ),
        migrations.CreateModel(
            name="InvitationPhoto",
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
                ("image", models.TextField()),
                ("thumb", models.TextField(blank=True, default="")),
                ("author", models.CharField(blank=True, default="", max_length=60)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                (
                    "invitation",
                    models.ForeignKey(
                        on_delete=django.db.models.deletion.CASCADE,
                        related_name="photos",
                        to="invitations.invitation",
                    ),
                ),
            ],
            options={
                "ordering": ["-created_at"],
            },
        ),
    ]
