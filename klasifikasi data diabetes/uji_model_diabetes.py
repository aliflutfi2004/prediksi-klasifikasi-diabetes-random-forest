{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "fa80b1d7-2f3e-46d7-8962-ba1e8bdb6cf6",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "=== 1. PENGUJIAN VALIDASI SILANG & PERBANDINGAN ALGORITMA ===\n",
      "Random Forest        | CV: 76.38% | Test Acc: 77.92% | F1: 0.66 | AUC: 0.818\n",
      "Logistic Regression  | CV: 78.66% | Test Acc: 70.78% | F1: 0.55 | AUC: 0.813\n"
     ]
    },
    {
     "name": "stderr",
     "output_type": "stream",
     "text": [
      "C:\\Users\\User MSI\\AppData\\Local\\Programs\\Python\\Python313\\Lib\\site-packages\\sklearn\\svm\\_base.py:239: FutureWarning: The `probability` parameter was deprecated in 1.9 and will be removed in version 1.11. Use `CalibratedClassifierCV(SVC(), ensemble=False)` instead of `SVC(probability=True)`\n",
      "  warnings.warn(\n",
      "C:\\Users\\User MSI\\AppData\\Local\\Programs\\Python\\Python313\\Lib\\site-packages\\sklearn\\svm\\_base.py:239: FutureWarning: The `probability` parameter was deprecated in 1.9 and will be removed in version 1.11. Use `CalibratedClassifierCV(SVC(), ensemble=False)` instead of `SVC(probability=True)`\n",
      "  warnings.warn(\n",
      "C:\\Users\\User MSI\\AppData\\Local\\Programs\\Python\\Python313\\Lib\\site-packages\\sklearn\\svm\\_base.py:239: FutureWarning: The `probability` parameter was deprecated in 1.9 and will be removed in version 1.11. Use `CalibratedClassifierCV(SVC(), ensemble=False)` instead of `SVC(probability=True)`\n",
      "  warnings.warn(\n",
      "C:\\Users\\User MSI\\AppData\\Local\\Programs\\Python\\Python313\\Lib\\site-packages\\sklearn\\svm\\_base.py:239: FutureWarning: The `probability` parameter was deprecated in 1.9 and will be removed in version 1.11. Use `CalibratedClassifierCV(SVC(), ensemble=False)` instead of `SVC(probability=True)`\n",
      "  warnings.warn(\n",
      "C:\\Users\\User MSI\\AppData\\Local\\Programs\\Python\\Python313\\Lib\\site-packages\\sklearn\\svm\\_base.py:239: FutureWarning: The `probability` parameter was deprecated in 1.9 and will be removed in version 1.11. Use `CalibratedClassifierCV(SVC(), ensemble=False)` instead of `SVC(probability=True)`\n",
      "  warnings.warn(\n",
      "C:\\Users\\User MSI\\AppData\\Local\\Programs\\Python\\Python313\\Lib\\site-packages\\sklearn\\svm\\_base.py:239: FutureWarning: The `probability` parameter was deprecated in 1.9 and will be removed in version 1.11. Use `CalibratedClassifierCV(SVC(), ensemble=False)` instead of `SVC(probability=True)`\n",
      "  warnings.warn(\n"
     ]
    },
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "SVM                  | CV: 77.85% | Test Acc: 74.03% | F1: 0.60 | AUC: 0.796\n",
      "\n",
      "=== 2. PENGUJIAN PREDIKSI PADA 10 SAMPEL DATA UJI ===\n",
      "     Glucose   BMI  Age  Aktual  Prediksi  Prob_Positif(%)   Status\n",
      "44     159.0  27.4   40       0         1             67.0  MELESET\n",
      "672     68.0  35.5   47       0         0             24.0    TEPAT\n",
      "700    122.0  35.9   26       0         0              8.0    TEPAT\n",
      "630    114.0  27.4   34       1         0             29.0  MELESET\n",
      "81      74.0  32.3   22       0         0              8.0    TEPAT\n",
      "389    100.0  31.6   28       0         0             28.0    TEPAT\n",
      "387    105.0  43.3   45       1         1             51.0    TEPAT\n",
      "408    197.0  25.9   39       1         1             77.0    TEPAT\n",
      "163    100.0  29.7   21       0         0             10.0    TEPAT\n",
      "335    165.0  47.9   26       0         1             82.0  MELESET\n",
      "\n",
      "=== 3. PENGUJIAN INPUT DATA PASIEN BARU (INTERAKTIF) ===\n"
     ]
    },
    {
     "name": "stdin",
     "output_type": "stream",
     "text": [
      "\n",
      "Ingin menguji prediksi data pasien baru? (y/n):  y\n",
      "Jumlah Kehamilan (Pregnancies, misal 2):  3\n",
      "Kadar Glukosa (Glucose, misal 145):  150\n",
      "Tekanan Darah (BloodPressure, misal 78):  50\n",
      "Ketebalan Lipatan Kulit (SkinThickness, misal 28):  20\n",
      "Kadar Insulin (Insulin, misal 130):  145\n",
      "Indeks Massa Tubuh (BMI, misal 32.5):  30\n",
      "Riwayat Keturunan (DPF, misal 0.55):  1\n",
      "Usia (Age, misal 42):  27\n"
     ]
    },
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "\n",
      "--> Hasil Diagnosis Model : NEGATIF DIABETES (0)\n",
      "--> Probabilitas          : Negatif 53.0% | Positif 47.0%\n"
     ]
    },
    {
     "name": "stdin",
     "output_type": "stream",
     "text": [
      "\n",
      "Ingin menguji prediksi data pasien baru? (y/n):  y\n",
      "Jumlah Kehamilan (Pregnancies, misal 2):  7\n",
      "Kadar Glukosa (Glucose, misal 145):  130\n",
      "Tekanan Darah (BloodPressure, misal 78):  90\n",
      "Ketebalan Lipatan Kulit (SkinThickness, misal 28):  20\n",
      "Kadar Insulin (Insulin, misal 130):  100\n",
      "Indeks Massa Tubuh (BMI, misal 32.5):  40\n",
      "Riwayat Keturunan (DPF, misal 0.55):  0.40\n",
      "Usia (Age, misal 42):  25\n"
     ]
    },
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "\n",
      "--> Hasil Diagnosis Model : NEGATIF DIABETES (0)\n",
      "--> Probabilitas          : Negatif 71.0% | Positif 29.0%\n"
     ]
    },
    {
     "name": "stdin",
     "output_type": "stream",
     "text": [
      "\n",
      "Ingin menguji prediksi data pasien baru? (y/n):  y\n",
      "Jumlah Kehamilan (Pregnancies, misal 2):  4\n",
      "Kadar Glukosa (Glucose, misal 145):  150\n",
      "Tekanan Darah (BloodPressure, misal 78):  89\n",
      "Ketebalan Lipatan Kulit (SkinThickness, misal 28):  25\n",
      "Kadar Insulin (Insulin, misal 130):  100\n",
      "Indeks Massa Tubuh (BMI, misal 32.5):  35\n",
      "Riwayat Keturunan (DPF, misal 0.55):  0.1\n",
      "Usia (Age, misal 42):  30\n"
     ]
    },
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "\n",
      "--> Hasil Diagnosis Model : NEGATIF DIABETES (0)\n",
      "--> Probabilitas          : Negatif 75.0% | Positif 25.0%\n"
     ]
    },
    {
     "name": "stdin",
     "output_type": "stream",
     "text": [
      "\n",
      "Ingin menguji prediksi data pasien baru? (y/n):  y\n",
      "Jumlah Kehamilan (Pregnancies, misal 2):  5\n",
      "Kadar Glukosa (Glucose, misal 145):  90\n",
      "Tekanan Darah (BloodPressure, misal 78):  150\n",
      "Ketebalan Lipatan Kulit (SkinThickness, misal 28):  18\n",
      "Kadar Insulin (Insulin, misal 130):  180\n",
      "Indeks Massa Tubuh (BMI, misal 32.5):  78\n",
      "Riwayat Keturunan (DPF, misal 0.55):  0.90\n",
      "Usia (Age, misal 42):  43\n"
     ]
    },
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "\n",
      "--> Hasil Diagnosis Model : POSITIF DIABETES (1)\n",
      "--> Probabilitas          : Negatif 45.0% | Positif 55.0%\n"
     ]
    }
   ],
   "source": [
    "\n",
    "import pandas as pd\n",
    "import numpy as np\n",
    "from sklearn.model_selection import train_test_split, StratifiedKFold, cross_val_score\n",
    "from sklearn.preprocessing import StandardScaler\n",
    "from sklearn.ensemble import RandomForestClassifier\n",
    "from sklearn.linear_model import LogisticRegression\n",
    "from sklearn.svm import SVC\n",
    "from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score\n",
    "\n",
    "# 1. Memuat & Membersihkan Dataset diabetes.csv\n",
    "df = pd.read_csv('diabetes.csv')\n",
    "kolom_nol = ['Glucose', 'BloodPressure', 'SkinThickness', 'Insulin', 'BMI']\n",
    "for col in kolom_nol:\n",
    "    df[col] = df[col].replace(0, np.nan)\n",
    "    df[col] = df[col].fillna(df[col].median())\n",
    "\n",
    "X = df.drop('Outcome', axis=1)\n",
    "y = df['Outcome']\n",
    "\n",
    "X_train, X_test, y_train, y_test = train_test_split(\n",
    "    X, y, test_size=0.2, random_state=42, stratify=y\n",
    ")\n",
    "\n",
    "scaler = StandardScaler()\n",
    "X_train_scaled = scaler.fit_transform(X_train)\n",
    "X_test_scaled = scaler.transform(X_test)\n",
    "\n",
    "# 2. Pengujian 1: Perbandingan 3 Algoritma dengan 5-Fold Cross-Validation\n",
    "models = {\n",
    "    'Random Forest': RandomForestClassifier(n_estimators=100, random_state=42),\n",
    "    'Logistic Regression': LogisticRegression(random_state=42),\n",
    "    'SVM': SVC(probability=True, random_state=42)\n",
    "}\n",
    "\n",
    "cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)\n",
    "print(\"=== 1. PENGUJIAN VALIDASI SILANG & PERBANDINGAN ALGORITMA ===\")\n",
    "for name, clf in models.items():\n",
    "    cv_scores = cross_val_score(clf, X_train_scaled, y_train, cv=cv, scoring='accuracy')\n",
    "    clf.fit(X_train_scaled, y_train)\n",
    "    y_pred = clf.predict(X_test_scaled)\n",
    "    y_prob = clf.predict_proba(X_test_scaled)[:, 1]\n",
    "    print(f\"{name:20s} | CV: {cv_scores.mean()*100:.2f}% | Test Acc: {accuracy_score(y_test, y_pred)*100:.2f}% | \"\n",
    "          f\"F1: {f1_score(y_test, y_pred):.2f} | AUC: {roc_auc_score(y_test, y_prob):.3f}\")\n",
    "\n",
    "# Menggunakan model terbaik (Random Forest) untuk pengujian lanjutan\n",
    "rf_model = models['Random Forest']\n",
    "\n",
    "# 3. Pengujian 2: Uji Prediksi pada 10 Sampel Data Test\n",
    "print(\"\\n=== 2. PENGUJIAN PREDIKSI PADA 10 SAMPEL DATA UJI ===\")\n",
    "y_pred_rf = rf_model.predict(X_test_scaled)\n",
    "y_prob_rf = rf_model.predict_proba(X_test_scaled)[:, 1]\n",
    "\n",
    "tabel_uji = X_test[['Glucose', 'BMI', 'Age']].iloc[:10].copy()\n",
    "tabel_uji['Aktual'] = y_test.iloc[:10].values\n",
    "tabel_uji['Prediksi'] = y_pred_rf[:10]\n",
    "tabel_uji['Prob_Positif(%)'] = (y_prob_rf[:10] * 100).round(1)\n",
    "tabel_uji['Status'] = np.where(tabel_uji['Aktual'] == tabel_uji['Prediksi'], 'TEPAT', 'MELESET')\n",
    "print(tabel_uji.to_string())\n",
    "\n",
    "# 4. Pengujian 3: Simulasi Interaktif Input Pasien Baru\n",
    "print(\"\\n=== 3. PENGUJIAN INPUT DATA PASIEN BARU (INTERAKTIF) ===\")\n",
    "while True:\n",
    "    lanjut = input(\"\\nIngin menguji prediksi data pasien baru? (y/n): \").strip().lower()\n",
    "    if lanjut != 'y':\n",
    "        print(\"Pengujian selesai.\")\n",
    "        break\n",
    "    \n",
    "    try:\n",
    "        data_input = {\n",
    "            'Pregnancies': float(input(\"Jumlah Kehamilan (Pregnancies, misal 2): \")),\n",
    "            'Glucose': float(input(\"Kadar Glukosa (Glucose, misal 145): \")),\n",
    "            'BloodPressure': float(input(\"Tekanan Darah (BloodPressure, misal 78): \")),\n",
    "            'SkinThickness': float(input(\"Ketebalan Lipatan Kulit (SkinThickness, misal 28): \")),\n",
    "            'Insulin': float(input(\"Kadar Insulin (Insulin, misal 130): \")),\n",
    "            'BMI': float(input(\"Indeks Massa Tubuh (BMI, misal 32.5): \")),\n",
    "            'DiabetesPedigreeFunction': float(input(\"Riwayat Keturunan (DPF, misal 0.55): \")),\n",
    "            'Age': float(input(\"Usia (Age, misal 42): \"))\n",
    "        }\n",
    "        \n",
    "        df_baru = pd.DataFrame([data_input])\n",
    "        df_baru_scaled = scaler.transform(df_baru)\n",
    "        hasil = rf_model.predict(df_baru_scaled)[0]\n",
    "        prob = rf_model.predict_proba(df_baru_scaled)[0]\n",
    "        \n",
    "        status_hasil = \"POSITIF DIABETES (1)\" if hasil == 1 else \"NEGATIF DIABETES (0)\"\n",
    "        print(f\"\\n--> Hasil Diagnosis Model : {status_hasil}\")\n",
    "        print(f\"--> Probabilitas          : Negatif {prob[0]*100:.1f}% | Positif {prob[1]*100:.1f}%\")\n",
    "    except ValueError:\n",
    "        print(\"Input tidak valid! Pastikan Anda hanya memasukkan angka.\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "db3b416f-09e3-4936-93d6-2ebeafe332b4",
   "metadata": {},
   "outputs": [],
   "source": []
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3 (ipykernel)",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.13.2"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
