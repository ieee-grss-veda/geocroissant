"""GeoCroissant extension node classes."""

from rdflib.namespace import SDO

from mlcroissant._src.core import constants
from mlcroissant._src.core import dataclasses as mlc_dataclasses
from mlcroissant._src.structure_graph.base_node import Node

__all__ = [
    "BandConfiguration",
    "MultiWavelengthConfiguration",
    "QuantitativeValue",
    "SolarInstrumentCharacteristics",
    "SpectralBand",
]


@mlc_dataclasses.dataclass
class QuantitativeValue(Node):
    """Represents schema.org/QuantitativeValue."""

    JSONLD_TYPE = constants.SCHEMA_ORG_QUANTITATIVE_VALUE

    unit_text: str | None = mlc_dataclasses.jsonld_field(
        default=None,
        description="A string or text indicating the unit of measurement.",
        input_types=[SDO.Text],
        url=constants.SCHEMA_ORG_UNIT_TEXT,
    )
    value: float | int | str | None = mlc_dataclasses.jsonld_field(
        default=None,
        description="The value of the quantitative value.",
        input_types=[SDO.Number, SDO.Integer, SDO.Text],
        url=constants.SCHEMA_ORG_VALUE,
    )


@mlc_dataclasses.dataclass
class BandConfiguration(Node):
    """Represents geocr:BandConfiguration."""

    JSONLD_TYPE = constants.GEO.BandConfiguration

    band_names_list: list[str] | None = mlc_dataclasses.jsonld_field(
        cardinality="MANY",
        default=None,
        description=(
            "Ordered list of band names corresponding to the band stack described by"
            " geocr:bandConfiguration."
        ),
        input_types=[SDO.Text],
        url=constants.ML_COMMONS_GEO_BAND_NAMES_LIST,
    )
    total_bands: int | None = mlc_dataclasses.jsonld_field(
        default=None,
        description=(
            "Total number of bands for an asset or dataset described by"
            " geocr:bandConfiguration."
        ),
        input_types=[SDO.Integer],
        url=constants.ML_COMMONS_GEO_TOTAL_BANDS,
    )


@mlc_dataclasses.dataclass
class SpectralBand(Node):
    """Represents geocr:SpectralBand."""

    JSONLD_TYPE = constants.GEO.SpectralBand

    bandwidth: QuantitativeValue | None = mlc_dataclasses.jsonld_field(
        default=None,
        description=(
            "Spectral bandwidth for a geocr:SpectralBand entry, expressed as a"
            " QuantitativeValue."
        ),
        input_types=[QuantitativeValue],
        url=constants.ML_COMMONS_GEO_BANDWIDTH,
    )
    center_wavelength: QuantitativeValue | None = mlc_dataclasses.jsonld_field(
        default=None,
        description=(
            "Center wavelength for a geocr:SpectralBand entry, expressed as a"
            " QuantitativeValue."
        ),
        input_types=[QuantitativeValue],
        url=constants.ML_COMMONS_GEO_CENTER_WAVELENGTH,
    )
    name: str | dict[str, str] | None = mlc_dataclasses.jsonld_field(
        cardinality="LANGUAGE-TAGGED",
        default=None,
        description="The name of the spectral band.",
        input_types=[SDO.Text],
        url=SDO.name,
    )


@mlc_dataclasses.dataclass
class MultiWavelengthConfiguration(Node):
    """Represents geocr:MultiWavelengthConfiguration."""

    JSONLD_TYPE = constants.GEO.MultiWavelengthConfiguration

    channel_list: list[str] | None = mlc_dataclasses.jsonld_field(
        cardinality="MANY",
        default=None,
        description=(
            "List of wavelength channels used within"
            " geocr:MultiWavelengthConfiguration."
        ),
        input_types=[SDO.Text],
        url=constants.ML_COMMONS_GEO_CHANNEL_LIST,
    )


@mlc_dataclasses.dataclass
class SolarInstrumentCharacteristics(Node):
    """Represents geocr:SolarInstrumentCharacteristics."""

    JSONLD_TYPE = constants.GEO.SolarInstrumentCharacteristics

    instrument: str | None = mlc_dataclasses.jsonld_field(
        default=None,
        description=(
            "Instrument identifier used within geocr:SolarInstrumentCharacteristics."
        ),
        input_types=[SDO.Text],
        url=constants.ML_COMMONS_GEO_INSTRUMENT,
    )
    observatory: str | None = mlc_dataclasses.jsonld_field(
        default=None,
        description=(
            "Observatory/platform identifier used within"
            " geocr:SolarInstrumentCharacteristics."
        ),
        input_types=[SDO.Text],
        url=constants.ML_COMMONS_GEO_OBSERVATORY,
    )
