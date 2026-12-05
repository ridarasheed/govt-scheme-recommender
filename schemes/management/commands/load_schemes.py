import pandas as pd
from django.core.management.base import BaseCommand
from schemes.models import Scheme


class Command(BaseCommand):
    help = "Load government schemes from cleaned CSV into database"

    def handle(self, *args, **kwargs):
        file_path = 'data/cleaned_schemes.csv'

        self.stdout.write(self.style.WARNING(f"Loading data from {file_path} ..."))

        try:
            df = pd.read_csv(file_path, encoding='utf-8', low_memory=False)
        except FileNotFoundError:
            self.stdout.write(self.style.ERROR("cleaned_schemes.csv not found in data/ folder"))
            return

        total_rows = len(df)
        created_count = 0
        updated_count = 0

        for _, row in df.iterrows():
            scheme, created = Scheme.objects.update_or_create(
                slug=str(row.get('slug', '')).strip(),
                defaults={
                    'scheme_name': str(row.get('scheme_name', '')).strip(),
                    'short_title': str(row.get('short_title', '')).strip(),
                    'level': str(row.get('level', '')).strip(),
                    'state': str(row.get('state', '')).strip(),
                    'ministry': str(row.get('ministry', '')).strip(),
                    'department': str(row.get('department', '')).strip(),
                    'beneficiary_type': str(row.get('beneficiary_type', '')).strip(),
                    'target_beneficiaries': str(row.get('target_beneficiaries', '')).strip(),
                    'benefit_type': str(row.get('benefit_type', '')).strip(),
                    'categories': str(row.get('categories', '')).strip(),
                    'sub_categories': str(row.get('sub_categories', '')).strip(),
                    'tags': str(row.get('tags', '')).strip(),
                    'brief_description': str(row.get('brief_description', '')).strip(),
                    'detailed_description': str(row.get('detailed_description', '')).strip(),
                    'benefits': str(row.get('benefits', '')).strip(),
                    'eligibility': str(row.get('eligibility', '')).strip(),
                    'exclusions': str(row.get('exclusions', '')).strip(),
                    'application_mode': str(row.get('application_mode', '')).strip(),
                    'application_process': str(row.get('application_process', '')).strip(),
                    'documents_required': str(row.get('documents_required', '')).strip(),
                    'references': str(row.get('references', '')).strip(),
                    'scheme_open_date': str(row.get('scheme_open_date', '')).strip(),
                    'scheme_close_date': str(row.get('scheme_close_date', '')).strip(),
                    'dbt_scheme': str(row.get('dbt_scheme', '')).strip(),
                    'faq_count': self.safe_int(row.get('faq_count', 0)),
                    'source_url': str(row.get('source_url', '')).strip(),
                }
            )

            if created:
                created_count += 1
            else:
                updated_count += 1

        self.stdout.write(self.style.SUCCESS(
            f"\n✅ Import completed!\n"
            f"Total rows in CSV: {total_rows}\n"
            f"Created: {created_count}\n"
            f"Updated: {updated_count}"
        ))

    def safe_int(self, value):
        try:
            if pd.isna(value):
                return 0
            return int(value)
        except (ValueError, TypeError):
            return 0