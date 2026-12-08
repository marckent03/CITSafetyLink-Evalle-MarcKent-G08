from django.test import TestCase
from django.urls import reverse
from accounts.models import CustomUser
from .models import IncidentReport

class IncidentReportTests(TestCase):
    def setUp(self):
        # Create users
        self.student = CustomUser.objects.create_user(username='student1', password='password123', role='student')
        self.security = CustomUser.objects.create_user(username='security1', password='password123', role='security')
        # Create a report
        self.report = IncidentReport.objects.create(
            reporter=self.student, title='Test Report', description='Test Desc', location='Test Loc', status='Pending'
        )

    # 1. Valid Input
    def test_create_report_valid(self):
        self.client.login(username='student1', password='password123')
        response = self.client.post(reverse('report_create'), {
            'title': 'New Hazard', 'description': 'Wet floor', 'location': 'Lobby'
        })
        self.assertEqual(response.status_code, 302) # Redirect on success
        self.assertEqual(IncidentReport.objects.count(), 2)

    # 2. Invalid Input (Missing title)
    def test_create_report_invalid(self):
        self.client.login(username='student1', password='password123')
        response = self.client.post(reverse('report_create'), {
            'title': '', 'description': 'Wet floor', 'location': 'Lobby'
        })
        self.assertEqual(response.status_code, 200) # Stays on page with errors
        self.assertEqual(IncidentReport.objects.count(), 1) # Did not save

    # 3. Login Required for List
    def test_login_required(self):
        response = self.client.get(reverse('report_list'))
        self.assertEqual(response.status_code, 302) # Redirects to login
        self.assertIn('/login/', response.url)

    # 4. Blocked Access: Student cannot update status
    def test_student_cannot_update_status(self):
        self.client.login(username='student1', password='password123')
        response = self.client.post(reverse('report_update', args=[self.report.pk]), {'status': 'Resolved'})
        self.assertEqual(response.status_code, 403) # Forbidden

    # 5. Security can update status
    def test_security_can_update_status(self):
        self.client.login(username='security1', password='password123')
        response = self.client.post(reverse('report_update', args=[self.report.pk]), {'status': 'Resolved'})
        self.assertEqual(response.status_code, 302)
        self.report.refresh_from_db()
        self.assertEqual(self.report.status, 'Resolved')

    # 6. Student cannot view another student's PRIVATE report
    def test_student_cannot_view_others_private_reports(self):
        other_student = CustomUser.objects.create_user(username='student2', password='password123', role='student')
        self.client.login(username='student2', password='password123')
        response = self.client.get(reverse('report_list'))
        self.assertNotContains(response, 'Test Report') # Cannot see student1's private report

    # 6b. Student CAN view another student's PUBLIC report
    def test_student_can_view_others_public_reports(self):
        self.report.is_public = True
        self.report.save()
        other_student = CustomUser.objects.create_user(username='student2', password='password123', role='student')
        self.client.login(username='student2', password='password123')
        response = self.client.get(reverse('report_list'))
        self.assertContains(response, 'Test Report') # Can see the public report

    # 7. Student can delete their own Pending report
    def test_student_can_delete_own_pending_report(self):
        self.client.login(username='student1', password='password123')
        response = self.client.post(reverse('report_delete', args=[self.report.pk]))
        self.assertEqual(response.status_code, 302)
        self.assertEqual(IncidentReport.objects.count(), 0)

    # 8. Student cannot delete an Investigating report
    def test_student_cannot_delete_non_pending(self):
        self.report.status = 'Investigating'
        self.report.save()
        self.client.login(username='student1', password='password123')
        response = self.client.post(reverse('report_delete', args=[self.report.pk]))
        self.assertEqual(response.status_code, 403) # Forbidden