from django.shortcuts import get_object_or_404, redirect, render

from .forms import CuratorCreateForm, CuratorEditForm, CuratorDeleteForm
from .models import Curator


def curator_list(request):
    curators = Curator.objects.all().order_by("full_name")
    return render(request, "staff/list.html", {"curators": curators})


def curator_detail(request, pk):
    curator = get_object_or_404(Curator, pk=pk)
    exhibits = curator.exhibits.all().order_by("-created_at", "title")
    return render(request, "staff/detail.html", {"curator": curator, "exhibits": exhibits})


def curator_create(request):
    if request.method == "POST":
        form = CuratorCreateForm(request.POST)
        if form.is_valid():
            curator = form.save()
            return redirect("staff:detail", pk=curator.pk)
    else:
        form = CuratorCreateForm()

    return render(request, "staff/create.html", {"form": form})


def curator_edit(request, pk):
    curator = get_object_or_404(Curator, pk=pk)

    if request.method == "POST":
        form = CuratorEditForm(request.POST, instance=curator)
        if form.is_valid():
            curator = form.save()
            return redirect("staff:detail", pk=curator.pk)
    else:
        form = CuratorEditForm(instance=curator)

    return render(request, "staff/edit.html", {"form": form, "curator": curator})


def curator_delete(request, pk):
    curator = get_object_or_404(Curator, pk=pk)

    if request.method == "POST":
        curator.delete()
        return redirect("staff:list")

    form = CuratorDeleteForm(instance=curator)
    return render(request, "staff/delete_confirm.html", {"form": form, "curator": curator})

