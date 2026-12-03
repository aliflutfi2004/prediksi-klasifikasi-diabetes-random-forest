# Sistem Prediksi dan Klasifikasi Penyakit Diabetes Berbasis Machine Learning dengan Metode Random Forest

Proyek ini mengimplementasikan alur kerja *Machine Learning* untuk mengklasifikasikan risiko penyakit diabetes berdasarkan parameter klinis pasien menggunakan data asli **Pima Indians Diabetes Database** (`diabetes.csv`).

## Tahapan Pengerjaan
1. **Pengolahan Data (*Preprocessing*):** Penanganan *hidden missing values* (nilai `0` pada `Glucose`, `BloodPressure`, `SkinThickness`, `Insulin`, dan `BMI`) menggunakan imputasi median, serta standardisasi fitur dengan `StandardScaler`.
2. **Pemodelan & Validasi Silang:** Pelatihan model utama **Random Forest Classifier** yang dibandingkan dengan **Logistic Regression** dan **Support Vector Machine (SVM)** menggunakan *5-Fold Stratified Cross-Validation*.
3. **Pengujian:** Evaluasi metrik klasifikasi pada 154 data uji serta pengujian interaktif untuk simulasi input data pasien baru.

## Hasil Evaluasi Model
| Algoritma | 5-Fold CV Accuracy | Test Accuracy | F1-Score | ROC-AUC |
| :--- | :---: | :---: | :---: | :---: |
| **Random Forest (Model Utama)** | 76,38% | **77,92%** | **0,66** | **0,818** |
| **Support Vector Machine (SVM)** | 77,85% | 74,03% | 0,60 | 0,796 |
| **Logistic Regression** | **78,66%** | 70,78% | 0,55 | 0,813 |

## Cara Menjalankan Program
1. Pastikan Python dan pustaka yang dibutuhkan sudah terinstal:
   ```bash
   pip install -r requirements.txt
