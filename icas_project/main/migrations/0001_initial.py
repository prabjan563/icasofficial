from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True
    dependencies = []

    operations = [
        migrations.CreateModel(
            name='Notice',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('title', models.CharField(max_length=300)),
                ('description', models.TextField()),
                ('date_posted', models.DateField(auto_now_add=True)),
                ('is_important', models.BooleanField(default=False)),
                ('file', models.FileField(blank=True, null=True, upload_to='notices/')),
            ],
            options={'ordering': ['-date_posted']},
        ),
        migrations.CreateModel(
            name='Download',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('title', models.CharField(max_length=300)),
                ('description', models.TextField(blank=True)),
                ('category', models.CharField(
                    choices=[('form', 'Forms'), ('report', 'Reports'), ('brochure', 'Brochures'), ('publication', 'Publications'), ('other', 'Other')],
                    default='other', max_length=50)),
                ('file', models.FileField(upload_to='downloads/')),
                ('date_uploaded', models.DateField(auto_now_add=True)),
                ('download_count', models.IntegerField(default=0)),
            ],
            options={'ordering': ['-date_uploaded']},
        ),
        migrations.CreateModel(
            name='ContactMessage',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=200)),
                ('email', models.EmailField(max_length=254)),
                ('phone', models.CharField(blank=True, max_length=20)),
                ('subject', models.CharField(max_length=300)),
                ('message', models.TextField()),
                ('submitted_at', models.DateTimeField(auto_now_add=True)),
                ('is_read', models.BooleanField(default=False)),
            ],
            options={'ordering': ['-submitted_at']},
        ),
    ]