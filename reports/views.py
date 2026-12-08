from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.messages.views import SuccessMessageMixin
from django.db.models import Q
from django.urls import reverse_lazy
from .models import IncidentReport
from .forms import IncidentReportForm

# READ: List all reports (Optimized with select_related)
class ReportListView(LoginRequiredMixin, ListView):
    model = IncidentReport
    template_name = 'reports/report_list.html'
    context_object_name = 'reports'

    def get_queryset(self):
        user = self.request.user
        if user.role == 'security': 
            return IncidentReport.objects.select_related('reporter').all().order_by('-created_at')
        
        return IncidentReport.objects.select_related('reporter').filter(
            Q(reporter=user) | Q(is_public=True)
        ).order_by('-created_at')

# CREATE: Submit a new report
class ReportCreateView(LoginRequiredMixin, SuccessMessageMixin, CreateView): # <--- Added SuccessMessageMixin
    model = IncidentReport
    form_class = IncidentReportForm
    template_name = 'reports/report_form.html'
    success_url = reverse_lazy('report_list')
    success_message = "Incident report filed successfully!" # <--- Added

    def form_valid(self, form):
        form.instance.reporter = self.request.user
        return super().form_valid(form)

# UPDATE: Security/Admin can update the status
class ReportUpdateView(LoginRequiredMixin, UserPassesTestMixin, SuccessMessageMixin, UpdateView): # <--- Added SuccessMessageMixin
    model = IncidentReport
    fields = ['status', 'is_public']  # Allow security/admin to update status and visibility
    template_name = 'reports/report_form.html'
    success_url = reverse_lazy('report_list')
    success_message = "Report status updated successfully!" # <--- Added

    def test_func(self):
        return self.request.user.role == 'security'

# DELETE: Users can delete their own pending reports
class ReportDeleteView(LoginRequiredMixin, UserPassesTestMixin, SuccessMessageMixin, DeleteView): # <--- Added SuccessMessageMixin
    model = IncidentReport
    template_name = 'reports/report_confirm_delete.html'
    success_url = reverse_lazy('report_list')
    success_message = "Report deleted successfully!" # <--- Added

    def test_func(self):
        report = self.get_object()
        if self.request.user.role == 'security':
            return True
        return self.request.user == report.reporter and report.status == 'Pending'