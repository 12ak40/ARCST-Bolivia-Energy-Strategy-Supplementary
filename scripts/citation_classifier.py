# TF-IDF + Logistic Regression citation classifier — reproducibility pilot
# for the six-dimension coding protocol (Section 3.2).
# Demonstration benchmark: 5 documents per class so StratifiedKFold(5) works.
# Replace docs/labels with the real rows from Supplementary Files S1/S2.

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold, cross_val_predict
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score

docs = [
    # technology_deployment (5)
    "Energy Market Authority Singapore solar deployment 3 GWp 2030",
    "Singapore energy storage system 285 MWh 2022",
    "China wind solar capacity 1.84 TW 2025 NEA statistics",
    "Brazil solar capacity 68.8 GW 2026 ABSOLAR",
    "Bolivia Warnes II wind farm 45 MW 2026",
    # institutional_coordination (5)
    "Singapore regional power imports LTMS-PIP 2024",
    "Indonesia JETP comprehensive investment policy plan 2023",
    "ARCST public mission and activities page 2026",
    "Space Generation Advisory Council profile ARCST",
    "Bolivia five-stage intermediary cooperation framework proposal",
    # regulation_standards (5)
    "Brazil Fuel of the Future Law 14993 sustainable aviation fuel",
    "ANP Fuel of the Future resolutions regulation 2025",
    "Hong Kong Gas Safety Amendment Ordinance 2025",
    "Hong Kong hydrogen trial applications 2026",
    "EMSD green hydrogen standard certification consultation 2025",
    # finance_project_preparation (5)
    "Indonesia JETP approved financing 3.93 billion 2026",
    "JBIC project financing Muara Laboh geothermal expansion 2025",
    "Bolivia Miguillas hydropower 78.4% progress 2026",
    "Bolivia Laguna Colorada geothermal ENDE budget 2026",
    "Energia Estrategica Bolivia renewable BESS auction 2027",
]
labels = (
    ["technology_deployment"] * 5
    + ["institutional_coordination"] * 5
    + ["regulation_standards"] * 5
    + ["finance_project_preparation"] * 5
)

vec = TfidfVectorizer(stop_words="english", ngram_range=(1, 2), min_df=1, max_features=500)
X = vec.fit_transform(docs)
clf = LogisticRegression(max_iter=1000, class_weight="balanced")

cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
y_pred = cross_val_predict(clf, X, labels, cv=cv)

print("Accuracy:", round(accuracy_score(labels, y_pred), 3))
print("\nClassification report:\n", classification_report(labels, y_pred, zero_division=0))
print("Confusion matrix:\n", confusion_matrix(labels, y_pred, labels=sorted(set(labels))))

clf.fit(X, labels)
names = vec.get_feature_names_out()
for i, cls in enumerate(clf.classes_):
    coef = clf.coef_[i] if clf.coef_.ndim > 1 else clf.coef_
    top = np.argsort(coef)[-8:][::-1]
    print(f"\nTop terms for {cls}:", ", ".join(names[j] for j in top))
