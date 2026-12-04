from django.db import migrations, models

class Migration(migrations.Migration):
    dependencies = [('home', '0001_initial')]
    operations = [migrations.CreateModel(name='Board', fields=[
        ('bno', models.AutoField(primary_key=True, serialize=False)),
        ('category', models.CharField(max_length=30)),
        ('nickname', models.CharField(max_length=30)),
        ('btitle', models.CharField(max_length=200)),
        ('bcontent', models.TextField()),
        ('bdate', models.DateTimeField(auto_now_add=True)),
    ])]
