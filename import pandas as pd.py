import pandas as pd
import numpy as np

# Membuat 1000 baris data acak yang strukturnya persis dengan proyek Anda
np.random.seed(42)
n_samples = 1000

data = {
    'age': np.random.randint(13, 20, size=n_samples),
    'gender': np.random.choice(['Male', 'Female'], size=n_samples),
    'daily_social_media_hours': np.round(np.random.uniform(1, 10, size=n_samples), 1),
    'platform_usage': np.random.choice(['TikTok', 'Instagram', 'YouTube'], size=n_samples),
    'sleep_hours': np.round(np.random.uniform(4, 9, size=n_samples), 1),
    'screen_time_before_sleep': np.round(np.random.uniform(0, 4, size=n_samples), 1),
    'academic_performance': np.random.randint(1, 11, size=n_samples),
    'physical_activity': np.random.randint(1, 11, size=n_samples),
    'social_interaction_level': np.random.randint(1, 11, size=n_samples),
    'stress_level': np.random.randint(1, 11, size=n_samples),
    'anxiety_level': np.random.randint(1, 11, size=n_samples),
    'addiction_level': np.random.randint(1, 11, size=n_samples),
    'depression_label': np.random.choice([0, 1], size=n_samples) # Target 0 atau 1
}

df = pd.DataFrame(data)
# Simpan dengan nama yang dicari oleh kodingan utama Anda
df.to_csv('teen_mental_health.csv', index=False)
print("File 'teen_mental_health.csv' berhasil dibuat secara lokal!")