import json

CONFIG = json.loads(r'''{
  "index": 1,
  "slug": "urban_water",
  "folder": "01_Urban_Water_Contamination",
  "short": "AquaSentinel",
  "title": "AI-Based Prediction of Urban Water Contamination Before Its Occurrence Using Environmental Sensor Data",
  "tagline": "See the invisible risk before it reaches the tap.",
  "domain": "Urban water intelligence",
  "layout": "waves",
  "icon": "droplet",
  "colors": {
    "bg": "#061a24",
    "surface": "#0d2b38",
    "surface2": "#123b49",
    "text": "#eafcff",
    "muted": "#9ab9c4",
    "accent": "#55e6d4",
    "accent2": "#4aa8ff",
    "warm": "#ffd166"
  },
  "features": [
    {
      "name": "ph_level",
      "label": "pH level",
      "unit": "pH",
      "range": [
        6.2,
        8.8
      ],
      "default": 7.4,
      "description": "Acidity or alkalinity of the water sample.",
      "kind": "numeric"
    },
    {
      "name": "turbidity_ntu",
      "label": "Turbidity",
      "unit": "NTU",
      "range": [
        0.2,
        28
      ],
      "default": 12.5,
      "description": "Cloudiness caused by suspended particles.",
      "kind": "numeric"
    },
    {
      "name": "dissolved_oxygen_mg_l",
      "label": "Dissolved oxygen",
      "unit": "mg/L",
      "range": [
        1.5,
        11
      ],
      "default": 4.2,
      "description": "Oxygen available to aquatic biological processes.",
      "kind": "numeric"
    },
    {
      "name": "residual_chlorine_mg_l",
      "label": "Residual chlorine",
      "unit": "mg/L",
      "range": [
        0,
        2.5
      ],
      "default": 0.35,
      "description": "Disinfectant remaining in the distribution sample.",
      "kind": "numeric"
    },
    {
      "name": "water_temperature_c",
      "label": "Water temperature",
      "unit": "°C",
      "range": [
        12,
        38
      ],
      "default": 29,
      "description": "Temperature of the sensor sample.",
      "kind": "numeric"
    },
    {
      "name": "conductivity_us_cm",
      "label": "Conductivity",
      "unit": "µS/cm",
      "range": [
        150,
        2100
      ],
      "default": 1350,
      "description": "Electrical conductivity related to dissolved ions.",
      "kind": "numeric"
    },
    {
      "name": "nitrate_mg_l",
      "label": "Nitrate",
      "unit": "mg/L",
      "range": [
        0,
        65
      ],
      "default": 38,
      "description": "Nitrate concentration in the sample.",
      "kind": "numeric"
    },
    {
      "name": "heavy_metals_index",
      "label": "Heavy-metals index",
      "unit": "index",
      "range": [
        0,
        1
      ],
      "default": 0.72,
      "description": "Normalized synthetic metal-contamination indicator.",
      "kind": "numeric"
    },
    {
      "name": "rainfall_mm_24h",
      "label": "Rainfall, last 24 h",
      "unit": "mm",
      "range": [
        0,
        120
      ],
      "default": 82,
      "description": "Recent rainfall affecting runoff and intrusion.",
      "kind": "numeric"
    },
    {
      "name": "pipe_pressure_kpa",
      "label": "Pipe pressure",
      "unit": "kPa",
      "range": [
        80,
        520
      ],
      "default": 145,
      "description": "Pressure in the simulated distribution line.",
      "kind": "numeric"
    }
  ],
  "target": {
    "name": "contamination_event",
    "label": "Contamination event",
    "kind": "binary",
    "classes": [
      "Stable sample",
      "Contamination likely"
    ],
    "unit": "risk class",
    "description": "Synthetic near-term contamination event label."
  },
  "model": {
    "family": "hist_gradient_boosting",
    "label": "Histogram Gradient Boosting",
    "task": "classification",
    "deep": false
  },
  "stages": [
    "Secure sensor vault",
    "Water-schema scan",
    "Ten-signal mapping",
    "Quality diagnostics",
    "Hydro-feature fusion",
    "Temporal holdout split",
    "Boosting training",
    "Risk validation",
    "Model serialization",
    "SQLite result commit"
  ],
  "engineering": [
    {
      "name": "chlorine_ph_interaction",
      "op": "multiply",
      "left": 2,
      "right": 0
    },
    {
      "name": "runoff_pressure_ratio",
      "op": "ratio",
      "left": 8,
      "right": 9
    },
    {
      "name": "oxygen_turbidity_balance",
      "op": "subtract",
      "left": 2,
      "right": 1
    }
  ],
  "hero_prompt": "Cinematic editorial photograph of a futuristic urban water treatment control room at night, a transparent digital water droplet hologram with cyan sensor waves, deep navy and turquoise lighting, wet glass reflections, premium scientific atmosphere, no text, no logos, wide hero composition",
  "prediction_noun": "contamination risk",
  "disclaimer": "Educational synthetic-data demonstration only. Not a certified water-safety or public-health system; always use accredited laboratory testing for real water decisions.",
  "port": 5001,
  "rows": 1200,
  "seed": 7397,
  "dataset_file": "urban_water_synthetic.csv",
  "dataset_zip": "urban_water_dataset.zip",
  "multimodal": false,
  "version": "1.0.0"
}''')
