from django.db import migrations, models


def split_names(apps, schema_editor):
    Student = apps.get_model('students', 'Student')
    database = schema_editor.connection.alias
    for record in Student.objects.using(database).all().iterator():
        parts = record.first_name.strip().split(maxsplit=1)
        record.first_name = parts[0] if parts else ''
        record.last_name = parts[1] if len(parts) > 1 else ''
        record.save(using=database, update_fields=['first_name', 'last_name'])


def join_names(apps, schema_editor):
    Student = apps.get_model('students', 'Student')
    database = schema_editor.connection.alias
    for record in Student.objects.using(database).all().iterator():
        full_name = f"{record.first_name} {record.last_name}".strip()
        if len(full_name) > 100:
            raise ValueError('Cannot reverse name split: a full name exceeds 100 characters.')
        record.first_name = full_name
        record.save(using=database, update_fields=['first_name'])


class Migration(migrations.Migration):
    dependencies = [('students', '0002_student_email')]

    operations = [
        migrations.RenameField(
            model_name='student', old_name='name', new_name='first_name',
        ),
        migrations.AddField(
            model_name='student', name='last_name',
            field=models.CharField(default='', max_length=100),
            preserve_default=False,
        ),
        migrations.RunPython(split_names, join_names),
    ]
