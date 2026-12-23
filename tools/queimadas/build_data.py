"""Build queimadas/data.json for the wildfire demo page.

Same model as the thesis (TCC-QUEIMADAS, tcc/analise/modelos/modelo_final.py):
Random Forest with a grid search, temporal 80/20 split, same features.

Run from the repository root:
    python tools/queimadas/build_data.py path/to/dados_modelagem_pvh.csv
The CSV is in gabcrrstt/TCC-QUEIMADAS at tcc/data/modelagem/ (stored with Git LFS).
"""

import json
import sys
from pathlib import Path

import pandas as pd
from sklearn import metrics
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import GridSearchCV, cross_val_score

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "queimadas" / "data.json"

FEATURES = [
    "media_dias_sem_chuva",
    "media_precipitacao",
    "media_risco_fogo",
    "media_frp",
    "Estacao_Seca",
    "lag_1",
    "lag_2",
]

df = pd.read_csv(sys.argv[1], parse_dates=["Data"]).sort_values("Data").reset_index(drop=True)
X, y = df[FEATURES], df["qtd_focos"]
split = int(len(df) * 0.8)

grid = GridSearchCV(
    RandomForestRegressor(random_state=42),
    {"n_estimators": [100, 200], "max_depth": [10, 20, None], "min_samples_split": [2, 5]},
    cv=3,
    scoring="r2",
    n_jobs=-1,
)
grid.fit(X[:split], y[:split])
model = grid.best_estimator_
pred = model.predict(X[split:])
cv_r2 = cross_val_score(model, X, y, cv=5, scoring="r2").mean()

data = {
    "source": "INPE BDQueimadas · Porto Velho/RO",
    "days": [
        {
            "d": row.Data.strftime("%Y-%m-%d"),
            "f": int(row.qtd_focos),
            "rain": round(float(row.media_precipitacao), 2),
            "dry": round(float(row.media_dias_sem_chuva), 2),
            "risk": round(float(row.media_risco_fogo), 3),
        }
        for row in df.itertuples()
    ],
    "model": {
        "name": "Random Forest",
        "params": grid.best_params_,
        "train_days": split,
        "test_days": len(df) - split,
        "r2": round(float(metrics.r2_score(y[split:], pred)), 3),
        "mae": round(float(metrics.mean_absolute_error(y[split:], pred)), 1),
        "cv_r2": round(float(cv_r2), 3),
        "test": [
            {"d": d.strftime("%Y-%m-%d"), "real": int(r), "pred": round(float(p), 1)}
            for d, r, p in zip(df["Data"][split:], y[split:], pred)
        ],
        "importance": sorted(
            ({"feature": f, "value": round(float(v), 4)} for f, v in zip(FEATURES, model.feature_importances_)),
            key=lambda item: -item["value"],
        ),
    },
}

OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
m = data["model"]
print(f"wrote {OUT} · {len(data['days'])} days · R² {m['r2']} · MAE {m['mae']} · CV R² {m['cv_r2']} · {m['params']}")
