import json # CRITICAL: Must be at the very top for visualizations
from django.shortcuts import render
from .forms import SafetyQuizForm
from .models import Threat # Import the Threat model

# -----------------------------------------------------------
# 1. INFO PAGE VIEW (HOME)
# -----------------------------------------------------------
def home(request):
    """Landing page featuring the main threats."""
    
    # Fetch all active threats from the database
    threats = Threat.objects.filter(is_active=True).order_by('id')
    
    context = {
        'threats': threats,
        'page_title': 'Evasedropper Threat Analysis'
    }
    return render(request, 'eavesdropper_app/home.html', context)

# -----------------------------------------------------------
# 2. PROTECT PAGE VIEW (QUIZ)
# -----------------------------------------------------------
# eavesdropper_app/views.py

# ... (other imports)

# eavesdropper_app/views.py

# ... (other imports)

def safety_quiz(request):
    """Handles the 'Am I Safe?' quiz logic for 10 questions."""
    results = None
    
    if request.method == 'POST':
        form = SafetyQuizForm(request.POST)
        
        if form.is_valid():
            data = form.cleaned_data
            score = 0
            feedback = []
            max_score = 30 # NEW MAX SCORE (10 questions * 3 points)

            # --- Q1-Q3: Existing Logic (Keep as is, but ensure points are added) ---
            if data['q1'] == 'secure':
                score += 3
                feedback.append("✅ **Q1 (Network):** Excellent VPN/Secure Wi-Fi habits.")
            elif data['q1'] == 'vpn':
                score += 2
                feedback.append("👍 **Q1 (Network):** VPN use is good, but minimize time on public Wi-Fi.")
            else:
                score += 1
                feedback.append("🚨 **Q1 (Network) - High Risk:** Stop using open public Wi-Fi without a VPN immediately.")

            if data['q2'] == 'manager':
                score += 3
                feedback.append("✅ **Q2 (Password):** Excellent! Password manager use is the best defense against credential reuse.")
            elif data['q2'] == 'unique':
                score += 2
                feedback.append("👍 **Q2 (Password):** Unique passwords are good, but a manager offers better security and convenience.")
            else:
                score += 1
                feedback.append("❌ **Q2 (Password) - Critical Fix:** Password reuse means one breach exposes all accounts.")

            if data['q3'] == 'always':
                score += 3
                feedback.append("✅ **Q3 (Encryption):** Always checking for HTTPS is your primary web defense.")
            elif data['q3'] == 'sometimes':
                score += 2
                feedback.append("⚠️ **Q3 (Encryption):** Make checking for HTTPS a *mandatory* habit.")
            else:
                score += 1
                feedback.append("🛑 **Q3 (Encryption) - Major Risk:** Data sent over HTTP is in plaintext and easily intercepted.")

            # --- Q4-Q10: NEW LOGIC (Scoring added simply, feedback can be enhanced) ---
            
            # Q4: Software Updates
            score += data['q4']
            if data['q4'] < 3: feedback.append(f"⚠️ **Q4 (Updates):** Patching vulnerabilities is critical. Update software more frequently.")
            
            # Q5: Password Reuse
            score += data['q5']
            if data['q5'] < 2: feedback.append(f"❌ **Q5 (Reuse) - Critical Fix:** Immediate attention: STOP reusing passwords! Eavesdroppers exploit this.")

            # Q6: Wi-Fi Encryption Standard
            score += data['q6']
            if data['q6'] < 3: feedback.append(f"⚠️ **Q6 (Wi-Fi Std.):** WPA2 or WPA3 is necessary. Using older standards exposes your network to local eavesdropping.")

            # Q7: Link Suspicion
            score += data['q7']
            if data['q7'] < 3: feedback.append(f"👍 **Q7 (Links):** Good. Remember, phishing happens via SMS and DMs too—treat unexpected links carefully.")

            # Q8: App Permissions
            score += data['q8']
            if data['q8'] < 3: feedback.append(f"⚠️ **Q8 (Permissions):** Non-essential app access to your Mic/Location can be a form of mobile eavesdropping/tracking.")

            # Q9: Data Backup
            score += data['q9']
            if data['q9'] < 3: feedback.append(f"👍 **Q9 (Backup):** Backups protect you from system failure after an attack. Keep them encrypted and recent.")

            # Q10: Software Scanning
            score += data['q10']
            if data['q10'] < 3: feedback.append(f"⚠️ **Q10 (Scanning):** Always verify software sources; compromised downloads can include keyloggers or spyware.")


            # --- Final Risk Assessment (Updated Thresholds) ---
            if score >= 27:
                risk_level = "Low Risk - Excellent Digital Hygiene"
            elif score >= 18: # 60% of 30
                risk_level = "Medium Risk - Room for Improvement"
            else:
                risk_level = "High Risk - Immediate Action Required"

            results = {
                'score': score,
                'risk': risk_level,
                'feedback': feedback,
                'max_score': max_score # Pass max score to template
            }
    else:
        form = SafetyQuizForm()
        max_score = 30 # Define for GET request as well

    context = {
        'form': form,
        'results': results,
        'page_title': 'Am I Safe? - Eavesdropping Quiz',
        'max_score': max_score
    }
    return render(request, 'eavesdropper_app/safety_quiz.html', context)
# 3. VISUALIZATION PAGE VIEW
# -----------------------------------------------------------
def visualizations(request):
    """View for displaying five distinct threat data visualizations."""
    
    # --- 1. THREAT PREVALENCE (Doughnut Chart Data) ---
    prev_labels = ['Passive Sniffing (Wi-Fi)', 'Man-in-the-Middle (MITM)', 
                   'Credential Phishing/Theft', 'Physical Eavesdropping', 'DNS Hijacking']
    prev_data = [35, 25, 20, 10, 10]
    prev_colors = ['#007bff', '#ffc107', '#dc3545', '#6c757d', '#20c997'] 

    # --- 2. DETECTION DIFFICULTY (Bar Chart Data) ---
    detect_labels = ['Wi-Fi Sniffing', 'MITM', 'Email Interception', 'Physical Tap']
    detect_data = [1.5, 3.5, 2.0, 4.5]
    
    # --- 3. DEFENSE EFFECTIVENESS (Radar Chart Data) ---
    defense_labels = ['Network Eavesdropping', 'Data Tampering', 'Location Tracking', 'Credential Theft']
    defense_data_vpn = [9, 8, 7, 8.5]
    defense_data_https = [6, 9.5, 3, 9]

    # --- PASSING DATA TO CONTEXT ---
    context = {
        'page_title': 'Threat Data Visualizations',
        
        # 🚨 FINAL FIX: Use json.dumps() for all labels to ensure valid JSON strings for JS parsing
        'prev_labels': json.dumps(prev_labels),
        'detect_labels': json.dumps(detect_labels),
        'defense_labels': json.dumps(defense_labels),
        
        # Data and Colors lists (Passed for template filters)
        'prev_data': prev_data,
        'prev_colors': prev_colors,
        'detect_data': detect_data,
        'vpn_data': defense_data_vpn,
        'https_data': defense_data_https,
    }
    return render(request, 'eavesdropper_app/viz.html', context)