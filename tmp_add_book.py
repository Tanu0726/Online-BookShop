from store.models import Category, Writer, Book
c, _ = Category.objects.get_or_create(name='Computer Science', slug='computer-science', defaults={'icon':'category/default.jpg'})
w, _ = Writer.objects.get_or_create(name='Geeks for Geeks', slug='geeks-for-geeks', defaults={'bio':'Python learning author','pic':'writer/default.jpg'})
b, created = Book.objects.update_or_create(
    name='Python Textbooks Collection',
    defaults={
        'writer': w,
        'category': c,
        'slug': 'python-textbooks-collection',
        'price': 499,
        'stock': 50,
        'coverpage': 'coverpage/9780316517911_p0_v2_s550x406.jpg',
        'bookpage': 'bookpage/3319d359cd74_60521-1_0SJsLRF.png',
        'description': 'Python textbooks collection; source link: https://www.bing.com/images/search?q=python+textbooks',
        'status': 0,
    }
)
print('created' if created else 'updated', b.id, b.name)
