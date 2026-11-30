"""Encode the subset of parcel fields sent to the dispatch carrier."""


def build_manifest(tracking_reference: str, country_code: str, grams: int) -> dict:
    return {
        "tracking_reference": tracking_reference,
        "destination_country": country_code,
        "mass": grams,
        "mass_unit": "g",
        "service_code": "ground",
        "label_standard": "CODE128",
    }
