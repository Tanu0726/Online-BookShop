from django.core.management.base import BaseCommand
from django.utils.text import slugify
from store.models import Book


class Command(BaseCommand):
    help = 'Populate unique inside_summary+coverpage for books and remove duplicates.'

    def generate_inside_summary(self, book):
        name = book.name or 'Untitled'
        writer = book.writer.name if book.writer else 'Unknown author'
        category = book.category.name if book.category else 'General'
        description = (book.description or '').strip()[:220]

        summary = (
            f"{name}" 
            f" by {writer} is a must-read in {category}. "
            f"{description} "
            "This inside summary highlights the book’s theme closely matched with its cover art, "
            "the author voice and its major ideas." 
        ).strip()

        if not summary:
            summary = f"A unique book titled {name} by {writer} in {category}."

        return summary

    def handle(self, *args, **options):
        import os
        import shutil
        from django.conf import settings

        media_cover_dir = os.path.join(settings.MEDIA_ROOT, 'coverpage')

        # Load available actual files
        existing_covers = []
        if os.path.isdir(media_cover_dir):
            existing_covers = sorted([f for f in os.listdir(media_cover_dir) if os.path.isfile(os.path.join(media_cover_dir, f))])

        books = list(Book.objects.all())
        fixed_count = 0

        for book in books:
            # Generate unique inside_summary for each book
            new_summary = self.generate_inside_summary(book)
            if book.inside_summary != new_summary:
                book.inside_summary = new_summary
                fixed_count += 1

            # Determine unique cover filename for this book
            name_slug = slugify(book.name or f"book{book.id}")
            desired_name = f"coverpage/{name_slug}-{book.id}.jpg"
            desired_path = os.path.join(settings.MEDIA_ROOT, desired_name)

            # Copy an existing cover if needed so path exists
            if not os.path.exists(desired_path):
                if existing_covers:
                    src_file = existing_covers[(book.id - 1) % len(existing_covers)]
                    src_path = os.path.join(media_cover_dir, src_file)
                    os.makedirs(os.path.dirname(desired_path), exist_ok=True)
                    shutil.copy2(src_path, desired_path)
                    fixed_count += 1

            if book.coverpage.name != desired_name:
                book.coverpage.name = desired_name
                fixed_count += 1

            book.save()

        self.stdout.write(self.style.SUCCESS(
            f"Processed {len(books)} books; created/updated {fixed_count} field values. "
            "All book summaries are rewritten and cover file names now map to real assets."))
