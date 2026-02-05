from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth import get_user_model
from django.db.models import Q

from letters.models import Letter
from archive.models import ArchivedLetter

User = get_user_model()


# =======================
# Dashboard (4 Tabs)
# =======================
@login_required
def dashboard_view(request):
    user = request.user

    if user.is_superuser:
        base_letters = Letter.objects.all()
    else:
        base_letters = Letter.objects.filter(
            Q(sender=user) | Q(receiver=user)
        )

    archived_ids = ArchivedLetter.objects.filter(
        archived_by=user
    ).values_list('letter_id', flat=True)

    letters = base_letters.exclude(
        id__in=archived_ids
    ).order_by('-created_at')

    draft_letters = letters.filter(
        sender=user,
        receiver__isnull=True
    )

    sent_letters = letters.filter(
        sender=user,
        receiver__isnull=False
    )

    received_letters = letters.filter(
        receiver=user
    )

    context = {
        'letters': letters,
        'draft_letters': draft_letters,
        'sent_letters': sent_letters,
        'received_letters': received_letters,

        # ✅ شمارنده‌ها
        'count_all': letters.count(),
        'count_draft': draft_letters.count(),
        'count_sent': sent_letters.count(),
        'count_received': received_letters.count(),
    }

    return render(request, 'letters/dashboard.html', context)



# =======================
# Compose Letter
# =======================
@login_required
def compose_letter(request):
    if request.method == 'POST':
        receiver_id = request.POST.get('receiver')
        subject = request.POST.get('subject')
        body = request.POST.get('body')

        receiver = get_object_or_404(User, id=receiver_id)

        Letter.objects.create(
            sender=request.user,
            receiver=receiver,
            subject=subject,
            body=body
        )

        messages.success(request, 'نامه با موفقیت ارسال شد.')
        return redirect('dashboard')

    users = User.objects.exclude(id=request.user.id)
    return render(request, 'letters/compose.html', {'users': users})


# =======================
# Letter Detail
# =======================
@login_required
def letter_detail(request, pk):
    letter = get_object_or_404(Letter, pk=pk)
    return render(request, 'letters/letter_detail.html', {'letter': letter})


# =======================
# Archive Letter (✅ اصلاح‌شده)
# =======================
@login_required
def archive_letter(request, letter_id):
    letter = get_object_or_404(Letter, id=letter_id)

    # جلوگیری از بایگانی تکراری
    if ArchivedLetter.objects.filter(letter=letter, archived_by=request.user).exists():
        messages.warning(request, 'این نامه قبلاً بایگانی شده است.')
        return redirect('dashboard')

    ArchivedLetter.objects.create(
        letter=letter,
        archived_by=request.user
    )

    # ❌ حذف نامه انجام نمی‌شود
    messages.success(request, 'نامه با موفقیت بایگانی شد.')
    return redirect('dashboard')


# =======================
# Archived Letters (Template View)
# =======================
@login_required
def archived_letters(request):
    archived_letters = ArchivedLetter.objects.filter(
        archived_by=request.user
    ).select_related('letter', 'letter__sender').order_by('-archived_at')

    return render(
        request,
        'letters/archived_letters.html',
        {'archived_letters': archived_letters}
    )
