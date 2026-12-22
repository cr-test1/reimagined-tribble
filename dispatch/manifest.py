"""Build the parcel record submitted to the ground carrier."""


def build_manifest(reference: str, country_code: str, grams: int) -> dict:
    return {
        "tracking_reference": reference.strip(),
        "destination_country": country_code.upper(),
        "mass": grams,
        "mass_unit": "g",
        "service_code": "GROUND",
        "label_standard": "CODE128",
    }
