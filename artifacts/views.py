from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse

from .forms import ArtifactCreateForm, ArtifactEditForm, ArtifactDeleteForm
from .models import Artifact


def artifact_list(request):
    artifacts = Artifact.objects.select_related("curator").order_by("title")
    return render(request, "artifacts/list.html", {"artifacts": artifacts})


def artifact_detail(request, pk):
    artifact = get_object_or_404(Artifact.objects.select_related("curator"), pk=pk)
    return render(request, "artifacts/detail.html", {"artifact": artifact})


def artifact_create(request):
    if request.method == "POST":
        form = ArtifactCreateForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("artifacts:list")
    else:
        form = ArtifactCreateForm()

    return render(request, "artifacts/create.html", {"form": form})


def artifact_edit(request, pk):
    artifact = get_object_or_404(Artifact, pk=pk)

    if request.method == "POST":
        form = ArtifactEditForm(request.POST, instance=artifact)
        if form.is_valid():
            form.save()
            return redirect("artifacts:list")
    else:
        form = ArtifactEditForm(instance=artifact)

    return render(request, "artifacts/edit.html", {"form": form, "artifact": artifact})


def artifact_delete(request, pk):
    artifact = get_object_or_404(Artifact, pk=pk)

    if request.method == "POST":
        artifact.delete()
        return redirect("artifacts:list")

    form = ArtifactDeleteForm(instance=artifact)
    return render(request, "artifacts/delete_confirm.html", {"form": form, "artifact": artifact})




