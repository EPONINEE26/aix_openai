from django.db import migrations

# 게시판 테이블 누락 확인 및 복구
def repair_board(apps, schema_editor):
    Board = apps.get_model('home', 'Board')
    if Board._meta.db_table not in schema_editor.connection.introspection.table_names():
        schema_editor.create_model(Board)

class Migration(migrations.Migration):
    dependencies = [('home', '0002_board')]
    operations = [migrations.RunPython(repair_board, migrations.RunPython.noop)]
