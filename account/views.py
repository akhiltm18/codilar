# views.py
from django.shortcuts import render
from django.utils import timezone

def home(request):
    # sample data: in production, replace with DB query
    software_list = [
        {
            "name": "Google Chrome",
            "description": "Stable web browser",
            "version": "121.0.0",
            "size": "120 MB",
            "os": ["windows", "mac", "linux"],
            "download_url": "/static/downloads/chrome_installer.exe",  # update paths
            "published": "2025-10-01",
            "notes": "Latest stable channel",
            "icon": "🌐",
        },
        {
            "name": "AnyDesk",
            "description": "Remote desktop tool",
            "version": "8.2.0",
            "size": "4.8 MB",
            "os": ["windows", "mac", "linux"],
            "download_url": "/static/downloads/anydesk.exe",
            "published": "2025-08-12",
            "notes": "Use company credentials to login",
            "icon": "🖥️",
        },
        {
            "name": "TeamViewer",
            "description": "Remote support",
            "version": "16.5.1",
            "size": "30 MB",
            "os": ["windows", "mac"],
            "download_url": "/static/downloads/teamviewer.exe",
            "published": "2025-06-05",
            "notes": "For remote maintenance",
            "icon": "🔧",
        },
        {
            "name": "VPN Client",
            "description": "Corporate VPN installer",
            "version": "3.4.2",
            "size": "52 MB",
            "os": ["windows"],
            "download_url": "/static/downloads/vpnclient.msi",
            "published": "2025-09-10",
            "notes": "Connect with your domain credentials",
            "icon": "🛡️",
        },
    ]

    # OS filter from query param: windows, mac, linux, all
    selected_os = request.GET.get('os', 'all').lower()
    if selected_os != 'all':
        filtered = []
        for s in software_list:
            if 'os' in s and selected_os in s['os']:
                filtered.append(s)
        software_list = filtered

    context = {
        "software_list": software_list,
        "selected_os": selected_os,
        # keep user_email as before
        "user_email": request.user.email if request.user.is_authenticated else "guest@codilar.com",
    }
    return render(request, 'home.html', context)

