from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from .models import ArchivedLetter
from letters.models import Letter


@login_required
def archived_letters_view(request):
    archived_letters = ArchivedLetter.objects.filter(
        archived_by=request.user
    ).select_related('letter')

    return render(
        request,
        'archive/archived_letters.html',
        {'archived_letters': archived_letters}
    )


@login_required
def archive_letter_action(request, letter_id):
    if request.method == 'POST':
        letter = get_object_or_404(Letter, id=letter_id)

        ArchivedLetter.objects.get_or_create(
            letter=letter,
            archived_by=request.user
        )

    return redirect('dashboard')


@login_required
def unarchive_letter_action(request, archive_id):
    archived_letter = get_object_or_404(
        ArchivedLetter,
        id=archive_id,
        archived_by=request.user
    )

    if request.method == 'POST':
        archived_letter.delete()

    return redirect('archive_template:archived_letters')
