"""
Migration: add slug_ru to Product.

Strategy — three steps to avoid UNIQUE constraint on empty default:
  1. Add slug_ru as nullable (no unique yet).
  2. RunPython: populate slug_ru for every existing row via transliteration.
  3. Alter to non-nullable + unique.
"""

from django.db import migrations, models


# ---------------------------------------------------------------------------
# Transliteration table (duplicated here so the migration is self-contained)
# ---------------------------------------------------------------------------
_CYR_TO_LAT = str.maketrans({
    'а':'a','б':'b','в':'v','г':'g','д':'d','е':'e','ё':'yo','ж':'zh',
    'з':'z','и':'i','й':'y','к':'k','л':'l','м':'m','н':'n','о':'o',
    'п':'p','р':'r','с':'s','т':'t','у':'u','ф':'f','х':'kh','ц':'ts',
    'ч':'ch','ш':'sh','щ':'sch','ъ':'','ы':'y','ь':'','э':'e','ю':'yu',
    'я':'ya',
    'А':'A','Б':'B','В':'V','Г':'G','Д':'D','Е':'E','Ё':'Yo','Ж':'Zh',
    'З':'Z','И':'I','Й':'Y','К':'K','Л':'L','М':'M','Н':'N','О':'O',
    'П':'P','Р':'R','С':'S','Т':'T','У':'U','Ф':'F','Х':'Kh','Ц':'Ts',
    'Ч':'Ch','Ш':'Sh','Щ':'Sch','Ъ':'','Ы':'Y','Ь':'','Э':'E','Ю':'Yu',
    'Я':'Ya',
})


def _transliterate_ru(text):
    return text.translate(_CYR_TO_LAT)


def populate_slug_ru(apps, schema_editor):
    from django.utils.text import slugify

    Product = apps.get_model('products', 'Product')
    used = set()

    for product in Product.objects.order_by('pk'):
        base = _transliterate_ru(product.name or product.name_en or '')
        candidate = slugify(base) or f'product-ru-{product.pk}'

        # Ensure uniqueness within this migration pass
        slug_ru = candidate
        counter = 1
        while slug_ru in used:
            slug_ru = f'{candidate}-{counter}'
            counter += 1
        used.add(slug_ru)

        product.slug_ru = slug_ru
        product.save(update_fields=['slug_ru'])


def unpopulate_slug_ru(apps, schema_editor):
    Product = apps.get_model('products', 'Product')
    Product.objects.update(slug_ru='')


class Migration(migrations.Migration):

    dependencies = [
        ('products', '0004_alter_category_options_alter_product_options_and_more'),
    ]

    operations = [
        # Step 1: alter existing slug label only
        migrations.AlterField(
            model_name='product',
            name='slug',
            field=models.SlugField(blank=True, unique=True, verbose_name='Slug (EN)'),
        ),

        # Step 2: add slug_ru as nullable/non-unique so existing rows get ''
        migrations.AddField(
            model_name='product',
            name='slug_ru',
            field=models.SlugField(
                blank=True, null=True,
                help_text='Авто-генерируется из русского названия. Используется в URL при активном языке RU.',
                verbose_name='Slug (RU)',
            ),
        ),

        # Step 3: populate slug_ru for all existing rows
        migrations.RunPython(populate_slug_ru, reverse_code=unpopulate_slug_ru),

        # Step 4: make unique + non-nullable now that every row has a value
        migrations.AlterField(
            model_name='product',
            name='slug_ru',
            field=models.SlugField(
                blank=True, unique=True,
                help_text='Авто-генерируется из русского названия. Используется в URL при активном языке RU.',
                verbose_name='Slug (RU)',
            ),
        ),
    ]
