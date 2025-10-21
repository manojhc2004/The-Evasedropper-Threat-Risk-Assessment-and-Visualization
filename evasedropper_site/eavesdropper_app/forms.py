from django import forms

class SafetyQuizForm(forms.Form):
    # Q1: Network Type (Existing - Uses string choices)
    q1 = forms.ChoiceField(
        label="Q1: Which type of network do you most frequently use for sensitive data?",
        choices=[
            ('secure', 'Encrypted Private Wi-Fi (Home/Work)'),
            ('vpn', 'Public Wi-Fi via a VPN'),
            ('public', 'Open/Public Wi-Fi without a VPN'),
        ],
        widget=forms.RadioSelect
    )

    # Q2: Password Management (Existing - Uses string choices)
    q2 = forms.ChoiceField(
        label="Q2: How do you manage your passwords for different online accounts?",
        choices=[
            ('manager', 'I use a reputable Password Manager'),
            ('unique', 'I use unique, strong passwords (manual)'),
            ('reuse', 'I reuse the same or similar passwords often'),
        ],
        widget=forms.RadioSelect
    )

    # Q3: Encryption Check (Existing - Uses string choices)
    q3 = forms.ChoiceField(
        label="Q3: Before entering login/card details, do you check for the 'Padlock' icon (HTTPS)?",
        choices=[
            ('always', 'Always'),
            ('sometimes', 'Sometimes'),
            ('never', 'Never'),
        ],
        widget=forms.RadioSelect
    )
    
    # ------------------------------------------------
    # Q4-Q10: NEW QUESTIONS (Uses TypedChoiceField with coerce=int)
    # ------------------------------------------------
    
    # Q4: Software Updates
    q4 = forms.TypedChoiceField( 
        label="Q4: How often do you check for software updates (OS, browser, apps)?",
        choices=[
            (3, 'Daily/Weekly'),
            (2, 'Monthly/Quarterly'),
            (1, 'Only when forced'),
        ],
        widget=forms.RadioSelect,
        coerce=int
    )

    # Q5: Password Variation/Reuse
    q5 = forms.TypedChoiceField( 
        label="Q5: Do you use the same password or a slight variation for your primary email and other key accounts?",
        choices=[
            (3, 'No, they are all unique'),
            (2, 'Yes, but only for low-priority sites'),
            (1, 'Yes, I reuse passwords often'),
        ],
        widget=forms.RadioSelect,
        coerce=int
    )
    
    # Q6: Wi-Fi Encryption Standard
    q6 = forms.TypedChoiceField( 
        label="Q6: When setting up a new Wi-Fi router, which encryption standard do you select?",
        choices=[
            (3, 'WPA3 or WPA2-Enterprise'),
            (2, 'WPA2-PSK'),
            (1, 'WEP or None'),
        ],
        widget=forms.RadioSelect,
        coerce=int
    )

    # Q7: Link Suspicion (Smishing/Phishing)
    q7 = forms.TypedChoiceField( 
        label="Q7: Do you treat links sent via text message (SMS) or DMs with the same suspicion as email links?",
        choices=[
            (3, 'Always suspect unexpected links'),
            (2, 'Sometimes, if the source looks official'),
            (1, 'No, I usually trust DMs more'),
        ],
        widget=forms.RadioSelect,
        coerce=int
    )

    # Q8: App Permissions (Device Eavesdropping)
    q8 = forms.TypedChoiceField( 
        label="Q8: Do you allow non-essential apps (e.g., games) to access sensitive permissions (Mic, Camera, Location)?",
        choices=[
            (3, 'No, I strictly limit access'),
            (2, 'Yes, if the app asks'),
            (1, 'I never check permissions'),
        ],
        widget=forms.RadioSelect,
        coerce=int
    )
    
    # Q9: Data Backup (Post-attack mitigation)
    q9 = forms.TypedChoiceField( 
        label="Q9: Have you backed up your critical data to an encrypted, offline location in the last month?",
        choices=[
            (3, 'Yes, regularly'),
            (2, 'Yes, but not recently'),
            (1, 'No, never'),
        ],
        widget=forms.RadioSelect,
        coerce=int
    )

    # Q10: Software Scanning (Spyware/Malware prevention)
    q10 = forms.TypedChoiceField( 
        label="Q10: Before installing software from the internet, do you typically scan it with antivirus or check its source reputation?",
        choices=[
            (3, 'Always or usually check'),
            (2, 'Sometimes, if it looks suspicious'),
            (1, 'Rarely or never'),
        ],
        widget=forms.RadioSelect,
        coerce=int
    )