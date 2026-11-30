"""Encode the subset of parcel fields sent to the dispatch carrier."""


def build_manifest(tracking_reference: str, country_code: str, grams: int) -> dict:
    if grams <= 0:
        raise ValueError("Dispatch mass must be positive")

    return {
        "tracking_reference": tracking_reference.strip(),
        "destination_country": country_code.upper(),
        "mass": grams,
        "mass_unit": "g",
        "service_code": "GROUND",
        "label_standard": "GS1-128",
    }
