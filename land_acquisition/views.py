
from django.shortcuts import render, redirect, get_object_or_404
from .models import AcquisitionProject


def dashboard(request):
    projects = AcquisitionProject.objects.all().order_by('-created_at')

    total_projects = projects.count()
    completed_projects = projects.filter(status='Completed').count()
    delayed_projects = projects.filter(status='Delayed').count()

    high_risk_projects = [
        project for project in projects
        if project.risk_level == 'High'
    ]

    context = {
        'projects': projects[:5],
        'total_projects': total_projects,
        'completed_projects': completed_projects,
        'delayed_projects': delayed_projects,
        'high_risk_count': len(high_risk_projects),
        'high_risk_projects': high_risk_projects[:5],
    }

    return render(request, 'land_acquisition/dashboard.html', context)



def add_project(request):
    if request.method == 'POST':
        try:
            total = int(request.POST.get('total_parcels', 0))
            acquired = int(request.POST.get('acquired_parcels', 0))
            approvals = int(request.POST.get('pending_approvals', 0))
            planned = int(request.POST.get('planned_duration_days', 0))
            elapsed = int(request.POST.get('elapsed_days', 0))

            if (
                total <= 0 or acquired < 0
                or acquired > total
                or approvals < 0
                or planned <= 0
                or elapsed < 0
            ):
                raise ValueError

            project = AcquisitionProject(
                project_name=request.POST.get('project_name'),
                district=request.POST.get('district'),
                state=request.POST.get('state'),
                total_parcels=total,
                acquired_parcels=acquired,
                pending_approvals=approvals,
                planned_duration_days=planned,
                elapsed_days=elapsed,
                status=request.POST.get('status'),
                notes=request.POST.get('notes', '')
            )

            project.save()
            return redirect('dashboard')

        except (ValueError, TypeError):
            return render(request, 'land_acquisition/add_project.html', {
                'error': 'Please enter valid numeric values. Acquired parcels cannot exceed total parcels.'
            })

    return render(request, 'land_acquisition/add_project.html')


def project_list(request):
    projects = AcquisitionProject.objects.all().order_by('-created_at')

    return render(request, 'land_acquisition/project_list.html', {
        'projects': projects
    })


def project_detail(request, pk):
    project = get_object_or_404(AcquisitionProject, pk=pk)

    return render(request, 'land_acquisition/project_detail.html', {
        'project': project
    })

def edit_project(request, pk):
    project = get_object_or_404(AcquisitionProject, pk=pk)

    if request.method == 'POST':
        try:
            total = int(request.POST.get('total_parcels', 0))
            acquired = int(request.POST.get('acquired_parcels', 0))
            approvals = int(request.POST.get('pending_approvals', 0))
            planned = int(request.POST.get('planned_duration_days', 0))
            elapsed = int(request.POST.get('elapsed_days', 0))

            if (
                total <= 0 or acquired < 0 or acquired > total
                or approvals < 0 or planned <= 0 or elapsed < 0
            ):
                raise ValueError

            project.project_name = request.POST.get('project_name')
            project.district = request.POST.get('district')
            project.state = request.POST.get('state')
            project.total_parcels = total
            project.acquired_parcels = acquired
            project.pending_approvals = approvals
            project.planned_duration_days = planned
            project.elapsed_days = elapsed
            project.status = request.POST.get('status')
            project.notes = request.POST.get('notes', '')

            project.save()
            return redirect('project_detail', pk=project.pk)

        except (ValueError, TypeError):
            return render(request, 'land_acquisition/edit_project.html', {
                'project': project,
                'error': 'Please enter valid project values.'
            })

    return render(request, 'land_acquisition/edit_project.html', {
        'project': project
    })


def delete_project(request, pk):
    project = get_object_or_404(AcquisitionProject, pk=pk)

    if request.method == 'POST':
        project.delete()
        return redirect('project_list')

    return redirect('project_detail', pk=project.pk)

def analytics(request):
    projects = AcquisitionProject.objects.all()

    risk_counts = {
        'Low': 0,
        'Medium': 0,
        'High': 0
    }

    for project in projects:
        risk_counts[project.risk_level] += 1

    project_names = [p.project_name for p in projects]
    risk_scores = [p.risk_score for p in projects]

    average_progress = (
        sum(p.progress_percent for p in projects) / projects.count()
        if projects.exists() else 0
    )

    context = {
        'total_projects': projects.count(),
        'average_progress': round(average_progress, 2),
        'low_count': risk_counts['Low'],
        'medium_count': risk_counts['Medium'],
        'high_count': risk_counts['High'],
        'project_names': project_names,
        'risk_scores': risk_scores,
    }

    return render(request, 'land_acquisition/analytics.html', context)


    