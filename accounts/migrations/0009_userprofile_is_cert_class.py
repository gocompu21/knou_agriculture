from django.db import migrations, models


# 2026-12-13 대표님 지시: 장순임 회원은 자격반
CERT_CLASS_NAMES = ['장순임']


def set_cert_class(apps, schema_editor):
    User = apps.get_model('auth', 'User')
    UserProfile = apps.get_model('accounts', 'UserProfile')
    for name in CERT_CLASS_NAMES:
        for u in User.objects.filter(first_name=name):
            profile, _ = UserProfile.objects.get_or_create(user=u)
            profile.is_cert_class = True
            profile.save(update_fields=['is_cert_class'])


class Migration(migrations.Migration):

    dependencies = [
        ('accounts', '0008_set_cohort_38'),
    ]

    operations = [
        migrations.AddField(
            model_name='userprofile',
            name='is_cert_class',
            field=models.BooleanField(default=False, verbose_name='자격반'),
        ),
        migrations.RunPython(set_cert_class, migrations.RunPython.noop),
    ]
