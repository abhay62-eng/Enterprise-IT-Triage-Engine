"""
Generate a realistic synthetic IT Support Ticket dataset
for the Intelligent IT Ticket Auto-Resolution System.
"""

import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta
import string

random.seed(42)
np.random.seed(42)

# ====================== CATEGORIES + SOLUTIONS ======================
CATEGORIES = {
    "Password Reset": {
        "solutions": [
            "Use the self-service password reset portal: https://reset.company.com. If locked, contact IAM team with employee ID.",
            "Reset via Active Directory self-service. Wait 5 minutes for sync across systems.",
            "Temporary password has been generated. User must change it on first login."
        ],
        "templates": [
            "I forgot my password and cannot login to my laptop",
            "Need password reset for domain account",
            "Password expired, please reset",
            "Unable to login, password not working",
            "Account password needs to be changed urgently",
            "Forgot windows password after leave",
            "Password reset required for shared account"
        ]
    },
    "Network Connectivity": {
        "solutions": [
            "Restart network adapter and check cable/Wi-Fi. If corporate network, verify VPN is connected and try ipconfig /renew.",
            "Flush DNS (ipconfig /flushdns) and reset TCP/IP stack. Escalate to network team if issue persists on multiple devices.",
            "Check if the issue is limited to one site or global. Verify switch port and AP status."
        ],
        "templates": [
            "No internet connection on my workstation",
            "WiFi keeps disconnecting every few minutes",
            "Cannot access internal servers or shared drives",
            "Network is very slow today",
            "Ethernet not detecting cable",
            "Unable to connect to corporate network after moving desks",
            "VPN connected but cannot reach intranet sites"
        ]
    },
    "VPN Issues": {
        "solutions": [
            "Update VPN client to latest version. Clear VPN cache and reconnect using company credentials. Check if MFA is approved.",
            "Try alternate VPN gateway. If split-tunneling needed, request policy change from network security.",
            "Reinstall Cisco/AnyConnect client and import the latest profile from the portal."
        ],
        "templates": [
            "VPN not connecting, stuck at authenticating",
            "VPN disconnects randomly after 10 minutes",
            "Cannot access internal resources while on VPN",
            "VPN client keeps asking for credentials",
            "MFA not working with VPN login",
            "VPN error 201 or connection failed"
        ]
    },
    "Email Issues": {
        "solutions": [
            "Check Outlook connectivity status. Recreate Outlook profile if needed. Verify mailbox size and rules.",
            "Clear Outlook cache and run Office repair. For mobile, remove and re-add account.",
            "Check if the issue is with sending, receiving or both. Verify spam filter and forwarding rules."
        ],
        "templates": [
            "Outlook not receiving new emails",
            "Cannot send emails, getting NDR",
            "Emails going to junk folder incorrectly",
            "Outlook keeps freezing and crashing",
            "Missing emails from last 2 days",
            "Cannot access mailbox on mobile phone",
            "Shared mailbox permissions not working"
        ]
    },
    "Software Installation": {
        "solutions": [
            "Submit request via Software Center / Company Portal. If blocked by policy, raise exception with justification to IT Security.",
            "Download approved package from internal repository. Run installer as administrator. Restart after installation.",
            "Check compatibility with current OS build. If still failing, collect MSI logs and escalate to packaging team."
        ],
        "templates": [
            "Need to install Microsoft Visio",
            "Cannot install required application, access denied",
            "Software Center not showing the app I need",
            "Installation fails with error code 1603",
            "Please install Adobe Acrobat Pro on my machine",
            "Need Python and VS Code installed for project"
        ]
    },
    "Hardware Failure": {
        "solutions": [
            "Collect asset tag and open hardware ticket. Laptop/desktop will be collected for repair or replacement as per SLA.",
            "For peripherals (keyboard/mouse/monitor), raise request in asset portal. Temporary loaner can be provided.",
            "Run hardware diagnostics. If disk/memory failure confirmed, backup data immediately and schedule replacement."
        ],
        "templates": [
            "Laptop screen is flickering and has lines",
            "Keyboard keys not working properly",
            "Laptop overheating and shutting down",
            "Hard disk making strange noise",
            "Monitor not turning on",
            "Battery not charging, stuck at 0%",
            "Webcam not detected after windows update"
        ]
    },
    "Access Request": {
        "solutions": [
            "Raise access request in IAM portal with business justification and manager approval. Access is usually granted within 4 business hours.",
            "For shared folder / SharePoint access, provide exact path and required permission level (Read/Contribute).",
            "Application access is role-based. Contact application owner for role assignment after approval."
        ],
        "templates": [
            "Need access to Finance shared drive",
            "Please grant me access to Project X SharePoint site",
            "Require admin rights on my laptop temporarily",
            "Need access to production database for reporting",
            "Add me to the sales distribution list",
            "Request access to Jira project ABC"
        ]
    },
    "Account Lockout": {
        "solutions": [
            "Account has been unlocked. Ask user to wait 2 minutes and try again. Advise to check for devices with old password cached.",
            "Multiple failed attempts detected. Unlock via ADUC or self-service. Recommend password change if compromised.",
            "Check if lockout is from mobile device or old session. Clear cached credentials."
        ],
        "templates": [
            "My account is locked and I cannot login",
            "Account locked out after password change",
            "Getting account locked message repeatedly",
            "Please unlock my domain account",
            "Locked out of all systems this morning"
        ]
    },
    "Printer Problems": {
        "solutions": [
            "Remove and re-add the printer. Check print spooler service. Clear stuck jobs. Verify network printer IP is reachable.",
            "Update printer driver from manufacturer site. For secure print, ensure badge is registered.",
            "Restart print server queue if multiple users affected. Escalate to print infrastructure team."
        ],
        "templates": [
            "Cannot print to the office printer",
            "Printer is offline in devices and printers",
            "Print jobs stuck in queue",
            "Wrong printer is set as default",
            "Printer asking for authentication every time",
            "Pages coming out blank or with lines"
        ]
    },
    "Application Crash": {
        "solutions": [
            "Collect crash dump and event viewer logs. Repair or reinstall the application. Check for recent Windows/Office updates conflict.",
            "Run application in compatibility mode or as administrator. Clear local app cache/temp files.",
            "If widespread, check with application support team for known issues or hotfix."
        ],
        "templates": [
            "SAP GUI keeps crashing on launch",
            "Excel crashes when opening large files",
            "Teams application freezes and closes",
            "Chrome browser crashing frequently",
            "Custom internal app throwing error on startup",
            "Outlook crashes when opening calendar"
        ]
    }
}

CATEGORY_LIST = list(CATEGORIES.keys())

# Noise generators
def add_noise(text, intensity=0.3):
    """Make text noisy / poorly written."""
    if random.random() > intensity:
        return text

    # Random choices of noise
    ops = random.sample([
        "typo", "extra_chars", "lowercase", "missing_words", "repeat", "slang"
    ], k=random.randint(1, 3))

    words = text.split()
    if "typo" in ops and words:
        idx = random.randint(0, len(words)-1)
        w = words[idx]
        if len(w) > 3:
            pos = random.randint(1, len(w)-2)
            words[idx] = w[:pos] + random.choice(string.ascii_lowercase) + w[pos+1:]
    if "extra_chars" in ops:
        text = text + " " + "".join(random.choices(string.ascii_letters + "!!??..", k=random.randint(3, 8)))
        words = text.split()
    if "lowercase" in ops:
        words = [w.lower() for w in words]
    if "missing_words" in ops and len(words) > 4:
        del words[random.randint(1, len(words)-2)]
    if "repeat" in ops and words:
        words.insert(random.randint(0, len(words)), words[random.randint(0, len(words)-1)])
    if "slang" in ops:
        words.append(random.choice(["pls help", "urgent!!!", "asap", "not working yaar", "fix it bro", "thx"]))

    return " ".join(words)


def generate_ticket_id(i):
    return f"TKT-{20240000 + i:08d}"


def generate_dataset(n_samples=4000):
    rows = []
    start_date = datetime(2025, 1, 1)

    for i in range(n_samples):
        cat = random.choice(CATEGORY_LIST)
        info = CATEGORIES[cat]
        base_text = random.choice(info["templates"])

        # 30% noisy
        is_noisy = random.random() < 0.30
        description = add_noise(base_text, intensity=0.9) if is_noisy else base_text

        # 10% are screenshot-only (very little or no text)
        has_screenshot = random.random() < 0.10
        if has_screenshot:
            description = random.choice([
                "",
                "see screenshot",
                "please check attached image",
                "screenshot attached",
                "error shown in image",
                "refer to the screen shot"
            ])

        # Extra context sometimes
        if random.random() < 0.25 and not has_screenshot:
            extras = [
                f" User: {random.choice(['John', 'Priya', 'Alex', 'Sara', 'Rahul'])}",
                f" Device: LAPTOP-{random.randint(1000,9999)}",
                f" Location: {random.choice(['Floor 3', 'Remote', 'HQ', 'Branch Office'])}",
                " Happened after Windows update.",
                " Affecting multiple users in team."
            ]
            description += random.choice(extras)

        solution = random.choice(info["solutions"])
        priority = random.choices(["Low", "Medium", "High", "Critical"], weights=[0.3, 0.4, 0.2, 0.1])[0]
        created = start_date + timedelta(days=random.randint(0, 600), hours=random.randint(0, 23))

        rows.append({
            "ticket_id": generate_ticket_id(i),
            "created_at": created.strftime("%Y-%m-%d %H:%M:%S"),
            "requester": f"user{random.randint(100,9999)}@company.com",
            "priority": priority,
            "has_screenshot": int(has_screenshot),
            "description": description,
            "category": cat,
            "suggested_solution": solution,
            "is_noisy": int(is_noisy)
        })

    df = pd.DataFrame(rows)
    # Shuffle
    df = df.sample(frac=1, random_state=42).reset_index(drop=True)
    return df


if __name__ == "__main__":
    df = generate_dataset(4500)
    out_path = "/home/workdir/artifacts/IT_Ticket_Auto_Resolution/it_tickets_dataset.csv"
    df.to_csv(out_path, index=False)
    print(f"Dataset saved: {out_path}")
    print(f"Shape: {df.shape}")
    print(f"\nCategory distribution:\n{df['category'].value_counts()}")
    print(f"\nScreenshot tickets: {df['has_screenshot'].sum()} ({df['has_screenshot'].mean()*100:.1f}%)")
    print(f"Noisy tickets: {df['is_noisy'].sum()} ({df['is_noisy'].mean()*100:.1f}%)")
    print(f"\nSample rows:")
    print(df.head(3).to_string())
EOF