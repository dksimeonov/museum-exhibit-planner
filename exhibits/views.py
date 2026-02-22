from django.shortcuts import get_object_or_404, redirect, render

from .forms import ExhibitCreateForm, ExhibitEditForm, ExhibitDeleteForm
from .models import Exhibit


def exhibit_list(request):
    status = request.GET.get("status")
    exhibits = Exhibit.objects.prefetch_related("curators").all()

    if status in {Exhibit.STATUS_DRAFT, Exhibit.STATUS_OPEN, Exhibit.STATUS_CLOSED}:
        exhibits = exhibits.filter(status=status)

    exhibits = exhibits.order_by("-created_at", "title")
    return render(request, "exhibits/list.html", {"exhibits": exhibits, "status": status})


def exhibit_detail(request, pk):
    exhibit = get_object_or_404(
        Exhibit.objects.prefetch_related("curators", "items__artifact"),
        pk=pk,
    )
    items = exhibit.items.select_related("artifact").all()
    return render(request, "exhibits/detail.html", {"exhibit": exhibit, "items": items})


def exhibit_create(request):
    if request.method == "POST":
        form = ExhibitCreateForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("exhibits:list")
    else:
        form = ExhibitCreateForm()

    return render(request, "exhibits/create.html", {"form": form})


def exhibit_edit(request, pk):
    exhibit = get_object_or_404(Exhibit, pk=pk)

    if request.method == "POST":
        form = ExhibitEditForm(request.POST, instance=exhibit)
        if form.is_valid():
            form.save()
            return redirect("exhibits:detail", pk=exhibit.pk)
    else:
        form = ExhibitEditForm(instance=exhibit)

    return render(request, "exhibits/edit.html", {"form": form, "exhibit": exhibit})


def exhibit_delete(request, pk):
    exhibit = get_object_or_404(Exhibit, pk=pk)

    if request.method == "POST":
        exhibit.delete()
        return redirect("exhibits:list")

    form = ExhibitDeleteForm(instance=exhibit)
    return render(request, "exhibits/delete_confirm.html", {"form": form, "exhibit": exhibit})







