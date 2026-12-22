"""Build a local label preview that never reaches the carrier."""


def preview(reference: str, country_code: str) -> dict:
    return {"tracking_reference": reference, "destination_country": country_code}
