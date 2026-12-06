# Generated manually

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("core", "0002_sitesettings_site_description_en_and_more"),
    ]

    operations = [
        migrations.AddField(
            model_name="sitesettings",
            name="og_image",
            field=models.ImageField(
                blank=True,
                help_text="Social media paylaşım şəkli. Tövsiyə: 1200×630px. PNG/JPG.",
                upload_to="site/",
                verbose_name="OG Image (Open Graph)",
            ),
        ),
    ]
