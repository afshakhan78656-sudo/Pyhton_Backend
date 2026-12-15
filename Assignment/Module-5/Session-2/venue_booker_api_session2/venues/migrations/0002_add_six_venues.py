from django.db import migrations

def add_venues(apps, schema_editor):
    Venue = apps.get_model("venues", "Venue")
    records = [
        ("Royal Celebration Hall", "Ahmedabad", "HALL", 300, "45000.00", False),
        ("Green Garden Lawn", "Jaipur", "LAWN", 500, "60000.00", True),
        ("Skyline Terrace", "Mumbai", "TERRACE", 150, "35000.00", True),
        ("Ganga View Banquet", "Varanasi", "HALL", 250, "30000.00", False),
        ("Lotus Wedding Lawn", "New Delhi", "LAWN", 600, "75000.00", True),
        ("Bengaluru Grand Hall", "Bengaluru", "HALL", 400, "55000.00", False),
    ]
    for name, city, venue_type, capacity, price, outdoor in records:
        Venue.objects.get_or_create(
            name=name,
            defaults={
                "city": city, "venue_type": venue_type, "capacity": capacity,
                "price_per_day": price, "is_outdoor": outdoor,
            },
        )

def remove_venues(apps, schema_editor):
    Venue = apps.get_model("venues", "Venue")
    Venue.objects.filter(name__in=[
        "Royal Celebration Hall", "Green Garden Lawn", "Skyline Terrace",
        "Ganga View Banquet", "Lotus Wedding Lawn", "Bengaluru Grand Hall"
    ]).delete()

class Migration(migrations.Migration):
    dependencies = [("venues", "0001_initial")]
    operations = [migrations.RunPython(add_venues, remove_venues)]
