from django.test import TestCase

# Create your tests here.
from django.test import TestCase
from django.urls import reverse


class TimetablePageTests(TestCase):
    def test_homepage_renders_timetable_and_subjects(self):
        response = self.client.get(reverse('timetable'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'SEMESTER TIME TABLE')
        self.assertContains(response, 'Saturday')
        self.assertContains(response, 'PYTHON')
        self.assertContains(response, 'CAREER DEV')
        self.assertContains(response, 'colspan="6">LUNCH</td>')
        self.assertContains(response, '<img src="your-saveetha-logo.png"')
        self.assertLess(
            response.content.index(b'<!-- Replace the path and uncomment'),
            response.content.index(b'<h1>SEMESTER TIME TABLE</h1>'),
        )
