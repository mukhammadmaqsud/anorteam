import logging
import os

import requests
from django.contrib import messages
from django.shortcuts import redirect, render
from django.urls import reverse

from .forms import ContactLeadForm
from .models import ContactLead, Project

logger = logging.getLogger(__name__)


def send_telegram_notification(lead: ContactLead) -> None:
    """Send a Telegram alert for a new contact lead if credentials are configured."""
    token = os.getenv('TELEGRAM_BOT_TOKEN')
    chat_id = os.getenv('TELEGRAM_CHAT_ID')
    if not token or not chat_id:
        return

    text = (
        f"Yangi so'rov (AnorTeam)\n\n"
        f"Ism: {lead.name}\n"
        f"Aloqa: {lead.contact}\n"
        f"Xabar: {lead.message or '-'}"
    )
    try:
        requests.post(
            f'https://api.telegram.org/bot{token}/sendMessage',
            json={'chat_id': chat_id, 'text': text},
            timeout=5,
        )
    except requests.RequestException:
        logger.warning('Failed to send Telegram notification for lead %s', lead.pk)


def home(request):
    """Render the AnorTeam landing page and handle contact lead submissions."""
    projects = Project.objects.filter(is_featured=True)

    if request.method == 'POST':
        form = ContactLeadForm(request.POST)
        if form.is_valid():
            lead = form.save()
            send_telegram_notification(lead)
            messages.success(
                request,
                'So‘rovingiz qabul qilindi! Tez orada bog‘lanamiz.',
            )
            return redirect(f"{reverse('home')}#contact")
    else:
        form = ContactLeadForm()

    return render(
        request,
        'core/home.html',
        {
            'projects': projects,
            'form': form,
        },
    )
