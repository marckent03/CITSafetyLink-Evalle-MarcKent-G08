from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy
from .models import IncidentReport
from .forms import IncidentReportForm

# READ: List all reports (Users see their own, Security sees all)
class ReportListView(LoginRequiredMixin, ListView):
    model = IncidentReport
    template_name = 'reports/report_list.html'
    context_object_name = 'reports'

    def get_queryset(self):
        user = self.request.user
        # Make sure 'Security/Admin' matches exactly what is in your CustomUser role choices
        if user.role == 'security': 
            return IncidentReport.objects.all().order_by('-created_at')
        return IncidentReport.objects.filter(reporter=user).order_by('-created_at')

# CREATE: Submit a new report
class ReportCreateView(LoginRequiredMixin, CreateView):
    model = IncidentReport
    form_class = IncidentReportForm
    template_name = 'reports/report_form.html'
    success_url = reverse_lazy('report_list')

    def form_valid(self, form):
        form.instance.reporter = self.request.user # Link to logged-in user
        return super().form_valid(form)

# UPDATE: Security/Admin can update the status
class ReportUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = IncidentReport
    fields = ['status'] # Only allow updating the status
    template_name = 'reports/report_form.html'
    success_url = reverse_lazy('report_list')

    def test_func(self):
        # Only Security/Admin can update
        return self.request.user.role == 'security'

# DELETE: Users can delete their own pending reports, Admin can delete anything
class ReportDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = IncidentReport
    template_name = 'reports/report_confirm_delete.html'
    success_url = reverse_lazy('report_list')

    def test_func(self):
        report = self.get_object()
        if self.request.user.role == 'security':
            return True
        return self.request.user == report.reporter and report.status == 'Pending'