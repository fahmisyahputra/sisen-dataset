import pandas as pd
import random
from datetime import datetime, timedelta

# --- 1. SETUP ORGANISASI (12 ROLES & 30+ PEOPLE) ---
organization = {
    'Project Manager': ['Andi', 'Budi', 'Citra'],
    'Product Owner': ['Dewi', 'Eko'],
    'Business Analyst': ['Fahmi', 'Gita'], 
    'Solution Architect': ['Hadi'],
    'UI/UX Designer': ['Indah', 'Joko'],
    'Tech Lead': ['Kevin', 'Lina'],
    'Backend Dev': ['Mamat', 'Nina', 'Oscar', 'Putra'],
    'Frontend Dev': ['Qori', 'Rian', 'Siska'],
    'Database Admin': ['Tono'],
    'QA Engineer': ['Umar', 'Vina', 'Wawan'],
    'Security Engineer': ['Xavier'],
    'DevOps Engineer': ['Yanto', 'ZainAL']
}

# Mapping Aktivitas per Role
activities_map = {
    'Project Manager': ['Create Charter', 'Resource Planning', 'Close Project'],
    'Product Owner': ['Define Roadmap', 'Prioritize Backlog', 'Acceptance Review'],
    'Business Analyst': ['Gather Requirements', 'Write User Stories', 'Functional Spec'],
    'Solution Architect': ['Draft Architecture', 'Review Tech Stack'],
    'UI/UX Designer': ['Create Wireframe', 'Design Mockup', 'Usability Test'],
    'Tech Lead': ['Architecture Review', 'Merge Request Review', 'Technical Decision'],
    'Backend Dev': ['API Development', 'Unit Testing', 'Bug Fixing (Backend)'],
    'Frontend Dev': ['UI Implementation', 'Connect API', 'Bug Fixing (Frontend)'],
    'Database Admin': ['Design Schema', 'Optimize Query', 'Migration'],
    'QA Engineer': ['Write Test Case', 'Execute Manual Test', 'Regression Testing'],
    'Security Engineer': ['Vulnerability Scan', 'Security Audit'],
    'DevOps Engineer': ['Setup CI/CD', 'Deploy to Staging', 'Deploy to Production']
}

# Flatten resource list for lookup later
person_role_map = {}
for role, persons in organization.items():
    for p in persons:
        person_role_map[p] = role

# --- 2. GENERATE 200 CASES ---
data = []
start_date = datetime(2024, 1, 1)

# Loop membuat 200 Proyek
for i in range(1, 201):
    case_id = f"PROJ-{i:03d}"
    
    #  Start Date proyek (tersebar sepanjang tahun)
    case_start_day = random.randint(0, 330)
    current_time = start_date + timedelta(days=case_start_day)
    
    # Pilih Tim untuk proyek, tidak semua orang ikut di setiap proyek
    squad = {}
    for role, persons in organization.items():
        # Ambil 1-2 orang per role secara acak untuk proyek ini
        count = 1 if len(persons) < 3 else random.randint(1, 2)
        squad[role] = random.sample(persons, count)

    # --- 3. ALUR PROSES (WORKFLOW) ---
    # alur pengerjaan software
    workflow_steps = [
        ('Product Owner', 'Define Roadmap'),
        ('Project Manager', 'Create Charter'),
        ('Business Analyst', 'Gather Requirements'),
        ('UI/UX Designer', 'Create Wireframe'),
        ('Solution Architect', 'Draft Architecture'),
        ('Database Admin', 'Design Schema'),
        # Iterasi Development (Looping)
        ('Backend Dev', 'API Development'),
        ('Frontend Dev', 'UI Implementation'),
        ('Tech Lead', 'Merge Request Review'),
        ('QA Engineer', 'Execute Manual Test'),
        # Fix bugs if unlucky
        ('Backend Dev', 'Bug Fixing (Backend)'), 
        ('QA Engineer', 'Regression Testing'),
        # Final Stages
        ('Security Engineer', 'Vulnerability Scan'),
        ('Product Owner', 'Acceptance Review'),
        ('DevOps Engineer', 'Deploy to Production'),
        ('Project Manager', 'Close Project')
    ]

    # Generate Log Rows
    for role_req, activity in workflow_steps:
        # Pilih satu orang dari tim yang punya role ini
        actor = random.choice(squad[role_req])
        # Tambahkan variasi waktu (2 jam - 2 hari per task)
        current_time += timedelta(hours=random.randint(2, 48))
        
        # Simpan data
        data.append({
            'CaseID': case_id,
            'Activity': activity,
            'User': actor,
            'Role': role_req, 
            'Timestamp': current_time.strftime('%Y-%m-%d %H:%M:%S'),
            'Month': current_time.strftime('%Y-%m')
        })

# --- 4. EXPORT TO CSV ---
df = pd.DataFrame(data)
filename = "enterprise_log_2024.csv"
df.to_csv(filename, index=False)

print(f"Dataset '{filename}' berhasil dibuat!")
print(f"Total Rows: {len(df)}")
print(f"Total Cases: {df['CaseID'].nunique()}")
print(f"Total Roles: {df['Role'].nunique()}")
print(df.head())