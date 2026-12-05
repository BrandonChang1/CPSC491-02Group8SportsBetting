"""One-time export of the trusted XGBoost repository artifact."""
import json
from pathlib import Path

import joblib
import xgboost

ROOT = Path(__file__).resolve().parents[1]
STEM = "xgboost-points-full-cleaned_20261128T060013Z_694f4e0"
ARTIFACT = ROOT / "ml" / "models" / "artifacts" / f"{STEM}.joblib"
MANIFEST = ARTIFACT.with_suffix(".manifest.json")
OUTPUT = ROOT / "exported-model" / f"{STEM}.ubj"

manifest = json.loads(MANIFEST.read_text())
expected_features = [f["name"] for f in manifest["feature_schema"]]

print("XGBoost version:", xgboost.__version__)
print("Loading existing verified repository artifact...")

bundle = joblib.load(ARTIFACT)
print("Bundle type:", type(bundle).__name__)

if not isinstance(bundle, dict):
    raise TypeError("Expected a model bundle dictionary")

print("Bundle keys:", list(bundle))
model = bundle["pipeline"]

if hasattr(model, "steps"):
    print("Pipeline steps:", [name for name, _ in model.steps])
    model = model.steps[-1][1]

if not isinstance(model, xgboost.XGBRegressor):
    raise TypeError(f"Unexpected estimator: {type(model).__name__}")

booster = model.get_booster()
if booster.num_features() != len(expected_features):
    raise ValueError("Model and manifest feature counts differ")

OUTPUT.parent.mkdir(parents=True, exist_ok=True)
model.save_model(OUTPUT)

reloaded = xgboost.XGBRegressor()
reloaded.load_model(OUTPUT)
assert reloaded.get_booster().num_features() == len(expected_features)

print("Export successful:", OUTPUT)
print("Features:", len(expected_features))
print("Export bytes:", OUTPUT.stat().st_size)
