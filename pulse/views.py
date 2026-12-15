from datetime import timedelta

from django.db.models import Count, Q
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from .forms import IssueForm
from .models import Category, Issue


def dashboard(request):
    issues = Issue.objects.select_related("category")
    now = timezone.now()
    category_counts = Category.objects.annotate(issue_count=Count("issues")).filter(issue_count__gt=0)
    context = {
        "total_issues": issues.count(),
        "open_issues": issues.filter(status=Issue.Status.OPEN).count(),
        "in_progress_issues": issues.filter(status=Issue.Status.IN_PROGRESS).count(),
        "resolved_issues": issues.filter(status__in=[Issue.Status.RESOLVED, Issue.Status.CLOSED]).count(),
        "recent_issues": issues[:6],
        "category_counts": category_counts,
        "new_this_month": issues.filter(created_at__gte=now - timedelta(days=30)).count(),
    }
    return render(request, "pulse/dashboard.html", context)


def issue_list(request):
    issues = Issue.objects.select_related("category")
    status = request.GET.get("status")
    category = request.GET.get("category")
    search = request.GET.get("q")
    if status:
        issues = issues.filter(status=status)
    if category:
        issues = issues.filter(category__slug=category)
    if search:
        issues = issues.filter(Q(title__icontains=search) | Q(location__icontains=search))
    return render(request, "pulse/issue_list.html", {
        "issues": issues,
        "categories": Category.objects.all(),
        "status_choices": Issue.Status.choices,
        "active_status": status,
        "active_category": category,
    })


def issue_create(request):
    if request.method == "POST":
        form = IssueForm(request.POST, request.FILES)
        if form.is_valid():
            issue = form.save()
            return redirect(issue)
    else:
        form = IssueForm()
    return render(request, "pulse/issue_form.html", {"form": form})


def issue_detail(request, pk):
    issue = get_object_or_404(Issue.objects.select_related("category"), pk=pk)
    if request.method == "POST" and request.POST.get("status"):
        issue.status = request.POST["status"]
        issue.resolved_at = timezone.now() if issue.status in [Issue.Status.RESOLVED, Issue.Status.CLOSED] else None
        issue.save(update_fields=["status", "resolved_at", "updated_at"])
    return render(request, "pulse/issue_detail.html", {"issue": issue})
