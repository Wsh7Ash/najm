"""Domain logic for the Najm runnable MVP.

The implementation is intentionally simulation-first and uses only synthetic
data. It is small enough for local tests while preserving the core domain
invariants documented for this repository.
"""

from __future__ import annotations

import copy
import hashlib
import json
import math


PROJECT = json.loads(r'''
{
  "slug": "najm",
  "title": "Najm",
  "tagline": "Open reference platform for CubeSat telemetry, ground stations, and environmental imagery processing.",
  "description": "Simulation-first CubeSat telemetry, ground station, and environmental imagery platform.",
  "commit": "feat: initialize Najm simulation-first CubeSat monitoring MVP",
  "ui": "mission-control",
  "banner": "SIMULATION ONLY - NOT FLIGHT QUALIFIED OR RF-TRANSMITTING",
  "domain": "CubeSat telemetry, ground-station, and synthetic imagery processing",
  "endpoints": [
    "GET /api/v1/satellites",
    "GET /api/v1/satellites/{id}/telemetry",
    "GET /api/v1/ground-stations",
    "POST /api/v1/simulations/passes",
    "POST /api/v1/captures/synthetic",
    "GET /api/v1/imagery-products"
  ],
  "tables": [
    "satellites",
    "ground_stations",
    "passes",
    "telemetry_packets",
    "captures",
    "imagery_products",
    "users",
    "roles"
  ],
  "roadmap": [
    "KiCad hardware contribution guide",
    "SatNOGS-compatible receive adapter",
    "cloud-mask algorithm experiment",
    "Arabic aerospace glossary",
    "flight-software interface ADR",
    "university onboarding kit"
  ]
}
''')
SEED = json.loads(r'''
{
  "satellites": [
    {
      "id": "NAJM-SIM-001",
      "orbit": "LEO synthetic",
      "battery_v": 7.4
    },
    {
      "id": "NAJM-SIM-002",
      "orbit": "LEO synthetic",
      "battery_v": 7.7
    }
  ],
  "ground_stations": [
    {
      "id": "GS-AMMAN-EDU",
      "name": "Amman Education Station"
    },
    {
      "id": "GS-DOHA-UNI",
      "name": "Doha University Station"
    },
    {
      "id": "GS-MUSCAT-LAB",
      "name": "Muscat Learning Lab"
    }
  ],
  "telemetry": [
    {
      "satellite_id": "NAJM-SIM-001",
      "packet_id": "pkt-1",
      "battery_v": 7.4,
      "temperature_c": 21.2,
      "synthetic": true
    },
    {
      "satellite_id": "NAJM-SIM-002",
      "packet_id": "pkt-2",
      "battery_v": 7.7,
      "temperature_c": 20.8,
      "synthetic": true
    }
  ],
  "raster": {
    "red": [
      [
        0.2,
        0.3
      ],
      [
        0.4,
        0.5
      ]
    ],
    "nir": [
      [
        0.6,
        0.7
      ],
      [
        0.5,
        0.9
      ]
    ]
  }
}
''')


def demo_state():
    return copy.deepcopy(SEED)


def summary():
    state = demo_state()
    counts = {key: len(value) for key, value in state.items() if isinstance(value, list)}
    return {
        "project": PROJECT["title"],
        "slug": PROJECT["slug"],
        "tagline": PROJECT["tagline"],
        "banner": PROJECT["banner"],
        "domain": PROJECT["domain"],
        "counts": counts,
        "endpoints": PROJECT["endpoints"],
        "synthetic": True,
    }


def validate_telemetry_packet(packet):
    required = {"satellite_id", "packet_id", "battery_v", "temperature_c", "synthetic"}
    missing = required - set(packet)
    if missing:
        raise ValueError(f"missing telemetry fields: {sorted(missing)}")
    if not packet["synthetic"]:
        raise ValueError("MVP accepts synthetic telemetry only")
    if not 0 <= packet["battery_v"] <= 12:
        raise ValueError("battery voltage outside demo range")
    return True


def calculate_ndvi(nir, red):
    denominator = nir + red
    if denominator == 0:
        return 0.0
    return round((nir - red) / denominator, 4)


def process_raster(raster):
    rows = []
    for red_row, nir_row in zip(raster["red"], raster["nir"]):
        rows.append([calculate_ndvi(nir, red) for red, nir in zip(red_row, nir_row)])
    return rows


def simulate_pass(satellite_id, station_id):
    return {"satellite_id": satellite_id, "station_id": station_id, "max_elevation_deg": 47, "packets_received": 12, "synthetic": True}


def run_demo(payload=None):
    for packet in SEED["telemetry"]:
        validate_telemetry_packet(packet)
    return {"telemetry_packets": SEED["telemetry"], "pass": simulate_pass("NAJM-SIM-001", "GS-AMMAN-EDU"), "ndvi": process_raster(SEED["raster"])}


def handle_endpoint(path, method, payload=None):
    if path in ('/health', '/ready'):
        return {"status": "ok", "project": PROJECT["slug"], "synthetic": True}
    if path in ('/api/v1/summary', '/v1/summary'):
        return summary()
    if path in ('/api/v1/samples', '/v1/samples'):
        return demo_state()
    if path in ('/api/v1/demo/run', '/v1/demo/run'):
        return run_demo(payload or {})
    return {
        "status": "mock-adapter",
        "message": "Endpoint is documented for the MVP contract and returns synthetic demo data.",
        "path": path,
        "method": method,
        "project": PROJECT["slug"],
        "payload": payload or {},
    }
