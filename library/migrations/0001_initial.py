# Generated: Initial migration for library app with Book model

from django.db import migrations, models
import django.core.validators


class Migration(migrations.Migration):

    initial = True

    dependencies = [
    ]

    operations = [
        migrations.CreateModel(
            name='Book',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('title', models.CharField(help_text='Titre du livre', max_length=255, verbose_name='Titre')),
                ('author', models.CharField(help_text="Nom de l'auteur", max_length=255, verbose_name='Auteur')),
                ('genre', models.CharField(help_text='Genre littéraire du livre', max_length=100, verbose_name='Genre')),
                ('publication_year', models.IntegerField(
                    help_text='Année de publication (entre 1000 et l\'année courante + 10 ans)',
                    validators=[
                        django.core.validators.MinValueValidator(1000),
                        django.core.validators.MaxValueValidator(2036),  # 2026 + 10
                    ],
                    verbose_name='Année de publication'
                )),
                ('description', models.TextField(blank=True, default='', help_text='Description ou résumé du livre', verbose_name='Description')),
            ],
            options={
                'verbose_name': 'Livre',
                'verbose_name_plural': 'Livres',
                'ordering': ['-id'],
            },
        ),
    ]
