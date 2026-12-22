"""Build the parcel record submitted to the ground carrier."""


def build_manifest(reference: str, country_code: str, grams: int) -> dict:
    return {
        "tracking_reference": reference,
        "destination_country": country_code,
        "mass": grams,
        "mass_unit": "kg",
        "service_code": "ground",
        "label_standard": "CODE128",
    }
