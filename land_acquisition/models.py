
from django.db import models


class AcquisitionProject(models.Model):

    STATUS_CHOICES = [
        ('Planning', 'Planning'),
        ('In Progress', 'In Progress'),
        ('Completed', 'Completed'),
        ('Delayed', 'Delayed'),
    ]

    project_name = models.CharField(max_length=200)
    district = models.CharField(max_length=100)
    state = models.CharField(max_length=100)

    total_parcels = models.PositiveIntegerField()
    acquired_parcels = models.PositiveIntegerField(default=0)
    pending_approvals = models.PositiveIntegerField(default=0)

    planned_duration_days = models.PositiveIntegerField()
    elapsed_days = models.PositiveIntegerField(default=0)

    status = models.CharField(
        max_length=30,
        choices=STATUS_CHOICES,
        default='Planning'
    )

    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    @property
    def progress_percent(self):
        if self.total_parcels == 0:
            return 0

        return round(
            (self.acquired_parcels / self.total_parcels) * 100, 2
        )

    @property
    def risk_score(self):
        progress = min(self.progress_percent, 100)

        expected_progress = 0
        if self.planned_duration_days > 0:
            expected_progress = min(
                (self.elapsed_days / self.planned_duration_days) * 100,
                100
            )

        schedule_gap = max(expected_progress - progress, 0)

        approval_risk = 0
        if self.total_parcels > 0:
            approval_risk = min(
                (self.pending_approvals / self.total_parcels) * 100,
                100
            )

        completion_risk = 100 - progress

        score = (
            0.50 * schedule_gap +
            0.30 * approval_risk +
            0.20 * completion_risk
        )

        return round(min(score, 100), 2)

    @property
    def risk_level(self):
        score = self.risk_score

        if score >= 65:
            return 'High'
        elif score >= 35:
            return 'Medium'
        return 'Low'

    def __str__(self):
        return self.project_name
    @property
    def remaining_duration_days(self):
        return max(
            self.planned_duration_days - self.elapsed_days,
            0
        )